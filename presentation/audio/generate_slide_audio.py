# -*- coding: utf-8 -*-
"""Synthesize bilingual (EN + FA) Microsoft Edge Neural TTS audio for all 46 defense slides."""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

import edge_tts

AUDIO_DIR = Path(__file__).resolve().parent
SCRIPTS_EN = AUDIO_DIR / "scripts_en.json"
SCRIPTS_FA = AUDIO_DIR / "scripts_fa.json"
OUT_EN = AUDIO_DIR / "en"
OUT_FA = AUDIO_DIR / "fa"
OUT_FULL = AUDIO_DIR / "full"
MANIFEST_PATH = AUDIO_DIR / "audio_manifest.json"

DEFAULT_VOICES = {
    "en": "en-US-BrianNeural",
    "fa": "fa-IR-FaridNeural",
}

FALLBACK_VOICES = {
    "en": ["en-US-AndrewMultilingualNeural", "en-US-AndrewNeural", "en-US-GuyNeural"],
    "fa": ["fa-IR-DilaraNeural"],
}


def ffprobe_duration(path: Path) -> float:
    res = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        capture_output=True, text=True, check=True,
    )
    return float(res.stdout.strip())


def normalize_mp3(raw_path: Path, dst_path: Path) -> None:
    """Normalize loudness to consistent broadcast speech level (-16 LUFS, 24kHz mono 48kbps)."""
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst_path.with_suffix(".norm.mp3")
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(raw_path),
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", "24000", "-ac", "1", "-b:a", "48k",
        str(tmp),
    ]
    subprocess.run(cmd, check=True)
    tmp.replace(dst_path)


async def synth_one_edge(text: str, voice: str, out_raw: Path, rate: str = "+0%") -> None:
    comm = edge_tts.Communicate(text=text, voice=voice, rate=rate)
    await comm.save(str(out_raw))


async def synth_entry(
    entry: dict[str, Any],
    lang: str,
    voice: str,
    out_path: Path,
    rate: str,
    force: bool,
    sem: asyncio.Semaphore,
) -> dict[str, Any]:
    slide_id = int(entry["slide_id"])
    tts_text = entry.get("tts_text") or entry["display_text"]
    display_words = len(entry["display_text"].split())

    if out_path.exists() and out_path.stat().st_size > 1000 and not force:
        dur = ffprobe_duration(out_path)
        return {
            "slide_id": slide_id,
            "lang": lang,
            "file": str(out_path.relative_to(AUDIO_DIR)).replace("\\", "/"),
            "voice": voice,
            "duration_sec": round(dur, 2),
            "bytes": out_path.stat().st_size,
            "words": display_words,
            "cached": True,
        }

    candidates = [voice] + [v for v in FALLBACK_VOICES[lang] if v != voice]
    last_err: Exception | None = None
    used_voice = voice

    async with sem:
        with tempfile.TemporaryDirectory(prefix=f"tts_{lang}_{slide_id:02d}_") as td:
            raw_mp3 = Path(td) / "raw.mp3"
            for attempt in range(4):
                v = candidates[min(attempt, len(candidates) - 1)] if attempt >= 2 else candidates[0]
                try:
                    await synth_one_edge(tts_text, v, raw_mp3, rate=rate)
                    if not raw_mp3.exists() or raw_mp3.stat().st_size < 500:
                        raise RuntimeError("Empty TTS output")
                    used_voice = v
                    normalize_mp3(raw_mp3, out_path)
                    last_err = None
                    break
                except Exception as exc:
                    last_err = exc
                    await asyncio.sleep(1.5 * (attempt + 1))

            # Emergency gTTS fallback only if all Edge attempts fail
            if last_err is not None:
                try:
                    from gtts import gTTS
                    gtts_lang = "en" if lang == "en" else "fa"
                    gTTS(text=tts_text, lang=gtts_lang).save(str(raw_mp3))
                    used_voice = f"gTTS-{gtts_lang}"
                    normalize_mp3(raw_mp3, out_path)
                    last_err = None
                except Exception as gexc:
                    raise RuntimeError(f"TTS failed for {lang} slide {slide_id}: edge={last_err}, gtts={gexc}") from gexc

    dur = ffprobe_duration(out_path)
    print(f"  [OK] {lang.upper()} Slide {slide_id:02d} | {dur:5.1f}s | {out_path.stat().st_size//1024:4d} KB | {used_voice}")
    return {
        "slide_id": slide_id,
        "lang": lang,
        "file": str(out_path.relative_to(AUDIO_DIR)).replace("\\", "/"),
        "voice": used_voice,
        "duration_sec": round(dur, 2),
        "bytes": out_path.stat().st_size,
        "words": display_words,
        "cached": False,
    }


def concat_core_deck(clip_paths: list[Path], out_mp3: Path, pause_sec: float = 1.0) -> float:
    """Concatenate Slides 1-40 with clean 1.0s silence gap between slides."""
    OUT_FULL.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="concat_") as td:
        td_p = Path(td)
        silence = td_p / "silence.mp3"
        subprocess.run(
            [
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                "-t", str(pause_sec),
                "-ar", "24000", "-ac", "1", "-b:a", "48k",
                str(silence),
            ],
            check=True,
        )
        list_file = td_p / "list.txt"
        lines: list[str] = []
        for idx, cp in enumerate(clip_paths):
            safe = str(cp.resolve()).replace("'", "'\\''")
            lines.append(f"file '{safe}'")
            if idx < len(clip_paths) - 1:
                sil_safe = str(silence.resolve()).replace("'", "'\\''")
                lines.append(f"file '{sil_safe}'")
        list_file.write_text("\n".join(lines), encoding="utf-8")

        tmp = out_mp3.with_suffix(".tmp.mp3")
        subprocess.run(
            [
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-f", "concat", "-safe", "0", "-i", str(list_file),
                "-c", "copy",
                str(tmp),
            ],
            check=True,
        )
        tmp.replace(out_mp3)
    return ffprobe_duration(out_mp3)


async def run(args: argparse.Namespace) -> None:
    en_entries = json.loads(SCRIPTS_EN.read_text(encoding="utf-8"))
    fa_entries = json.loads(SCRIPTS_FA.read_text(encoding="utf-8"))
    assert len(en_entries) == len(fa_entries) == 46, "Expected exactly 46 EN and 46 FA script entries"

    if args.probe:
        target_ids = {1, 24}
        print("Running pronunciation probe on Slides 1 and 24...")
    elif args.slides:
        target_ids = {int(x) for x in args.slides.split(",") if x.strip()}
    else:
        target_ids = set(range(1, 47))

    OUT_EN.mkdir(parents=True, exist_ok=True)
    OUT_FA.mkdir(parents=True, exist_ok=True)
    sem = asyncio.Semaphore(args.concurrency)

    langs = ["en", "fa"] if args.lang == "both" else [args.lang]
    tasks = []
    if "en" in langs:
        for e in en_entries:
            sid = int(e["slide_id"])
            if sid in target_ids:
                tasks.append(synth_entry(e, "en", args.en_voice, OUT_EN / f"slide_{sid:02d}_en.mp3", args.rate, args.force, sem))
    if "fa" in langs:
        for e in fa_entries:
            sid = int(e["slide_id"])
            if sid in target_ids:
                tasks.append(synth_entry(e, "fa", args.fa_voice, OUT_FA / f"slide_{sid:02d}_fa.mp3", args.rate, args.force, sem))

    results = await asyncio.gather(*tasks)

    if args.probe or args.slides:
        print(f"\nSynthesized {len(results)} probe/subset clips.")
        return

    # Merge Slides 1-40 (core defense deck) into 2 full MP3s
    en_map = {r["slide_id"]: r for r in results if r["lang"] == "en"}
    fa_map = {r["slide_id"]: r for r in results if r["lang"] == "fa"}

    full_info: dict[str, Any] = {}
    if "en" in langs and len(en_map) == 46:
        core_en = [OUT_EN / f"slide_{i:02d}_en.mp3" for i in range(1, 41)]
        out_full_en = OUT_FULL / "TMU_PhD_Defense_Full_EN.mp3"
        dur_en = concat_core_deck(core_en, out_full_en, pause_sec=1.0)
        full_info["en"] = {
            "file": str(out_full_en.relative_to(AUDIO_DIR)).replace("\\", "/"),
            "duration_sec": round(dur_en, 2),
            "duration_mmss": f"{int(dur_en//60):02d}:{int(dur_en%60):02d}",
            "bytes": out_full_en.stat().st_size,
        }
        print(f"\n[MERGED] EN Core (1-40): {full_info['en']['duration_mmss']} ({out_full_en.stat().st_size/1024/1024:.2f} MB)")

    if "fa" in langs and len(fa_map) == 46:
        core_fa = [OUT_FA / f"slide_{i:02d}_fa.mp3" for i in range(1, 41)]
        out_full_fa = OUT_FULL / "TMU_PhD_Defense_Full_FA.mp3"
        dur_fa = concat_core_deck(core_fa, out_full_fa, pause_sec=1.0)
        full_info["fa"] = {
            "file": str(out_full_fa.relative_to(AUDIO_DIR)).replace("\\", "/"),
            "duration_sec": round(dur_fa, 2),
            "duration_mmss": f"{int(dur_fa//60):02d}:{int(dur_fa%60):02d}",
            "bytes": out_full_fa.stat().st_size,
        }
        print(f"[MERGED] FA Core (1-40): {full_info['fa']['duration_mmss']} ({out_full_fa.stat().st_size/1024/1024:.2f} MB)")

    # Build cumulative timeline manifest
    cum_en = 0.0
    cum_fa = 0.0
    slides_manifest = []
    for i in range(1, 47):
        e_ent = en_entries[i - 1]
        f_ent = fa_entries[i - 1]
        er = en_map.get(i)
        fr = fa_map.get(i)
        row = {
            "slide_id": i,
            "label": e_ent.get("label", str(i)),
            "is_backup": bool(e_ent.get("is_backup", i > 40)),
            "title_en": e_ent["title"],
            "title_fa": f_ent["title"],
            "en": er,
            "fa": fr,
            "start_en_sec": round(cum_en, 2) if i <= 40 and er else None,
            "start_fa_sec": round(cum_fa, 2) if i <= 40 and fr else None,
        }
        if i <= 40:
            if er: cum_en += er["duration_sec"] + 1.0
            if fr: cum_fa += fr["duration_sec"] + 1.0
        slides_manifest.append(row)

    manifest = {
        "total_slides": 46,
        "core_slides": 40,
        "backup_slides": 6,
        "voices": {"en": args.en_voice, "fa": args.fa_voice},
        "rate": args.rate,
        "full_tracks": full_info,
        "total_en_core_sec": round(sum(en_map[i]["duration_sec"] for i in range(1, 41)), 2) if len(en_map) == 46 else None,
        "total_fa_core_sec": round(sum(fa_map[i]["duration_sec"] for i in range(1, 41)), 2) if len(fa_map) == 46 else None,
        "slides": slides_manifest,
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nSaved manifest: {MANIFEST_PATH}")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--probe", action="store_true", help="Synthesize only Slides 1 and 24 (EN & FA)")
    p.add_argument("--slides", type=str, default="", help="Comma-separated slide IDs")
    p.add_argument("--lang", choices=["both", "en", "fa"], default="both")
    p.add_argument("--en-voice", default=DEFAULT_VOICES["en"])
    p.add_argument("--fa-voice", default=DEFAULT_VOICES["fa"])
    p.add_argument("--rate", default="+0%")
    p.add_argument("--concurrency", type=int, default=4)
    p.add_argument("--force", action="store_true")
    args = p.parse_args()
    asyncio.run(run(args))


if __name__ == "__main__":
    main()
