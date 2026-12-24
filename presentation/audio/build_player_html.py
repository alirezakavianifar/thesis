# -*- coding: utf-8 -*-
"""Generate a clean, offline, bilingual slide-by-slide HTML rehearsal player."""

from __future__ import annotations

import json
from pathlib import Path

AUDIO_DIR = Path(__file__).resolve().parent
MANIFEST = json.loads((AUDIO_DIR / "audio_manifest.json").read_text(encoding="utf-8"))
SCRIPTS_EN = {int(x["slide_id"]): x for x in json.loads((AUDIO_DIR / "scripts_en.json").read_text(encoding="utf-8"))}
SCRIPTS_FA = {int(x["slide_id"]): x for x in json.loads((AUDIO_DIR / "scripts_fa.json").read_text(encoding="utf-8"))}

DATA = []
for s in MANIFEST["slides"]:
    sid = s["slide_id"]
    DATA.append({
        "id": sid,
        "label": s["label"],
        "is_backup": s["is_backup"],
        "img": f"../qa_renders/slide_{sid:02d}.png",
        "title_en": s["title_en"],
        "title_fa": s["title_fa"],
        "audio_en": s["en"]["file"] if s.get("en") else "",
        "audio_fa": s["fa"]["file"] if s.get("fa") else "",
        "dur_en": s["en"]["duration_sec"] if s.get("en") else 0,
        "dur_fa": s["fa"]["duration_sec"] if s.get("fa") else 0,
        "text_en": SCRIPTS_EN[sid]["display_text"],
        "text_fa": SCRIPTS_FA[sid]["display_text"],
    })

# Verify all referenced files exist on disk
missing = []
for row in DATA:
    for k in ("img", "audio_en", "audio_fa"):
        p = AUDIO_DIR / row[k]
        if not row[k] or not p.exists():
            missing.append((row["id"], k, str(p)))
if missing:
    raise FileNotFoundError(f"Missing media referenced by player: {missing[:10]} (total {len(missing)})")

FULL_EN = MANIFEST.get("full_tracks", {}).get("en", {})
FULL_FA = MANIFEST.get("full_tracks", {}).get("fa", {})

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>TMU PhD Defense — Bilingual Audio Rehearsal Player</title>
<style>
  :root {{
    --forest: #073B26;
    --emerald: #0B5D3B;
    --gold: #B8862B;
    --gold-light: #D9B25F;
    --canvas: #F4F7F5;
    --card: #FFFFFF;
    --border: #D4DFDA;
    --ink: #1A2421;
    --muted: #52605B;
    --sage: #EBF3EF;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; font-family: "Segoe UI", Vazirmatn, Tahoma, sans-serif;
    background: var(--canvas); color: var(--ink);
    display: flex; flex-direction: column; height: 100vh; overflow: hidden;
  }}
  header {{
    background: var(--forest); color: #fff; padding: 10px 20px;
    display: flex; align-items: center; justify-content: space-between;
    border-bottom: 3px solid var(--gold); flex-shrink: 0;
  }}
  header h1 {{ font-size: 16px; margin: 0; font-weight: 700; letter-spacing: .2px; }}
  header .meta {{ font-size: 12px; color: #C9D8D1; display: flex; gap: 14px; align-items: center; }}
  header a {{
    color: var(--gold-light); text-decoration: none; font-weight: 600;
    border: 1px solid rgba(217,178,95,.5); padding: 4px 10px; border-radius: 6px; font-size: 11.5px;
  }}
  header a:hover {{ background: rgba(217,178,95,.15); }}
  .layout {{ display: flex; flex: 1; min-height: 0; }}
  aside {{
    width: 280px; background: var(--card); border-right: 1px solid var(--border);
    overflow-y: auto; flex-shrink: 0; padding: 8px;
  }}
  .slide-item {{
    padding: 8px 10px; border-radius: 7px; cursor: pointer; margin-bottom: 4px;
    border: 1px solid transparent; transition: .12s;
  }}
  .slide-item:hover {{ background: var(--sage); }}
  .slide-item.active {{ background: #D7E7DF; border-color: var(--emerald); }}
  .slide-item .top {{ display: flex; justify-content: space-between; align-items: center; font-size: 11px; color: var(--muted); }}
  .slide-item .badge {{
    background: var(--emerald); color: #fff; padding: 1px 7px; border-radius: 10px; font-weight: 700; font-size: 10.5px;
  }}
  .slide-item.backup .badge {{ background: #B43B2E; }}
  .slide-item .t {{ font-size: 12px; font-weight: 600; color: var(--forest); margin-top: 3px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  main {{
    flex: 1; display: flex; flex-direction: column; padding: 14px 18px; overflow-y: auto; gap: 12px;
  }}
  .stage {{
    background: #fff; border: 1px solid var(--border); border-radius: 10px;
    padding: 8px; display: flex; justify-content: center; align-items: center;
    box-shadow: 0 2px 10px rgba(7,59,38,.06);
  }}
  .stage img {{ max-width: 100%; max-height: 52vh; border-radius: 5px; display: block; }}
  .controls {{
    background: #fff; border: 1px solid var(--border); border-radius: 10px;
    padding: 10px 14px; display: flex; flex-wrap: wrap; gap: 10px;
    align-items: center; justify-content: space-between;
  }}
  .btn-group {{ display: flex; gap: 7px; align-items: center; flex-wrap: wrap; }}
  button, select {{
    background: var(--sage); color: var(--forest); border: 1px solid var(--border);
    padding: 7px 13px; border-radius: 7px; font-weight: 600; font-size: 12.5px; cursor: pointer;
    font-family: inherit;
  }}
  button:hover {{ background: #D7E7DF; }}
  button.primary {{ background: var(--emerald); color: #fff; border-color: var(--emerald); }}
  button.primary:hover {{ background: var(--forest); }}
  button.active-lang {{ background: var(--gold); color: #fff; border-color: var(--gold); }}
  audio {{ flex: 1; min-width: 240px; height: 36px; }}
  .transcript-box {{
    background: #fff; border: 1px solid var(--border); border-radius: 10px;
    padding: 12px 16px; display: grid; grid-template-columns: 1fr 1fr; gap: 16px;
  }}
  .tr-col h3 {{ margin: 0 0 6px; font-size: 12.5px; color: var(--emerald); border-bottom: 1px solid var(--border); padding-bottom: 4px; }}
  .tr-col p {{ margin: 0; font-size: 13px; line-height: 1.65; color: var(--ink); }}
  .tr-fa {{ direction: rtl; text-align: right; font-family: Vazirmatn, Tahoma, sans-serif; }}
  .hint {{ font-size: 11px; color: var(--muted); }}
  @media (max-width: 980px) {{
    aside {{ width: 200px; }}
    .transcript-box {{ grid-template-columns: 1fr; }}
  }}
</style>
</head>
<body>
<header>
  <h1>TMU PhD Defense — Bilingual Audio Rehearsal Player (46 Slides)</h1>
  <div class="meta">
    <span>EN Core: {FULL_EN.get("duration_mmss","--")}</span>
    <span>FA Core: {FULL_FA.get("duration_mmss","--")}</span>
    <a href="{FULL_EN.get("file","")}" download>Full EN MP3</a>
    <a href="{FULL_FA.get("file","")}" download>Full FA MP3</a>
  </div>
</header>
<div class="layout">
  <aside id="sidebar"></aside>
  <main>
    <div class="stage"><img id="slideImg" alt="Slide preview"></div>
    <div class="controls">
      <div class="btn-group">
        <button id="prevBtn">← Prev</button>
        <button id="nextBtn">Next →</button>
        <button id="langEn" class="active-lang">English</button>
        <button id="langFa">فارسی (Persian)</button>
      </div>
      <audio id="player" controls preload="metadata"></audio>
      <div class="btn-group">
        <label class="hint">Speed:</label>
        <select id="speedSel">
          <option value="0.75">0.75×</option>
          <option value="1" selected>1.0×</option>
          <option value="1.25">1.25×</option>
          <option value="1.5">1.5×</option>
        </select>
        <label class="hint"><input type="checkbox" id="autoAdv"> Auto-advance</label>
      </div>
    </div>
    <div class="transcript-box">
      <div class="tr-col">
        <h3 id="enTitle">English Script</h3>
        <p id="enText"></p>
      </div>
      <div class="tr-col tr-fa">
        <h3 id="faTitle">متن ارائه فارسی</h3>
        <p id="faText"></p>
      </div>
    </div>
  </main>
</div>
<script>
const SLIDES = {json.dumps(DATA, ensure_ascii=False)};
let curIdx = 0;
let curLang = 'en';

const sidebar = document.getElementById('sidebar');
const slideImg = document.getElementById('slideImg');
const player = document.getElementById('player');
const enTitle = document.getElementById('enTitle');
const faTitle = document.getElementById('faTitle');
const enText = document.getElementById('enText');
const faText = document.getElementById('faText');
const langEn = document.getElementById('langEn');
const langFa = document.getElementById('langFa');
const speedSel = document.getElementById('speedSel');
const autoAdv = document.getElementById('autoAdv');

function fmt(s) {{
  const m = Math.floor(s / 60), r = Math.round(s % 60);
  return `${{m}}:${{String(r).padStart(2,'0')}}`;
}}

function renderSidebar() {{
  sidebar.innerHTML = SLIDES.map((s, i) => `
    <div class="slide-item ${{s.is_backup ? 'backup' : ''}} ${{i === curIdx ? 'active' : ''}}" onclick="selectSlide(${{i}}, false)">
      <div class="top">
        <span class="badge">${{s.label}}</span>
        <span>EN ${{fmt(s.dur_en)}} · FA ${{fmt(s.dur_fa)}}</span>
      </div>
      <div class="t">${{curLang === 'en' ? s.title_en : s.title_fa}}</div>
    </div>
  `).join('');
}}

function selectSlide(idx, autoplay) {{
  curIdx = Math.max(0, Math.min(SLIDES.length - 1, idx));
  const s = SLIDES[curIdx];
  slideImg.src = s.img;
  enTitle.textContent = `[${{s.label}}] ${{s.title_en}} (${{fmt(s.dur_en)}})`;
  faTitle.textContent = `[${{s.label}}] ${{s.title_fa}} (${{fmt(s.dur_fa)}})`;
  enText.textContent = s.text_en;
  faText.textContent = s.text_fa;
  player.src = curLang === 'en' ? s.audio_en : s.audio_fa;
  player.playbackRate = parseFloat(speedSel.value);
  if (autoplay) player.play().catch(() => {{}});
  renderSidebar();
  const activeEl = sidebar.children[curIdx];
  if (activeEl) activeEl.scrollIntoView({{block: 'nearest'}});
}}

function setLang(lang) {{
  curLang = lang;
  langEn.classList.toggle('active-lang', lang === 'en');
  langFa.classList.toggle('active-lang', lang === 'fa');
  const wasPlaying = !player.paused;
  selectSlide(curIdx, wasPlaying);
}}

langEn.onclick = () => setLang('en');
langFa.onclick = () => setLang('fa');
document.getElementById('prevBtn').onclick = () => selectSlide(curIdx - 1, !player.paused);
document.getElementById('nextBtn').onclick = () => selectSlide(curIdx + 1, !player.paused);
speedSel.onchange = () => {{ player.playbackRate = parseFloat(speedSel.value); }};
player.addEventListener('ended', () => {{
  if (autoAdv.checked && curIdx < SLIDES.length - 1) selectSlide(curIdx + 1, true);
}});
document.addEventListener('keydown', (e) => {{
  if (e.target.tagName === 'INPUT' || e.target.tagName === 'SELECT') return;
  if (e.key === 'ArrowRight') selectSlide(curIdx + 1, false);
  else if (e.key === 'ArrowLeft') selectSlide(curIdx - 1, false);
  else if (e.key === ' ') {{ e.preventDefault(); player.paused ? player.play() : player.pause(); }}
}});

selectSlide(0, false);
</script>
</body>
</html>
"""

out_html = AUDIO_DIR / "index.html"
out_html.write_text(HTML, encoding="utf-8")
print(f"OK: Generated offline bilingual player {out_html} ({len(DATA)} slides verified, 0 broken paths).")
