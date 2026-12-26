# -*- coding: utf-8 -*-
"""Generate crisp, deterministic H.264 MP4 schematic animations + final-frame posters
for the TMU PhD Defense deck (TMU_PhD_Defense_RS-DRL_Persian_animated.pptx).

Palette matches presentation/deck_helpers.py:
  FOREST  #073B26 | EMERALD #0B5D3B | GOLD #B8862B
  BLUE    #1B5E8A | CRIMSON #B43B2E | CANVAS #F8FAF9

Usage:
  python presentation/generate_animations.py --mode hybrid
  python presentation/generate_animations.py --mode extended
  python presentation/generate_animations.py --only s10,s24
  python presentation/generate_animations.py --mode hybrid --preview-gif
"""

from __future__ import annotations

import argparse
import io
import math
import subprocess
import sys
from pathlib import Path
from typing import Callable

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

OUT_DIR = Path(__file__).resolve().parent / "assets" / "animations"

# TMU Brand Palette
FOREST = "#073B26"
EMERALD = "#0B5D3B"
EMERALD_MID = "#147A4F"
SAGE = "#EBF3EF"
SAGE_DEEP = "#D7E7DF"
GOLD = "#B8862B"
GOLD_SOFT = "#FBF6EA"
GOLD_BORDER = "#E2CC99"
BLUE = "#1B5E8A"
BLUE_SOFT = "#EBF3F8"
BLUE_BORDER = "#B8D3E5"
CRIMSON = "#B43B2E"
CRIMSON_SOFT = "#FBEEEC"
CRIMSON_BORDER = "#E8BDB7"
INK = "#1A2421"
MUTED = "#52605B"
BORDER = "#D4DFDA"
CANVAS = "#F8FAF9"
WHITE = "#FFFFFF"


def _open_ffmpeg_pipe(mp4_path: Path, width: int, height: int, fps: int) -> subprocess.Popen:
    cmd = [
        "ffmpeg", "-y",
        "-loglevel", "error",
        "-f", "image2pipe",
        "-vcodec", "png",
        "-framerate", str(fps),
        "-i", "-",
        "-vf", f"scale={width}:{height}:flags=lanczos",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-profile:v", "high",
        "-level", "4.1",
        "-crf", "20",
        "-preset", "medium",
        "-movflags", "+faststart",
        str(mp4_path),
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)


def _export_gif_preview(mp4_path: Path, gif_path: Path, width: int = 800, fps: int = 12) -> None:
    vf = f"fps={fps},scale={width}:-1:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=128[p];[s1][p]paletteuse=dither=bayer"
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4_path), "-vf", vf, str(gif_path)],
        check=True,
    )


def _render_html_animation(
    name: str,
    html: str,
    width: int,
    height: int,
    duration_s: float,
    fps: int,
    preview_gif: bool = False,
) -> None:
    from playwright.sync_api import sync_playwright

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    mp4_path = OUT_DIR / f"{name}.mp4"
    poster_path = OUT_DIR / f"{name}_poster.png"
    n_frames = int(round(duration_s * fps))

    print(f"[{name}] Rendering {n_frames} frames ({width}x{height} @ {fps}fps, {duration_s:.1f}s) via Chromium...")
    proc = _open_ffmpeg_pipe(mp4_path, width, height, fps)
    last_png = b""
    assert proc.stdin is not None

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
        page.set_content(html, wait_until="load")
        page.wait_for_timeout(150)
        for idx in range(n_frames):
            t = idx / fps
            page.evaluate(f"window.renderFrame({t:.5f}, {duration_s:.5f})")
            png_bytes = page.screenshot(type="png")
            proc.stdin.write(png_bytes)
            last_png = png_bytes
        browser.close()

    proc.stdin.close()
    stderr = proc.stderr.read().decode("utf-8", "ignore") if proc.stderr else ""
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg failed for {name}: {stderr}")

    poster_path.write_bytes(last_png)
    if preview_gif:
        _export_gif_preview(mp4_path, OUT_DIR / f"{name}.gif")

    size_kb = mp4_path.stat().st_size / 1024
    print(f"[{name}] Done -> {mp4_path.name} ({size_kb:.0f} KB) + {poster_path.name}")


# =============================================================================
# HTML/SVG 1: SLIDE 10 — DARTSim Contested UAV Mission Scenario (1440 x 790)
# =============================================================================
HTML_S10 = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1440px; height: 790px; overflow: hidden; background: #FFFFFF;
    font-family: "Segoe UI", "Inter", system-ui, -apple-system, sans-serif;
    color: #1A2421;
  }
  .label { font-weight: 600; font-size: 13px; fill: #1A2421; }
  .sub { font-weight: 500; font-size: 11px; fill: #52605B; }
</style>
</head>
<body>
<svg id="scene" width="1440" height="790" viewBox="0 0 1440 790">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#DCE8F2"/>
      <stop offset="68%" stop-color="#F1F6FA"/>
      <stop offset="100%" stop-color="#FAFDFB"/>
    </linearGradient>
    <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#6B7F74"/>
      <stop offset="100%" stop-color="#4A5B52"/>
    </linearGradient>
    <radialGradient id="samDome" cx="50%" cy="100%" r="100%">
      <stop offset="0%" stop-color="#B43B2E" stop-opacity="0.34"/>
      <stop offset="70%" stop-color="#B43B2E" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#B43B2E" stop-opacity="0.04"/>
    </radialGradient>
    <radialGradient id="ecmGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#D9A326" stop-opacity="0.32"/>
      <stop offset="75%" stop-color="#D9A326" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#D9A326" stop-opacity="0"/>
    </radialGradient>
    <marker id="windArrow" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
      <path d="M0,0.8 L7,4 L0,7.2 Z" fill="#1B5E8A" fill-opacity="0.72"/>
    </marker>
    <marker id="pathArrow" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
      <path d="M0,1 L7,4 L0,7 Z" fill="#0B5D3B"/>
    </marker>
    <clipPath id="airspaceClip">
      <rect x="0" y="0" width="930" height="750" rx="14"/>
    </clipPath>
  </defs>

  <!-- Outer card frame -->
  <rect x="0" y="0" width="1440" height="790" fill="#FFFFFF"/>

  <!-- Left Airspace Panel -->
  <g transform="translate(22, 20)">
    <g clip-path="url(#airspaceClip)">
    <rect x="0" y="0" width="930" height="750" rx="14" fill="url(#sky)" stroke="#C6D4DE" stroke-width="2"/>

    <!-- Header bar -->
    <rect x="0" y="0" width="930" height="48" rx="14" fill="#073B26"/>
    <rect x="0" y="34" width="930" height="14" fill="#073B26"/>
    <text x="20" y="30" fill="#FFFFFF" font-size="18" font-weight="700">Contested Mission Airspace — DARTSim 6-DOF Simulation</text>
    <rect x="742" y="11" width="170" height="26" rx="13" fill="#B8862B" fill-opacity="0.28" stroke="#D9B25F" stroke-width="1.2"/>
    <text x="827" y="29" text-anchor="middle" fill="#FBF6EA" font-size="12.5" font-weight="700">SCHEMATIC REPLAY</text>

    <!-- Altitude corridors (6 bands: 100-600 m) -->
    <g id="corridors" opacity="0.65"></g>

    <!-- Static terrain obstacle (Corridor 1-2 middle) -->
    <path d="M 430 658 L 478 468 Q 505 426 534 468 L 590 658 Z" fill="#5D7066" stroke="#3F4F47" stroke-width="2"/>
    <path d="M 478 468 L 506 436 L 534 468 L 520 492 L 506 472 L 491 495 Z" fill="#DCE5DF" opacity="0.8"/>
    <rect x="424" y="544" width="164" height="44" rx="8" fill="#FFFFFF" fill-opacity="0.93" stroke="#5D7066" stroke-width="1.4"/>
    <text x="506" y="563" text-anchor="middle" font-size="12" font-weight="700" fill="#1A2421">Static Terrain Obstacle</text>
    <text x="506" y="579" text-anchor="middle" font-size="11" fill="#52605B">Corridor 1 (R₀, Φ₀)</text>

    <!-- Ground -->
    <rect x="0" y="658" width="930" height="92" rx="0" fill="url(#ground)"/>
    <path d="M 0 658 Q 140 644 260 660 T 520 655 T 760 658 T 930 652 L 930 676 L 0 676 Z" fill="#5B7065"/>
    <text x="22" y="692" font-size="13" font-weight="600" fill="#EAF2ED">Ground / Terrain (z = 0)</text>

    <!-- Hostile Radar Emitter (left ground) -->
    <g id="radarGroup" transform="translate(156, 650)">
      <path id="radarBeam" d="M 0 -24 L -120 -520 L 290 -520 Z" fill="#B43B2E" fill-opacity="0.06"/>
      <g id="radarRings"></g>
      <rect x="-18" y="-22" width="36" height="22" rx="4" fill="#3B4540"/>
      <path d="M -22 -22 Q 0 -46 22 -22" fill="none" stroke="#B43B2E" stroke-width="4"/>
      <line x1="0" y1="-34" x2="10" y2="-48" stroke="#B43B2E" stroke-width="3"/>
      <circle cx="12" cy="-50" r="4" fill="#B43B2E"/>
    </g>
    <rect x="86" y="544" width="186" height="44" rx="8" fill="#FBEEEC" stroke="#B43B2E" stroke-width="1.5"/>
    <text x="179" y="563" text-anchor="middle" font-size="12" font-weight="700" fill="#8C281E">Hostile Radar Tracking</text>
    <text x="179" y="579" text-anchor="middle" font-size="11" fill="#8C281E">Corridors 1–6 (R₆…R₁₁, Φ₁)</text>

    <!-- SAM Missile Engagement Zone (right ground) -->
    <g transform="translate(755, 658)">
      <path id="samZone" d="M -140 0 A 140 165 0 0 1 140 0 Z" fill="url(#samDome)" stroke="#B43B2E" stroke-width="2" stroke-dasharray="8,5"/>
      <rect x="-26" y="-26" width="52" height="26" rx="4" fill="#463331"/>
      <line x1="-10" y1="-26" x2="22" y2="-56" stroke="#B43B2E" stroke-width="6" stroke-linecap="round"/>
      <line x1="2" y1="-26" x2="34" y2="-56" stroke="#B43B2E" stroke-width="6" stroke-linecap="round"/>
    </g>
    <rect x="655" y="592" width="202" height="44" rx="8" fill="#FBEEEC" stroke="#B43B2E" stroke-width="1.5"/>
    <text x="756" y="611" text-anchor="middle" font-size="12" font-weight="700" fill="#8C281E">SAM Missile Battery</text>
    <text x="756" y="627" text-anchor="middle" font-size="11" fill="#8C281E">Engagement Zone (No-Fly)</text>

    <!-- Target Markers (ground reconnaissance targets) -->
    <g id="targets"></g>

    <!-- Dynamic Wind Gusts layer -->
    <g id="windLayer"></g>
    <g id="windBadge" transform="translate(24, 62)">
      <rect width="222" height="36" rx="8" fill="#FFFFFF" fill-opacity="0.92" stroke="#1B5E8A" stroke-width="1.4"/>
      <text id="windText" x="14" y="23" font-size="13" font-weight="700" fill="#1B5E8A">Wind Gusts: Calm (2 m/s)</text>
    </g>

    <!-- Full mission trajectory path (drawn progressively) -->
    <path id="fullPathGhost" d="M 80 390 C 190 388, 250 386, 330 355 C 400 326, 445 270, 510 250 C 580 228, 660 218, 760 198 C 820 186, 860 176, 888 172"
          fill="none" stroke="#0B5D3B" stroke-opacity="0.16" stroke-width="3.5" stroke-dasharray="8,8"/>
    <path id="activePath" d="M 80 390 C 190 388, 250 386, 330 355 C 400 326, 445 270, 510 250 C 580 228, 660 218, 760 198 C 820 186, 860 176, 888 172"
          fill="none" stroke="#0B5D3B" stroke-width="4" stroke-linecap="round"/>

    <!-- UAV ECM halo + 3 UAVs -->
    <g id="uavFleet">
      <circle id="ecmHalo" cx="0" cy="0" r="78" fill="url(#ecmGlow)" opacity="0"/>
      <circle id="ecmRing" cx="0" cy="0" r="68" fill="none" stroke="#B8862B" stroke-width="2.5" stroke-dasharray="10,6" opacity="0"/>
      <g id="formationLines"></g>
      <g id="uav1"></g>
      <g id="uav2"></g>
      <g id="uav3"></g>
      <rect id="ecmTag" x="-48" y="-94" width="96" height="22" rx="11" fill="#B8862B" opacity="0"/>
      <text id="ecmTagText" x="0" y="-79" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700" opacity="0">ECM: ON</text>
    </g>

    <!-- Phase callout pill on top-right of airspace -->
    <g transform="translate(550, 62)">
      <rect width="356" height="36" rx="8" fill="#073B26" fill-opacity="0.90"/>
      <text id="phaseText" x="178" y="23" text-anchor="middle" font-size="13" font-weight="700" fill="#FBF6EA">Phase 1: Nominal Cruise — Tight Formation</text>
    </g>

    <!-- Bottom HUD inside ground strip -->
    <g transform="translate(22, 704)">
      <rect width="886" height="34" rx="8" fill="#1A2421" fill-opacity="0.86" stroke="#85A195" stroke-width="1"/>
      <circle id="heartbeatDot" cx="22" cy="17" r="6" fill="#2AD17E"/>
      <text x="38" y="22" fill="#EAF2ED" font-size="12.5" font-weight="600">Real-Time Control Deadline: 20–50 ms</text>
      <text x="330" y="22" fill="#D9B25F" font-size="12.5" font-weight="700" id="hudCycle">RS-DRL+ Cycle: 0.49 ms</text>
      <rect x="530" y="10" width="220" height="14" rx="7" fill="#32413B"/>
      <rect id="deadlineBar" x="530" y="10" width="10" height="14" rx="7" fill="#2AD17E"/>
      <text x="765" y="22" fill="#C9D8D1" font-size="12" font-weight="600" id="hudMargin">&gt;40× Safety Margin</text>
    </g>
    </g>
    <rect x="0" y="0" width="930" height="750" rx="14" fill="none" stroke="#C6D4DE" stroke-width="2"/>
  </g>

  <!-- Right Panel: 12 Dependability Requirements & Live Controls -->
  <g transform="translate(972, 20)">
    <rect x="0" y="0" width="446" height="750" rx="14" fill="#F8FAF9" stroke="#D4DFDA" stroke-width="2"/>
    <rect x="0" y="0" width="446" height="48" rx="14" fill="#1B5E8A"/>
    <rect x="0" y="34" width="446" height="14" fill="#1B5E8A"/>
    <text x="223" y="31" text-anchor="middle" fill="#FFFFFF" font-size="18" font-weight="700">12 Formal Requirements (K = 12)</text>

    <!-- Live Action State Card -->
    <g transform="translate(18, 66)">
      <rect width="410" height="156" rx="10" fill="#FFFFFF" stroke="#D4DFDA" stroke-width="1.5"/>
      <text x="16" y="26" font-size="13.5" font-weight="700" fill="#073B26">Active Control Action a* ∈ A  (|A| = 60)</text>
      <line x1="16" y1="36" x2="394" y2="36" stroke="#E2EBE6" stroke-width="1.2"/>

      <text x="16" y="64" font-size="12.5" fill="#52605B">Formation:</text>
      <rect id="actFormBox" x="115" y="47" width="110" height="26" rx="6" fill="#EBF3EF" stroke="#0B5D3B"/>
      <text id="actFormVal" x="170" y="65" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0B5D3B">TIGHT</text>

      <text x="242" y="64" font-size="12.5" fill="#52605B">ECM:</text>
      <rect id="actEcmBox" x="288" y="47" width="106" height="26" rx="6" fill="#EBF3F8" stroke="#1B5E8A"/>
      <text id="actEcmVal" x="341" y="65" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1B5E8A">OFF (0)</text>

      <text x="16" y="102" font-size="12.5" fill="#52605B">Airspeed:</text>
      <text id="actSpeedVal" x="115" y="102" font-size="14" font-weight="700" fill="#073B26">38 m/s</text>
      <text x="242" y="102" font-size="12.5" fill="#52605B">Altitude:</text>
      <text id="actAltVal" x="315" y="102" font-size="14" font-weight="700" fill="#073B26">320 m</text>

      <rect x="16" y="118" width="378" height="26" rx="6" fill="#FBF6EA" stroke="#E2CC99"/>
      <text id="actPolicyMode" x="205" y="136" text-anchor="middle" font-size="12" font-weight="700" fill="#8C6214">PG-ALR Mode: Stage 2 Fast Path (0.209 ms)</text>
    </g>

    <!-- Template Phi_D Card -->
    <g transform="translate(18, 240)">
      <rect width="410" height="190" rx="10" fill="#FFFFFF" stroke="#0B5D3B" stroke-width="1.6"/>
      <rect width="410" height="36" rx="10" fill="#EBF3EF"/>
      <rect y="22" width="410" height="14" fill="#EBF3EF"/>
      <text x="16" y="24" font-size="14" font-weight="700" fill="#0B5D3B">Template Φ₀ — Target Detection (R₀…R₅)</text>
      <text x="16" y="60" font-size="12" fill="#52605B">Corridors 1–6 (100–600 m):  P(Detect) ≥ 0.80</text>
      <g id="reqD" transform="translate(16, 76)"></g>
      <text x="16" y="148" font-size="11.5" fill="#52605B">• Contested NFRs: R₀ (Corridor 1), R₃ (Corridor 4)</text>
      <text x="16" y="170" font-size="11.5" fill="#52605B">• Sensor trade-off: lower altitude → higher resolution</text>
    </g>

    <!-- Template Phi_1 Card -->
    <g transform="translate(18, 448)">
      <rect width="410" height="190" rx="10" fill="#FFFFFF" stroke="#B43B2E" stroke-width="1.6"/>
      <rect width="410" height="36" rx="10" fill="#FBEEEC"/>
      <rect y="22" width="410" height="14" fill="#FBEEEC"/>
      <text x="16" y="24" font-size="14" font-weight="700" fill="#B43B2E">Template Φ₁ — Threat Avoidance (R₆…R₁₁)</text>
      <text x="16" y="60" font-size="12" fill="#52605B">Corridors 1–6 (100–600 m):  P(Evade) ≥ 0.80</text>
      <g id="reqT" transform="translate(16, 76)"></g>
      <text x="16" y="148" font-size="11.5" fill="#52605B">• Contested NFRs: R₆ (Corridor 1), R₈ (Corridor 3)</text>
      <text x="16" y="170" font-size="11.5" fill="#52605B">• Stealth trade-off: lower altitude → terrain masking</text>
    </g>

    <!-- Summary footer card -->
    <g transform="translate(18, 656)">
      <rect width="410" height="76" rx="10" fill="#073B26"/>
      <text x="205" y="28" text-anchor="middle" font-size="13.5" font-weight="700" fill="#D9B25F">Mission Outcome (6-DOF Reality Check)</text>
      <text id="summaryOutcome" x="205" y="54" text-anchor="middle" font-size="13" font-weight="600" fill="#FFFFFF">Scanning corridors under 6-DOF physics…</text>
    </g>
  </g>
</svg>

<script>
const SVG_NS = "http://www.w3.org/2000/svg";
function el(tag, attrs={}, parent=null) {
  const n = document.createElementNS(SVG_NS, tag);
  for (const [k,v] of Object.entries(attrs)) n.setAttribute(k, v);
  if (parent) parent.appendChild(n);
  return n;
}

// Build altitude corridors
const corGroup = document.getElementById("corridors");
for (let i = 0; i < 6; i++) {
  const y = 112 + i * 90;
  el("line", {x1: 0, y1: y, x2: 930, y2: y, stroke: "#9EB2C0", "stroke-width": 1, "stroke-dasharray": "6,8"}, corGroup);
  el("text", {x: 16, y: y + 18, "font-size": 11, fill: "#52605B", "font-weight": 600}, corGroup).textContent = `C${6-i}  (${(6-i)*100}m)`;
}

// Build target markers on ground
const tgtGroup = document.getElementById("targets");
const tgtX = [255, 365, 625];
tgtX.forEach((x, idx) => {
  const g = el("g", {transform: `translate(${x}, 658)`}, tgtGroup);
  el("circle", {id: `tgtPing${idx}`, cx: 0, cy: -8, r: 16, fill: "#0B5D3B", opacity: 0.14}, g);
  el("polygon", {points: "0,-24 -10,-6 10,-6", fill: "#1B5E8A"}, g);
  el("text", {x: 0, y: 16, "text-anchor": "middle", "font-size": 10.5, fill: "#EAF2ED", "font-weight": 600}, g).textContent = `Target ${idx+1}`;
});

// Build radar rings
const radarRings = document.getElementById("radarRings");
const rings = [0,1,2].map(() => el("circle", {cx: 0, cy: -34, r: 40, fill: "none", stroke: "#B43B2E", "stroke-width": 2.2, opacity: 0}, radarRings));

// Build wind lines
const windLayer = document.getElementById("windLayer");
const windSpecs = [
  {y: 145, len: 130, offset: 0},
  {y: 205, len: 160, offset: 220},
  {y: 265, len: 140, offset: 110},
  {y: 335, len: 120, offset: 340},
  {y: 175, len: 110, offset: 520},
  {y: 295, len: 150, offset: 600},
];
const windLines = windSpecs.map(s =>
  el("line", {x1: 0, y1: s.y, x2: s.len, y2: s.y + 8, stroke: "#1B5E8A", "stroke-width": 2.8,
              "stroke-linecap": "round", "marker-end": "url(#windArrow)", opacity: 0}, windLayer)
);

// Build requirement pills
function buildReqPills(containerId, prefix, startIdx) {
  const cont = document.getElementById(containerId);
  const pills = [];
  for (let i = 0; i < 6; i++) {
    const col = i % 3, row = Math.floor(i / 3);
    const g = el("g", {transform: `translate(${col * 128}, ${row * 30})`}, cont);
    const r = el("rect", {width: 118, height: 24, rx: 6, fill: "#EBF3EF", stroke: "#0B5D3B", "stroke-width": 1.2}, g);
    const txt = el("text", {x: 59, y: 16, "text-anchor": "middle", "font-size": 11.5, "font-weight": 700, fill: "#0B5D3B"}, g);
    txt.textContent = `${prefix}${startIdx + i}: PASS`;
    pills.push({r, txt});
  }
  return pills;
}
const pillsD = buildReqPills("reqD", "R", 0);
const pillsT = buildReqPills("reqT", "R", 6);

// Build UAV silhouette helper
function makeUav(parent, color, isLeader=false) {
  const g = el("g", {}, parent);
  const scale = isLeader ? 1.15 : 0.92;
  el("polygon", {
    points: `${22*scale},0 ${-14*scale},${-13*scale} ${-6*scale},0 ${-14*scale},${13*scale}`,
    fill: color, stroke: "#073B26", "stroke-width": 1.4
  }, g);
  el("circle", {cx: 5*scale, cy: 0, r: 2.5*scale, fill: "#FFFFFF"}, g);
  if (isLeader) {
    el("text", {x: 0, y: -20, "text-anchor": "middle", "font-size": 10.5, "font-weight": 700, fill: "#073B26"}, g).textContent = "UAV 1";
  }
  return g;
}
const uav1 = makeUav(document.getElementById("uav1"), "#0B5D3B", true);
const uav2 = makeUav(document.getElementById("uav2"), "#1B5E8A", false);
const uav3 = makeUav(document.getElementById("uav3"), "#1B5E8A", false);
const fLines = document.getElementById("formationLines");
const line12 = el("line", {stroke: "#073B26", "stroke-width": 1.5, "stroke-dasharray": "4,3", opacity: 0.65}, fLines);
const line13 = el("line", {stroke: "#073B26", "stroke-width": 1.5, "stroke-dasharray": "4,3", opacity: 0.65}, fLines);

const activePath = document.getElementById("activePath");
const pathLen = activePath.getTotalLength();
activePath.setAttribute("stroke-dasharray", pathLen);

function clamp(x, a=0, b=1) { return Math.max(a, Math.min(b, x)); }
function smooth(x) { const c = clamp(x); return c * c * (3 - 2 * c); }

window.renderFrame = function(t, dur) {
  // Motion runs smoothly 0 -> 6.8s, holds cleanly 6.8 -> 8.0s
  const p = clamp(t / 6.8, 0, 1);
  const pe = p < 0.92 ? p : 0.92 + (p - 0.92) * 0.65;
  const dist = pathLen * clamp(p * 0.985, 0.02, 0.99);
  const pt = activePath.getPointAtLength(dist);
  const ptPrev = activePath.getPointAtLength(Math.max(0, dist - 8));
  const angle = Math.atan2(pt.y - ptPrev.y, pt.x - ptPrev.x) * 180 / Math.PI;

  activePath.setAttribute("stroke-dashoffset", pathLen - dist);

  // Move fleet
  const fleet = document.getElementById("uavFleet");
  fleet.setAttribute("transform", `translate(${pt.x}, ${pt.y})`);

  // Formation transitions: tight -> loose during gust/radar -> tight again
  const threatFactor = smooth((t - 1.9) / 0.8) * (1 - smooth((t - 5.9) / 0.8));
  const spread = 28 + threatFactor * 26;
  const wingX = -26 - threatFactor * 10;

  uav1.setAttribute("transform", `rotate(${angle})`);
  uav2.setAttribute("transform", `translate(${wingX}, ${-spread}) rotate(${angle})`);
  uav3.setAttribute("transform", `translate(${wingX}, ${spread}) rotate(${angle})`);
  line12.setAttribute("x1", 0); line12.setAttribute("y1", 0); line12.setAttribute("x2", wingX); line12.setAttribute("y2", -spread);
  line13.setAttribute("x1", 0); line13.setAttribute("y1", 0); line13.setAttribute("x2", wingX); line13.setAttribute("y2", spread);

  // ECM halo pulses during threat/SAM window (2.2 -> 6.3s)
  const ecmOn = smooth((t - 2.1) / 0.45) * (1 - smooth((t - 6.3) / 0.5));
  const pulse = 0.5 + 0.5 * Math.sin(t * 9.0);
  document.getElementById("ecmHalo").setAttribute("opacity", ecmOn * (0.75 + 0.25 * pulse));
  document.getElementById("ecmHalo").setAttribute("r", 72 + 12 * pulse);
  document.getElementById("ecmRing").setAttribute("opacity", ecmOn * 0.9);
  document.getElementById("ecmRing").setAttribute("transform", `rotate(${t * 35})`);
  document.getElementById("ecmTag").setAttribute("opacity", ecmOn);
  document.getElementById("ecmTagText").setAttribute("opacity", ecmOn);

  // Radar rings
  rings.forEach((rg, i) => {
    const phase = ((t * 0.85 + i * 0.33) % 1);
    rg.setAttribute("r", 30 + phase * 330);
    rg.setAttribute("opacity", (1 - phase) * (0.45 + 0.35 * threatFactor));
  });
  document.getElementById("radarBeam").setAttribute("fill-opacity", 0.05 + 0.06 * threatFactor);

  // Wind gusts surge between 1.8 and 5.2s
  const windAmp = smooth((t - 1.7) / 0.6) * (1 - smooth((t - 5.1) / 0.7));
  windLines.forEach((wl, i) => {
    const s = windSpecs[i];
    const x = ((s.offset + t * (160 + 210 * windAmp)) % 1080) - 160;
    wl.setAttribute("x1", x); wl.setAttribute("x2", x + s.len);
    wl.setAttribute("opacity", 0.14 + 0.66 * windAmp);
  });
  const windSpeed = (2.5 + 14.5 * windAmp).toFixed(1);
  document.getElementById("windText").textContent = windAmp > 0.35
    ? `Wind Gusts: SEVERE (${windSpeed} m/s)`
    : `Wind Gusts: Nominal (${windSpeed} m/s)`;

  // SAM dome pulse when UAV approaches (4.2 -> 6.8s)
  const samAlert = smooth((t - 4.0) / 0.5) * (1 - smooth((t - 6.7) / 0.5));
  document.getElementById("samZone").setAttribute("stroke-width", 2 + 2.5 * samAlert * pulse);

  // Target pings
  tgtX.forEach((tx, idx) => {
    const active = pt.x >= tx - 140 && pt.x <= tx + 110;
    const pg = document.getElementById(`tgtPing${idx}`);
    pg.setAttribute("r", active ? 18 + 14 * pulse : 14);
    pg.setAttribute("opacity", active ? 0.38 : 0.12);
  });

  // Live HUD & right panel updates
  const phaseEl = document.getElementById("phaseText");
  const modeEl = document.getElementById("actPolicyMode");
  const sumEl = document.getElementById("summaryOutcome");
  let cycleMs = 0.21, speed = 38;
  // Exact match to corridor gridlines: y=112 -> C6 (600 m), step 90px per 100 m
  const altM = Math.round(Math.max(100, Math.min(600, 600 - (pt.y - 112) * (100 / 90))));

  if (t < 2.0) {
    phaseEl.textContent = "Phase 1: Nominal Cruise — Tight Formation";
    modeEl.textContent = "PG-ALR Mode: Stage 2 Fast Path (0.209 ms)";
    cycleMs = 0.21; speed = 38;
    sumEl.textContent = "All 12 requirements nominal (low stress)";
  } else if (t < 4.5) {
    phaseEl.textContent = "Phase 2: Gusts & Radar Lock → ECM ON + Climb";
    modeEl.textContent = "PG-ALR Mode: Stage 3 Refine (0.509 ms)";
    cycleMs = 0.51; speed = 31;
    sumEl.textContent = "Stress gate tripped → defensive refinement";
  } else if (t < 6.6) {
    phaseEl.textContent = "Phase 3: SAM Zone Bypass — Corridor 5 Safe";
    modeEl.textContent = "PG-ALR Mode: Stage 3 Refine (0.509 ms)";
    cycleMs = 0.50; speed = 42;
    sumEl.textContent = "SAM engagement avoided; targets tracked";
  } else {
    phaseEl.textContent = "Mission Complete: 12/12 Satisfied · Deadline Met";
    modeEl.textContent = "RS-DRL+ Verified: 70.5% v3 Survival (vs 65% Shield)";
    cycleMs = 0.49; speed = 36;
    sumEl.textContent = "✓ Safe Bypass · 0.49 ms << 20 ms Hard Deadline";
  }

  document.getElementById("hudCycle").textContent = `RS-DRL+ Cycle: ${cycleMs.toFixed(2)} ms`;
  document.getElementById("deadlineBar").setAttribute("width", Math.round(12 + (cycleMs / 20.0) * 208));
  document.getElementById("heartbeatDot").setAttribute("opacity", 0.45 + 0.55 * (0.5 + 0.5 * Math.sin(t * 16)));
  document.getElementById("actSpeedVal").textContent = `${speed} m/s`;
  document.getElementById("actAltVal").textContent = `${altM} m`;

  // Formation / ECM chips
  const fTight = threatFactor < 0.45;
  document.getElementById("actFormVal").textContent = fTight ? "TIGHT" : "LOOSE";
  document.getElementById("actFormBox").setAttribute("fill", fTight ? "#EBF3EF" : "#FBF6EA");
  document.getElementById("actFormBox").setAttribute("stroke", fTight ? "#0B5D3B" : "#B8862B");
  document.getElementById("actFormVal").setAttribute("fill", fTight ? "#0B5D3B" : "#8C6214");

  const eActive = ecmOn > 0.45;
  document.getElementById("actEcmVal").textContent = eActive ? "ON (1)" : "OFF (0)";
  document.getElementById("actEcmBox").setAttribute("fill", eActive ? "#FBF6EA" : "#EBF3F8");
  document.getElementById("actEcmBox").setAttribute("stroke", eActive ? "#B8862B" : "#1B5E8A");
  document.getElementById("actEcmVal").setAttribute("fill", eActive ? "#8C6214" : "#1B5E8A");

  // Highlight contested pills briefly during peak threat (2.2..4.4s)
  const contested = t >= 2.2 && t <= 4.3;
  pillsD.forEach((pObj, i) => {
    const warn = contested && (i === 0 || i === 3);
    pObj.r.setAttribute("fill", warn ? "#FBF6EA" : "#EBF3EF");
    pObj.r.setAttribute("stroke", warn ? "#B8862B" : "#0B5D3B");
    pObj.txt.setAttribute("fill", warn ? "#8C6214" : "#0B5D3B");
    pObj.txt.textContent = `R${i}: ${warn ? "REFINE" : "PASS"}`;
  });
  pillsT.forEach((pObj, i) => {
    const warn = contested && (i === 0 || i === 2);
    pObj.r.setAttribute("fill", warn ? "#FBEEEC" : "#EBF3EF");
    pObj.r.setAttribute("stroke", warn ? "#B43B2E" : "#0B5D3B");
    pObj.txt.setAttribute("fill", warn ? "#B43B2E" : "#0B5D3B");
    pObj.txt.textContent = `R${i+6}: ${warn ? "RISK" : "PASS"}`;
  });
};
window.renderFrame(0, 8.0);
</script>
</body>
</html>
"""


# =============================================================================
# HTML/SVG 2: SLIDE 17 — Lock-Free 3-Path Temporal Separation (1280 x 832)
# =============================================================================
HTML_S17 = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1280px; height: 832px; overflow: hidden; background: #FFFFFF;
    font-family: "Segoe UI", "Inter", system-ui, sans-serif; color: #1A2421;
  }
</style>
</head>
<body>
<svg id="scene" width="1280" height="832" viewBox="0 0 1280 832">
  <defs>
    <marker id="arrBlue" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
      <path d="M0,0.8 L8,4.5 L0,8.2 Z" fill="#1B5E8A"/>
    </marker>
    <marker id="arrOrange" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
      <path d="M0,0.8 L8,4.5 L0,8.2 Z" fill="#B8862B"/>
    </marker>
    <marker id="arrGreen" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
      <path d="M0,0.8 L8,4.5 L0,8.2 Z" fill="#0B5D3B"/>
    </marker>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>

  <rect width="1280" height="832" fill="#FFFFFF"/>

  <!-- Title bar -->
  <text x="640" y="38" text-anchor="middle" font-size="22" font-weight="800" fill="#073B26">RS-DRL Planner: Three-Path Concurrency &amp; Lock-Free Isolation</text>
  <rect x="1040" y="16" width="212" height="28" rx="14" fill="#EBF3EF" stroke="#0B5D3B" stroke-width="1.2"/>
  <text x="1146" y="35" text-anchor="middle" font-size="12" font-weight="700" fill="#0B5D3B">LIVE THREAD TIMELINE</text>

  <!-- Swimlane 1: PATH 1 (INFERENCE) -->
  <g transform="translate(30, 62)">
    <rect width="380" height="656" rx="16" fill="#EBF3F8" stroke="#1B5E8A" stroke-width="2.4"/>
    <rect width="380" height="58" rx="16" fill="#1B5E8A"/>
    <rect y="40" width="380" height="18" fill="#1B5E8A"/>
    <text x="190" y="28" text-anchor="middle" font-size="17" font-weight="800" fill="#FFFFFF">PATH 1: INFERENCE</text>
    <text x="190" y="48" text-anchor="middle" font-size="12.5" font-weight="600" fill="#DCEEF8">Read-Only · &lt; 0.5 ms Critical Path</text>

    <!-- Arrows -->
    <line x1="190" y1="154" x2="190" y2="206" stroke="#1B5E8A" stroke-width="3" marker-end="url(#arrBlue)"/>
    <line x1="190" y1="352" x2="190" y2="410" stroke="#1B5E8A" stroke-width="3" marker-end="url(#arrBlue)"/>
    <line x1="190" y1="506" x2="190" y2="556" stroke="#0B5D3B" stroke-width="3" marker-end="url(#arrGreen)"/>

    <!-- Box 1: State -->
    <rect x="40" y="84" width="300" height="70" rx="10" fill="#FFFFFF" stroke="#1B5E8A" stroke-width="1.6"/>
    <text x="190" y="114" text-anchor="middle" font-size="15" font-weight="700" fill="#073B26">Normalized State Vector sₜ</text>
    <text x="190" y="136" text-anchor="middle" font-size="12" fill="#52605B">sₜ = (cfₜ, ofₜ) ∈ [0, 1]ᵈ  ·  Zero Locks</text>

    <!-- Box 2: Active Network -->
    <rect id="activeNetBox" x="34" y="208" width="312" height="144" rx="12" fill="#FFFFFF" stroke="#0B5D3B" stroke-width="2.8"/>
    <rect x="34" y="208" width="312" height="32" rx="10" fill="#0B5D3B"/>
    <rect x="34" y="226" width="312" height="14" fill="#0B5D3B"/>
    <text x="190" y="230" text-anchor="middle" font-size="13.5" font-weight="700" fill="#FFFFFF">ACTIVE POLICY NETWORK</text>
    <text id="activeVerText" x="190" y="270" text-anchor="middle" font-size="18" font-weight="800" fill="#0B5D3B">θ_active  [Policy v1]</text>
    <text x="190" y="298" text-anchor="middle" font-size="12.5" fill="#52605B">Read-Only Double Buffer · O(1) Forward</text>
    <rect x="78" y="314" width="224" height="24" rx="12" fill="#EBF3EF" stroke="#0B5D3B"/>
    <text x="190" y="331" text-anchor="middle" font-size="12" font-weight="700" fill="#0B5D3B">Deterministic: 0.139 ms</text>

    <!-- Box 3: Selected Action -->
    <rect x="40" y="412" width="300" height="94" rx="10" fill="#FFFFFF" stroke="#1B5E8A" stroke-width="1.6"/>
    <text x="190" y="445" text-anchor="middle" font-size="15" font-weight="700" fill="#073B26">Selected Action a*</text>
    <text x="190" y="469" text-anchor="middle" font-size="12.5" fill="#52605B">a* = argmax Q(sₜ, a; θ_active)</text>
    <text x="190" y="491" text-anchor="middle" font-size="12" font-weight="700" fill="#0B5D3B">Dispatched immediately (no blocking)</text>

    <!-- Box 4: Fast Actuation -->
    <rect x="52" y="558" width="276" height="68" rx="10" fill="#0B5D3B"/>
    <text x="190" y="588" text-anchor="middle" font-size="15" font-weight="800" fill="#FFFFFF">Actuators Executed</text>
    <text id="p1Counter" x="190" y="611" text-anchor="middle" font-size="13" font-weight="600" fill="#D9B25F">Cycles Completed: 0 · Stalls: 0</text>
  </g>

  <!-- Swimlane 2: PATH 2 (ASYNC FEEDBACK / UPPAAL-SMC) -->
  <g transform="translate(450, 62)">
    <rect width="380" height="656" rx="16" fill="#FBF6EA" stroke="#B8862B" stroke-width="2.4"/>
    <rect width="380" height="58" rx="16" fill="#B8862B"/>
    <rect y="40" width="380" height="18" fill="#B8862B"/>
    <text x="190" y="28" text-anchor="middle" font-size="17" font-weight="800" fill="#FFFFFF">PATH 2: ASYNC FEEDBACK</text>
    <text x="190" y="48" text-anchor="middle" font-size="12.5" font-weight="600" fill="#FFF4DC">UPPAAL-SMC Verification (3.82 s)</text>

    <!-- Arrows -->
    <line x1="190" y1="154" x2="190" y2="206" stroke="#B8862B" stroke-width="3" marker-end="url(#arrOrange)"/>
    <line x1="190" y1="362" x2="190" y2="412" stroke="#B8862B" stroke-width="3" marker-end="url(#arrOrange)"/>
    <line x1="190" y1="496" x2="190" y2="546" stroke="#B8862B" stroke-width="3" marker-end="url(#arrOrange)"/>

    <!-- Box 1: Telemetry -->
    <rect x="40" y="84" width="300" height="70" rx="10" fill="#FFFFFF" stroke="#B8862B" stroke-width="1.6"/>
    <text x="190" y="114" text-anchor="middle" font-size="15" font-weight="700" fill="#073B26">Async SPSC Telemetry Queue</text>
    <text x="190" y="136" text-anchor="middle" font-size="12" fill="#52605B">Non-blocking fork: (sₜ, a*, r_env, sₜ₊₁)</text>

    <!-- Box 2: UPPAAL-SMC Progress -->
    <rect x="34" y="208" width="312" height="154" rx="12" fill="#FFFFFF" stroke="#B8862B" stroke-width="2.2"/>
    <text x="190" y="236" text-anchor="middle" font-size="15.5" font-weight="800" fill="#8C6214">UPPAAL-SMC Verifier</text>
    <text x="190" y="260" text-anchor="middle" font-size="12.5" fill="#52605B">N_sim = 4,612 (Chernoff-Hoeffding)</text>
    <text id="smcElapsed" x="190" y="286" text-anchor="middle" font-size="13.5" font-weight="700" fill="#B43B2E">Verifying… 0.00 / 3.82 s</text>
    <rect x="54" y="300" width="272" height="22" rx="11" fill="#EFE4CC"/>
    <rect id="smcProgBar" x="54" y="300" width="8" height="22" rx="11" fill="#B8862B"/>
    <text id="smcStatus" x="190" y="346" text-anchor="middle" font-size="12" font-weight="700" fill="#8C6214">Background thread — Path 1 never waits</text>

    <!-- Box 3: Composite Reward -->
    <rect id="smcRewardBox" x="40" y="414" width="300" height="82" rx="10" fill="#FFFFFF" stroke="#B8862B" stroke-width="1.6"/>
    <text x="190" y="446" text-anchor="middle" font-size="15" font-weight="700" fill="#073B26">Composite Reward Synthesis</text>
    <text id="smcRewardVal" x="190" y="472" text-anchor="middle" font-size="13.5" font-weight="700" fill="#8C6214">Waiting for r_smc ∈ {0, 1}…</text>

    <!-- Box 4: Replay Buffer -->
    <rect x="40" y="548" width="300" height="78" rx="10" fill="#EBF3EF" stroke="#0B5D3B" stroke-width="2"/>
    <text x="190" y="582" text-anchor="middle" font-size="15" font-weight="800" fill="#073B26">SHARED REPLAY BUFFER (𝒟)</text>
    <text x="190" y="606" text-anchor="middle" font-size="12" fill="#52605B">Lock-Free Ring Buffer Storage</text>
  </g>

  <!-- Swimlane 3: PATH 3 (TRAINING & ATOMIC SWAP) -->
  <g transform="translate(870, 62)">
    <rect width="380" height="656" rx="16" fill="#EBF3EF" stroke="#0B5D3B" stroke-width="2.4"/>
    <rect width="380" height="58" rx="16" fill="#073B26"/>
    <rect y="40" width="380" height="18" fill="#073B26"/>
    <text x="190" y="28" text-anchor="middle" font-size="17" font-weight="800" fill="#FFFFFF">PATH 3: TRAINING &amp; SYNC</text>
    <text x="190" y="48" text-anchor="middle" font-size="12.5" font-weight="600" fill="#C9D8D1">Async Gradient &amp; Atomic Pointer Swap</text>

    <!-- Arrows -->
    <line x1="190" y1="154" x2="190" y2="206" stroke="#0B5D3B" stroke-width="3" marker-end="url(#arrGreen)"/>
    <line x1="190" y1="292" x2="190" y2="342" stroke="#0B5D3B" stroke-width="3" marker-end="url(#arrGreen)"/>
    <line x1="190" y1="440" x2="190" y2="492" stroke="#0B5D3B" stroke-width="3" marker-end="url(#arrGreen)"/>

    <rect x="40" y="84" width="300" height="70" rx="10" fill="#FFFFFF" stroke="#0B5D3B" stroke-width="1.6"/>
    <text x="190" y="114" text-anchor="middle" font-size="15" font-weight="700" fill="#073B26">Mini-Batch Sampling</text>
    <text x="190" y="136" text-anchor="middle" font-size="12" fill="#52605B">B = {(s, a, r, s')} sampled from 𝒟</text>

    <rect id="rsBox" x="40" y="208" width="300" height="84" rx="10" fill="#FFFFFF" stroke="#B8862B" stroke-width="1.8"/>
    <text x="190" y="242" text-anchor="middle" font-size="15" font-weight="700" fill="#8C6214">Reward Shaping Engine</text>
    <text x="190" y="268" text-anchor="middle" font-size="12.5" fill="#52605B">If r = 0 &amp; rand &lt; ρ (0.30) → r̃ = 1</text>

    <rect id="gradBox" x="40" y="344" width="300" height="96" rx="10" fill="#FFFFFF" stroke="#0B5D3B" stroke-width="1.8"/>
    <text x="190" y="372" text-anchor="middle" font-size="15" font-weight="700" fill="#073B26">Gradient Descent &amp; Target Sync</text>
    <text x="190" y="396" text-anchor="middle" font-size="12" fill="#52605B">θ_new ← θ − α∇L(θ)  ·  θ' sync / C steps</text>
    <text id="trainProgress" x="190" y="422" text-anchor="middle" font-size="12" font-weight="700" fill="#0B5D3B">Building Policy v2…</text>

    <rect id="swapBox" x="34" y="494" width="312" height="132" rx="12" fill="#FFFFFF" stroke="#B8862B" stroke-width="2.4"/>
    <text x="190" y="532" text-anchor="middle" font-size="15.5" font-weight="800" fill="#8C6214">ATOMIC POINTER SWAP</text>
    <text x="190" y="560" text-anchor="middle" font-size="13" font-weight="700" fill="#073B26">AtomicSwap(θ_active, θ_new)</text>
    <rect x="64" y="578" width="252" height="28" rx="14" fill="#FBF6EA" stroke="#B8862B"/>
    <text id="swapStatus" x="190" y="597" text-anchor="middle" font-size="12" font-weight="700" fill="#8C6214">Zero Mutex · No Torn Reads</text>
  </g>

  <!-- Cross-lane connectors -->
  <!-- Async fork Path1 -> Path2 -->
  <path d="M 370 180 L 490 180" fill="none" stroke="#B8862B" stroke-width="2.8" stroke-dasharray="7,5" marker-end="url(#arrOrange)"/>
  <rect x="394" y="150" width="72" height="22" rx="6" fill="#FFFFFF" stroke="#B8862B"/>
  <text x="430" y="165" text-anchor="middle" font-size="10.5" font-weight="700" fill="#8C6214">Async Fork</text>

  <!-- Replay Buffer Path2 -> Path3 -->
  <path d="M 790 648 L 848 648 L 848 180 L 908 180" fill="none" stroke="#0B5D3B" stroke-width="2.8" stroke-dasharray="7,5" marker-end="url(#arrGreen)"/>

  <!-- Lock-free Atomic Reload arc Path3 -> Path1 routed cleanly in outer left gutter -->
  <path id="swapArc" d="M 1060 688 L 1060 738 L 14 738 L 14 342 L 62 342" fill="none" stroke="#B8862B" stroke-width="3.5" stroke-dasharray="10,6" opacity="0.4" marker-end="url(#arrOrange)"/>
  <circle id="swapToken" cx="1060" cy="688" r="10" fill="#D9A326" stroke="#FFFFFF" stroke-width="2" filter="url(#glow)" opacity="0"/>

  <!-- Animated packets on Path 1 -->
  <g id="p1Packets"></g>
  <!-- Animated packet on Path 2 -->
  <circle id="p2Token" cx="640" cy="180" r="8" fill="#B8862B" stroke="#FFFFFF" stroke-width="2" opacity="0"/>
  <!-- Animated packet on Path 3 -->
  <circle id="p3Token" cx="1060" cy="180" r="8" fill="#0B5D3B" stroke="#FFFFFF" stroke-width="2" opacity="0"/>

  <!-- Bottom summary strip -->
  <g transform="translate(30, 756)">
    <rect width="1220" height="58" rx="12" fill="#073B26"/>
    <text id="footerBanner" x="610" y="36" text-anchor="middle" font-size="16" font-weight="700" fill="#FBF6EA">Real-time control loop stays isolated from 3.82 s UPPAAL-SMC &amp; gradient updates</text>
  </g>
</svg>

<script>
const SVG_NS = "http://www.w3.org/2000/svg";
const p1Group = document.getElementById("p1Packets");
const p1Dots = [0,1,2].map(() => {
  const c = document.createElementNS(SVG_NS, "circle");
  c.setAttribute("r", "9"); c.setAttribute("fill", "#2AD17E");
  c.setAttribute("stroke", "#073B26"); c.setAttribute("stroke-width", "2");
  c.setAttribute("filter", "url(#glow)");
  p1Group.appendChild(c);
  return c;
});

function clamp(x,a=0,b=1){return Math.max(a,Math.min(b,x));}
function smooth(x){const c=clamp(x);return c*c*(3-2*c);}

window.renderFrame = function(t, dur) {
  const tRun = Math.min(t, 7.6);
  // Path 1 fires a packet every 0.72 seconds — NEVER stops!
  const cyclePeriod = 0.72;
  const cyclesDone = Math.floor(tRun / cyclePeriod) + 1;
  p1Dots.forEach((dot, i) => {
    const local = ((tRun - i * 0.24) % cyclePeriod + cyclePeriod) % cyclePeriod;
    const p = local / cyclePeriod;
    const y = 180 + p * 440;
    dot.setAttribute("cx", 220);
    dot.setAttribute("cy", y);
    dot.setAttribute("opacity", i === 0 ? 1 : 0.42);
  });
  document.getElementById("p1Counter").textContent = `Cycles Completed: ${cyclesDone} · Stalls: 0 ms`;

  // Path 2: UPPAAL-SMC slow progress 0.4 -> 4.6s (representing 3.82s!)
  const smcP = clamp((tRun - 0.3) / 4.2, 0, 1);
  const smcSec = (smcP * 3.82).toFixed(2);
  document.getElementById("smcProgBar").setAttribute("width", Math.max(8, Math.round(smcP * 272)));
  if (smcP < 1) {
    document.getElementById("smcElapsed").textContent = `Verifying… ${smcSec} / 3.82 s`;
    document.getElementById("smcStatus").textContent = "Slow background run — Path 1 keeps ticking!";
    document.getElementById("smcRewardVal").textContent = "Waiting for r_smc ∈ {0, 1}…";
    document.getElementById("smcRewardBox").setAttribute("fill", "#FFFFFF");
  } else {
    document.getElementById("smcElapsed").textContent = `✓ Done: 3.82 s (4,612 traces)`;
    document.getElementById("smcStatus").textContent = "r_smc returned asynchronously";
    document.getElementById("smcRewardVal").textContent = "✓ r = r_env · r_smc → Pushed to 𝒟";
    document.getElementById("smcRewardBox").setAttribute("fill", "#EBF3EF");
  }

  // P2 token drops to replay buffer after SMC completes
  const p2p = clamp((tRun - 4.5) / 0.7, 0, 1);
  const p2Tok = document.getElementById("p2Token");
  if (p2p > 0 && p2p < 1) {
    p2Tok.setAttribute("opacity", 1);
    p2Tok.setAttribute("cy", 480 + p2p * 140);
  } else { p2Tok.setAttribute("opacity", 0); }

  // Path 3 trains v2 during 4.8 -> 6.0s
  const gradP = clamp((tRun - 4.8) / 1.15, 0, 1);
  const p3Tok = document.getElementById("p3Token");
  if (gradP > 0 && gradP < 1) {
    p3Tok.setAttribute("opacity", 1);
    p3Tok.setAttribute("cy", 180 + gradP * 380);
    document.getElementById("gradBox").setAttribute("fill", "#FBF6EA");
    document.getElementById("trainProgress").textContent = `Optimizing v2… ${Math.round(gradP*100)}%`;
  } else if (gradP >= 1) {
    p3Tok.setAttribute("opacity", 0);
    document.getElementById("gradBox").setAttribute("fill", "#FFFFFF");
    document.getElementById("trainProgress").textContent = "✓ Policy v2 Ready for Atomic Swap";
  } else {
    p3Tok.setAttribute("opacity", 0);
  }

  // Atomic Pointer Swap travels along bottom arc (6.0 -> 7.0s)
  const swapArc = document.getElementById("swapArc");
  const arcLen = swapArc.getTotalLength();
  const swapP = clamp((tRun - 6.0) / 0.95, 0, 1);
  const swapTok = document.getElementById("swapToken");
  if (swapP > 0 && swapP < 1) {
    const pt = swapArc.getPointAtLength(swapP * arcLen);
    swapTok.setAttribute("cx", pt.x);
    swapTok.setAttribute("cy", pt.y);
    swapTok.setAttribute("opacity", 1);
    swapArc.setAttribute("opacity", 1);
    document.getElementById("swapBox").setAttribute("fill", "#FBF6EA");
    document.getElementById("swapStatus").textContent = "Swapping pointer atomically…";
  } else if (swapP >= 1) {
    swapTok.setAttribute("opacity", 0);
    swapArc.setAttribute("opacity", 0.95);
    document.getElementById("swapBox").setAttribute("fill", "#EBF3EF");
    document.getElementById("swapStatus").textContent = "✓ Swapped! 0 ms Lock · 0 Torn Reads";
    document.getElementById("activeVerText").textContent = "θ_active  [Policy v2 ✓]";
    document.getElementById("activeNetBox").setAttribute("stroke", "#B8862B");
    document.getElementById("activeNetBox").setAttribute("stroke-width", "4");
    document.getElementById("footerBanner").textContent =
      `✓ ${cyclesDone} Inference Cycles Completed · 0 ms Blocking · Atomic Swap v1 → v2 Succeeded`;
  } else {
    swapTok.setAttribute("opacity", 0);
    swapArc.setAttribute("opacity", 0.3);
  }
};
window.renderFrame(0, 9.0);
</script>
</body>
</html>
"""


# =============================================================================
# HTML/SVG 3: SLIDE 23 — PG-ALR 3-Stage Elastic Hierarchy (1280 x 896)
# =============================================================================
HTML_S23 = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1280px; height: 896px; overflow: hidden; background: #FFFFFF;
    font-family: "Segoe UI", "Inter", system-ui, sans-serif; color: #1A2421;
  }
</style>
</head>
<body>
<svg id="scene" width="1280" height="896" viewBox="0 0 1280 896">
  <defs>
    <marker id="arrDark" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
      <path d="M0,0.8 L8,4.5 L0,8.2 Z" fill="#073B26"/>
    </marker>
    <marker id="arrGreen" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
      <path d="M0,0.8 L8,4.5 L0,8.2 Z" fill="#0B5D3B"/>
    </marker>
    <marker id="arrRed" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
      <path d="M0,0.8 L8,4.5 L0,8.2 Z" fill="#B43B2E"/>
    </marker>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>

  <rect width="1280" height="896" fill="#FFFFFF"/>

  <!-- Header -->
  <text x="42" y="42" font-size="22" font-weight="800" fill="#073B26">PG-ALR Elastic 3-Stage Hierarchy (CA-EPV)</text>
  <rect id="episodeBadge" x="860" y="16" width="384" height="34" rx="17" fill="#EBF3EF" stroke="#0B5D3B" stroke-width="1.8"/>
  <text id="episodeText" x="1052" y="39" text-anchor="middle" font-size="14" font-weight="800" fill="#0B5D3B">RUN A — Nominal State (Fast Path)</text>

  <!-- Telemetry input -->
  <rect id="boxInput" x="250" y="70" width="540" height="66" rx="12" fill="#F8FAF9" stroke="#073B26" stroke-width="2"/>
  <text x="520" y="99" text-anchor="middle" font-size="16" font-weight="700" fill="#073B26">Runtime State Telemetry:  s = (cf, of)</text>
  <text id="inputDetail" x="520" y="122" text-anchor="middle" font-size="12.5" fill="#52605B">Triggered when Analyze detects min_k M_k(s) &lt; τ_k</text>
  <line x1="520" y1="136" x2="520" y2="174" stroke="#073B26" stroke-width="3" marker-end="url(#arrDark)"/>

  <!-- Stage 1 -->
  <rect id="boxS1" x="210" y="176" width="620" height="78" rx="12" fill="#EBF3F8" stroke="#1B5E8A" stroke-width="2.4"/>
  <rect x="706" y="162" width="110" height="24" rx="12" fill="#1B5E8A"/>
  <text x="761" y="179" text-anchor="middle" font-size="11.5" font-weight="700" fill="#FFFFFF">O(1) Inference</text>
  <text x="520" y="210" text-anchor="middle" font-size="17" font-weight="800" fill="#1B5E8A">Stage 1: Nominal Policy Proposal (SG-OS)</text>
  <text x="520" y="236" text-anchor="middle" font-size="13.5" fill="#1A2421">a₀ = argmax Q_MU(s, a)  ·  Compiled Latency: 0.139 ms</text>
  <line x1="520" y1="254" x2="520" y2="294" stroke="#073B26" stroke-width="3" marker-end="url(#arrDark)"/>

  <!-- Stage 2: Margin & Stress Gate -->
  <rect id="boxS2" x="195" y="296" width="650" height="94" rx="14" fill="#FBF6EA" stroke="#B8862B" stroke-width="2.6"/>
  <text x="520" y="328" text-anchor="middle" font-size="17" font-weight="800" fill="#8C6214">Stage 2: Margin &amp; Environmental Stress Gate</text>
  <text id="gateFormula" x="520" y="355" text-anchor="middle" font-size="14" font-weight="700" fill="#1A2421">Check:  Δ_min(s, a₀) ≥ 0   AND   E(of) ≤ ε_threshold (0.60)</text>
  <text id="gateResult" x="520" y="378" text-anchor="middle" font-size="12.5" font-weight="700" fill="#52605B">Evaluating nominal proposal a₀ across K surrogates…</text>

  <!-- YES Branch -> Right Fast Path -->
  <path id="yesPath" d="M 845 343 L 1068 343 L 1068 468" fill="none" stroke="#0B5D3B" stroke-width="3.5" marker-end="url(#arrGreen)"/>
  <rect x="886" y="315" width="144" height="24" rx="12" fill="#0B5D3B"/>
  <text x="958" y="331" text-anchor="middle" font-size="11.5" font-weight="800" fill="#FFFFFF">YES (Nominal Safe)</text>

  <rect id="boxFast" x="920" y="470" width="296" height="126" rx="14" fill="#EBF3EF" stroke="#0B5D3B" stroke-width="2.6"/>
  <text x="1068" y="508" text-anchor="middle" font-size="17" font-weight="800" fill="#0B5D3B">Fast-Path Execution</text>
  <text x="1068" y="536" text-anchor="middle" font-size="14" fill="#1A2421">Direct accept: a* = a₀</text>
  <rect x="970" y="552" width="196" height="28" rx="14" fill="#0B5D3B"/>
  <text x="1068" y="571" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">Total: 0.209 ms</text>

  <!-- NO Branch -> Down to Stage 3 -->
  <line id="noPath" x1="440" y1="390" x2="440" y2="438" stroke="#B43B2E" stroke-width="3.5" marker-end="url(#arrRed)"/>
  <rect x="454" y="400" width="184" height="24" rx="12" fill="#B43B2E"/>
  <text x="546" y="416" text-anchor="middle" font-size="11.5" font-weight="800" fill="#FFFFFF">NO (Risk / Stress Alert)</text>

  <!-- Stage 3: PG-ALR Refinement -->
  <rect id="boxS3" x="48" y="440" width="820" height="196" rx="14" fill="#FBEEEC" stroke="#B43B2E" stroke-width="2.5"/>
  <rect x="698" y="426" width="146" height="24" rx="12" fill="#B43B2E"/>
  <text x="771" y="443" text-anchor="middle" font-size="11.5" font-weight="700" fill="#FFFFFF">O(m·K) Bounded</text>
  <text x="458" y="472" text-anchor="middle" font-size="17" font-weight="800" fill="#8C281E">Stage 3: Policy-Guided Local Refinement (PG-ALR)</text>
  <text x="458" y="497" text-anchor="middle" font-size="12.5" fill="#52605B">TreeSHAP Top-m (m = 3) · 1-step L₁ SIMD sweep · ≤ 2m+1 = 7 candidates (illustrative Δ)</text>

  <!-- 7 candidate chips -->
  <g id="candChips" transform="translate(86, 518)"></g>

  <text id="s3Status" x="458" y="616" text-anchor="middle" font-size="13" font-weight="700" fill="#8C281E">Idle (skipped on nominal fast path)</text>

  <!-- Convergence lines to Executor -->
  <path d="M 458 636 L 458 674" fill="none" stroke="#073B26" stroke-width="3.2" marker-end="url(#arrDark)"/>
  <path d="M 1068 596 L 1068 708 L 896 708" fill="none" stroke="#0B5D3B" stroke-width="3.2" marker-end="url(#arrGreen)"/>

  <!-- Executor -->
  <rect id="boxExec" x="120" y="676" width="772" height="66" rx="12" fill="#073B26"/>
  <text id="execTitle" x="506" y="706" text-anchor="middle" font-size="17" font-weight="800" fill="#FFFFFF">Executor: Dispatch Verified Action a*</text>
  <text id="execSub" x="506" y="728" text-anchor="middle" font-size="12.5" fill="#D9B25F">Hard Real-Time Control Deadline: 20 ms</text>

  <!-- Bottom Latency Meter Comparison Strip -->
  <g transform="translate(48, 764)">
    <rect width="1184" height="106" rx="12" fill="#F8FAF9" stroke="#D4DFDA" stroke-width="1.8"/>
    <text x="22" y="28" font-size="14" font-weight="800" fill="#073B26">Elastic Latency vs. Hard 20 ms Control Deadline (Compiled Numba + TorchScript)</text>

    <!-- Fast path bar -->
    <text x="22" y="58" font-size="12.5" font-weight="700" fill="#0B5D3B">Fast Path (Run A):</text>
    <rect x="200" y="45" width="840" height="16" rx="8" fill="#E4ECE7"/>
    <rect id="barFast" x="200" y="45" width="8" height="16" rx="8" fill="#0B5D3B"/>
    <text id="lblFast" x="280" y="58" font-size="12.5" font-weight="700" fill="#0B5D3B">0.209 ms (95× faster than deadline)</text>

    <!-- Stage 3 bar -->
    <text x="22" y="88" font-size="12.5" font-weight="700" fill="#B43B2E">PG-ALR (Run B):</text>
    <rect x="200" y="75" width="840" height="16" rx="8" fill="#E4ECE7"/>
    <rect id="barRef" x="200" y="75" width="8" height="16" rx="8" fill="#B8862B"/>
    <text id="lblRef" x="280" y="88" font-size="12.5" font-weight="700" fill="#8C6214">Median 0.509 ms · Worst-Case 0.977 ms (&gt;20× margin)</text>

    <!-- 20ms deadline tick -->
    <line x1="1040" y1="38" x2="1040" y2="98" stroke="#B43B2E" stroke-width="2.6" stroke-dasharray="5,3"/>
    <text x="1052" y="72" font-size="12.5" font-weight="800" fill="#B43B2E">20 ms Limit</text>
  </g>

  <!-- Animated Decision Token -->
  <circle id="tok" cx="520" cy="100" r="14" fill="#0B5D3B" stroke="#FFFFFF" stroke-width="3" filter="url(#glow)"/>
</svg>

<script>
const SVG_NS = "http://www.w3.org/2000/svg";
const candNames = ["a₀ (nom)", "d₁ (+1)", "d₁ (−1)", "d₂ (+1)", "d₂ (−1)", "d₃ (+1)", "d₃ (−1)"];
const candScores = ["Δ=−0.08", "Δ=+0.02", "Δ=−0.14", "Δ=+0.19 ★", "Δ=−0.03", "Δ=+0.05", "Pruned"];
const chipGroup = document.getElementById("candChips");
const chips = candNames.map((nm, i) => {
  const g = document.createElementNS(SVG_NS, "g");
  g.setAttribute("transform", `translate(${i * 107}, 0)`);
  const r = document.createElementNS(SVG_NS, "rect");
  r.setAttribute("width", "98"); r.setAttribute("height", "68"); r.setAttribute("rx", "10");
  r.setAttribute("fill", "#FFFFFF"); r.setAttribute("stroke", "#D4DFDA"); r.setAttribute("stroke-width", "1.6");
  const t1 = document.createElementNS(SVG_NS, "text");
  t1.setAttribute("x", "49"); t1.setAttribute("y", "26"); t1.setAttribute("text-anchor", "middle");
  t1.setAttribute("font-size", "12.5"); t1.setAttribute("font-weight", "800"); t1.setAttribute("fill", "#1A2421");
  t1.textContent = nm;
  const t2 = document.createElementNS(SVG_NS, "text");
  t2.setAttribute("x", "49"); t2.setAttribute("y", "50"); t2.setAttribute("text-anchor", "middle");
  t2.setAttribute("font-size", "11"); t2.setAttribute("font-weight", "700"); t2.setAttribute("fill", "#52605B");
  t2.textContent = candScores[i];
  g.appendChild(r); g.appendChild(t1); g.appendChild(t2);
  chipGroup.appendChild(g);
  return {r, t1, t2};
});

function lerp(a,b,u){return a+(b-a)*u;}
function clamp(x,a=0,b=1){return Math.max(a,Math.min(b,x));}
function ease(x){const c=clamp(x);return c*c*(3-2*c);}

function interpPath(pts, u) {
  const n = pts.length - 1;
  const f = clamp(u) * n;
  const idx = Math.min(n - 1, Math.floor(f));
  const local = f - idx;
  return [lerp(pts[idx][0], pts[idx+1][0], local), lerp(pts[idx][1], pts[idx+1][1], local)];
}

const tok = document.getElementById("tok");
const runAPts = [[520,103],[520,215],[520,343],[845,343],[1068,343],[1068,533],[1068,708],[700,708]];
const runBPts = [[520,103],[520,215],[520,343],[440,390],[440,468],[458,552],[458,708]];

window.renderFrame = function(t, dur) {
  // Reset chips helper
  const setChips = (mode, sweepIdx=-1) => {
    chips.forEach((c, i) => {
      if (mode === "idle") {
        c.r.setAttribute("fill", "#FFFFFF"); c.r.setAttribute("stroke", "#D4DFDA");
        c.t2.setAttribute("fill", "#85918D");
      } else if (mode === "sweep") {
        const visited = i <= sweepIdx;
        const best = i === 3 && visited;
        const pruned = i === 6 && visited;
        c.r.setAttribute("fill", best ? "#D7E7DF" : (pruned ? "#EFEFEF" : (visited ? "#FBF6EA" : "#FFFFFF")));
        c.r.setAttribute("stroke", best ? "#0B5D3B" : (pruned ? "#999" : (visited ? "#B8862B" : "#D4DFDA")));
        c.r.setAttribute("stroke-width", best ? "3" : "1.8");
        c.t2.setAttribute("fill", best ? "#0B5D3B" : (pruned ? "#777" : "#52605B"));
      } else {
        const best = i === 3;
        const pruned = i === 6;
        c.r.setAttribute("fill", best ? "#D7E7DF" : (pruned ? "#EFEFEF" : "#FFFFFF"));
        c.r.setAttribute("stroke", best ? "#0B5D3B" : (pruned ? "#999" : "#D4DFDA"));
        c.r.setAttribute("stroke-width", best ? "3" : "1.6");
        c.t2.setAttribute("fill", best ? "#0B5D3B" : (pruned ? "#777" : "#52605B"));
      }
    });
  };

  if (t < 3.6) {
    // RUN A: NOMINAL FAST PATH
    const u = ease(t / 3.2);
    const [x, y] = interpPath(runAPts, u);
    tok.setAttribute("cx", x); tok.setAttribute("cy", y);
    tok.setAttribute("opacity", "1");
    tok.setAttribute("fill", "#0B5D3B");
    document.getElementById("episodeText").textContent = "RUN A — Nominal State (Fast Path)";
    document.getElementById("episodeBadge").setAttribute("fill", "#EBF3EF");
    document.getElementById("episodeBadge").setAttribute("stroke", "#0B5D3B");
    document.getElementById("episodeText").setAttribute("fill", "#0B5D3B");
    document.getElementById("inputDetail").textContent = "Low stress E(of) = 0.24 ≤ 0.60  ·  Nominal safety margin Δ_min = +0.18";
    document.getElementById("gateResult").textContent = t > 1.0 ? "✓ PASS: Δ_min ≥ 0 AND E(of) ≤ 0.60 → Taking Fast Path!" : "Checking Δ_min(s, a₀) and stress E(of)…";
    document.getElementById("gateResult").setAttribute("fill", t > 1.0 ? "#0B5D3B" : "#52605B");
    document.getElementById("boxFast").setAttribute("fill", t > 1.8 ? "#D7E7DF" : "#EBF3EF");
    document.getElementById("boxS3").setAttribute("opacity", "0.45");
    document.getElementById("s3Status").textContent = "Skipped (nominal safe — zero overhead)";
    setChips("idle");
    document.getElementById("barFast").setAttribute("width", Math.round(10 + 18 * clamp((t - 2.2) / 0.8)));
    document.getElementById("barRef").setAttribute("width", 8);
    document.getElementById("execTitle").textContent = t > 2.8 ? "✓ Dispatched a* = a₀  in  0.209 ms" : "Executor: Dispatch Verified Action a*";
  } else if (t < 7.8) {
    // RUN B: HIGH STRESS / REFINEMENT
    const tr = t - 3.6;
    const u = ease(tr / 3.8);
    const [x, y] = interpPath(runBPts, u);
    tok.setAttribute("cx", x); tok.setAttribute("cy", y);
    tok.setAttribute("opacity", (tr > 1.35 && tr < 3.15) ? "0" : "1");
    tok.setAttribute("fill", tr < 1.2 ? "#B8862B" : (tr < 2.8 ? "#B43B2E" : "#0B5D3B"));
    document.getElementById("episodeText").textContent = "RUN B — High Stress (PG-ALR Refinement)";
    document.getElementById("episodeBadge").setAttribute("fill", "#FBEEEC");
    document.getElementById("episodeBadge").setAttribute("stroke", "#B43B2E");
    document.getElementById("episodeText").setAttribute("fill", "#B43B2E");
    document.getElementById("inputDetail").textContent = "High stress E(of) = 0.82 > 0.60  ·  Nominal Δ_min = −0.08 (Predicted Risk)";
    document.getElementById("gateResult").textContent = tr > 1.0 ? "✗ ALERT: Gate tripped → Triggering Stage 3 Top-m SIMD Sweep!" : "Checking Δ_min(s, a₀) and stress E(of)…";
    document.getElementById("gateResult").setAttribute("fill", tr > 1.0 ? "#B43B2E" : "#52605B");
    document.getElementById("boxFast").setAttribute("fill", "#EBF3EF");
    document.getElementById("boxS3").setAttribute("opacity", "1.0");
    if (tr > 1.5) {
      const si = Math.min(6, Math.floor((tr - 1.5) / 0.22));
      setChips("sweep", si);
      document.getElementById("s3Status").textContent = si >= 3
        ? "✓ Safe candidate d₂ (+1) found! Δ = +0.19 ≥ 0 (Selected as a*)"
        : "Evaluating L₁ neighbors in parallel (SIMD)…";
    } else {
      setChips("idle");
      document.getElementById("s3Status").textContent = "Preparing Top-3 TreeSHAP sensitive axes…";
    }
    document.getElementById("barFast").setAttribute("width", 28);
    document.getElementById("barRef").setAttribute("width", Math.round(10 + 48 * clamp((tr - 2.2) / 0.9)));
    document.getElementById("execTitle").textContent = tr > 3.2 ? "✓ Dispatched Safe a* = d₂(+1)  in  0.509 ms" : "Executor: Dispatch Verified Action a*";
  } else {
    // Final hold state (shows both clearly for poster / end-of-slide)
    tok.setAttribute("cx", 506); tok.setAttribute("cy", 708); tok.setAttribute("opacity", 0);
    document.getElementById("episodeText").textContent = "Both Paths Verified · Max 0.977 ms ≪ 20 ms";
    document.getElementById("episodeBadge").setAttribute("fill", "#EBF3EF");
    document.getElementById("episodeBadge").setAttribute("stroke", "#0B5D3B");
    document.getElementById("episodeText").setAttribute("fill", "#0B5D3B");
    document.getElementById("boxS3").setAttribute("opacity", "1.0");
    document.getElementById("boxFast").setAttribute("fill", "#D7E7DF");
    setChips("final");
    document.getElementById("s3Status").textContent = "✓ Selected a* = d₂(+1) (Δ = +0.19) in 0.509 ms median";
    document.getElementById("gateResult").textContent = "Fast Path: 0.209 ms (Safe)  |  Refinement: 0.509 ms (High Stress)";
    document.getElementById("gateResult").setAttribute("fill", "#073B26");
    document.getElementById("barFast").setAttribute("width", 28);
    document.getElementById("barRef").setAttribute("width", 58);
    document.getElementById("execTitle").textContent = "Elastic Execution: 0.209 ms (Fast) · 0.509 ms (Refine) · 0.977 ms (Max)";
  }
};
window.renderFrame(0, 9.0);
</script>
</body>
</html>
"""


# =============================================================================
# HTML/SVG 4 (EXTENDED): SLIDE 18 — Bernoulli Reward Shaping (1440 x 384)
# =============================================================================
HTML_S18 = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1440px; height: 384px; overflow: hidden; background: #FFFFFF;
    font-family: "Segoe UI", "Inter", system-ui, sans-serif; color: #1A2421;
  }
</style>
</head>
<body>
<svg id="scene" width="1440" height="384" viewBox="0 0 1440 384">
  <defs>
    <marker id="aD" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
      <path d="M0,0.8 L8,4.5 L0,8.2 Z" fill="#073B26"/>
    </marker>
    <marker id="aG" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
      <path d="M0,0.8 L8,4.5 L0,8.2 Z" fill="#0B5D3B"/>
    </marker>
    <marker id="aR" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
      <path d="M0,0.8 L8,4.5 L0,8.2 Z" fill="#B43B2E"/>
    </marker>
  </defs>
  <rect width="1440" height="384" fill="#FFFFFF"/>

  <!-- Sample Transition -->
  <rect x="44" y="138" width="218" height="108" rx="12" fill="#F8FAF9" stroke="#073B26" stroke-width="2.4"/>
  <text x="153" y="182" text-anchor="middle" font-size="17" font-weight="800" fill="#073B26">Sample Transition</text>
  <text x="153" y="210" text-anchor="middle" font-size="13.5" fill="#52605B">from 𝒟: (s, a, r = 0, s')</text>
  <line x1="262" y1="192" x2="328" y2="192" stroke="#073B26" stroke-width="3" marker-end="url(#aD)"/>

  <!-- Decision Diamond -->
  <polygon id="diamond" points="454,84 580,192 454,300 328,192" fill="#FBF6EA" stroke="#B8862B" stroke-width="3"/>
  <text x="454" y="176" text-anchor="middle" font-size="15.5" font-weight="800" fill="#8C6214">Is  r = 0</text>
  <text x="454" y="198" text-anchor="middle" font-size="14" font-weight="700" fill="#8C6214">AND</text>
  <text x="454" y="220" text-anchor="middle" font-size="14.5" font-weight="800" fill="#8C6214">rand(0,1) &lt; ρ ?</text>

  <!-- YES Path -->
  <path d="M 454 84 L 454 66 L 634 66" fill="none" stroke="#0B5D3B" stroke-width="3" marker-end="url(#aG)"/>
  <text x="530" y="56" font-size="13" font-weight="800" fill="#0B5D3B">YES (prob ρ = 0.30)</text>
  <rect id="yesBox" x="636" y="28" width="224" height="78" rx="12" fill="#EBF3EF" stroke="#0B5D3B" stroke-width="2.4"/>
  <text x="748" y="60" text-anchor="middle" font-size="15.5" font-weight="800" fill="#0B5D3B">Inject Optimistic Reward</text>
  <text x="748" y="88" text-anchor="middle" font-size="16" font-weight="800" fill="#073B26">r̃ = 1.0</text>
  <path d="M 860 66 L 916 66 L 916 172 L 948 172" fill="none" stroke="#0B5D3B" stroke-width="3" marker-end="url(#aG)"/>

  <!-- NO Path -->
  <path d="M 454 300 L 454 318 L 634 318" fill="none" stroke="#B43B2E" stroke-width="3" marker-end="url(#aR)"/>
  <text x="530" y="340" font-size="13" font-weight="800" fill="#B43B2E">NO (prob 1 − ρ = 0.70)</text>
  <rect id="noBox" x="636" y="278" width="224" height="78" rx="12" fill="#FBEEEC" stroke="#B43B2E" stroke-width="2.4"/>
  <text x="748" y="310" text-anchor="middle" font-size="15.5" font-weight="800" fill="#B43B2E">Preserve Base Reward</text>
  <text x="748" y="338" text-anchor="middle" font-size="16" font-weight="800" fill="#8C281E">r̃ = r</text>
  <path d="M 860 318 L 916 318 L 916 212 L 948 212" fill="none" stroke="#B43B2E" stroke-width="3" marker-end="url(#aR)"/>

  <!-- Bellman Target -->
  <rect x="950" y="136" width="236" height="112" rx="12" fill="#EBF3F8" stroke="#1B5E8A" stroke-width="2.5"/>
  <text x="1068" y="176" text-anchor="middle" font-size="16.5" font-weight="800" fill="#1B5E8A">Bellman TD Target</text>
  <text x="1068" y="208" text-anchor="middle" font-size="14" font-weight="700" fill="#073B26">y = r̃ + γ max Q(s', a'; θ')</text>
  <line x1="1186" y1="192" x2="1228" y2="192" stroke="#073B26" stroke-width="3" marker-end="url(#aD)"/>

  <!-- Update Policy -->
  <rect x="1230" y="138" width="168" height="108" rx="12" fill="#073B26"/>
  <text x="1314" y="182" text-anchor="middle" font-size="16" font-weight="800" fill="#FFFFFF">Update Policy</text>
  <text x="1314" y="212" text-anchor="middle" font-size="14" font-weight="600" fill="#D9B25F">θ ← θ − α∇L(θ)</text>

  <!-- Live coin status badge -->
  <rect x="332" y="14" width="244" height="32" rx="16" fill="#FFFFFF" stroke="#B8862B" stroke-width="1.5"/>
  <text id="coinText" x="454" y="35" text-anchor="middle" font-size="13" font-weight="700" fill="#8C6214">Bernoulli(ρ = 0.30) Sampling…</text>

  <!-- Moving Token -->
  <circle id="tok" cx="153" cy="192" r="12" fill="#0B5D3B" stroke="#FFFFFF" stroke-width="2.5"/>
</svg>
<script>
const trials = [
  {u: 0.74, yes: false},
  {u: 0.18, yes: true},
  {u: 0.52, yes: false},
];
function lerp(a,b,u){return a+(b-a)*u;}
function clamp(x,a=0,b=1){return Math.max(a,Math.min(b,x));}
function interp(pts,u){
  const n=pts.length-1, f=clamp(u)*n, i=Math.min(n-1,Math.floor(f)), l=f-i;
  return [lerp(pts[i][0],pts[i+1][0],l), lerp(pts[i][1],pts[i+1][1],l)];
}
const pYes = [[153,192],[454,192],[454,66],[748,66],[916,66],[916,172],[1068,192],[1314,192]];
const pNo  = [[153,192],[454,192],[454,318],[748,318],[916,318],[916,212],[1068,192],[1314,192]];

window.renderFrame = function(t, dur) {
  const tok = document.getElementById("tok");
  if (t < 6.3) {
    const k = Math.min(2, Math.floor(t / 2.1));
    const local = (t - k * 2.1) / 2.1;
    const tr = trials[k];
    const [x,y] = interp(tr.yes ? pYes : pNo, local);
    tok.setAttribute("cx", x); tok.setAttribute("cy", y);
    tok.setAttribute("opacity", 1);
    tok.setAttribute("fill", local < 0.25 ? "#073B26" : (tr.yes ? "#0B5D3B" : "#B43B2E"));
    document.getElementById("coinText").textContent =
      `Sample ${k+1}: rand=${tr.u.toFixed(2)} ${tr.yes ? "< 0.30 → r̃ = 1" : "≥ 0.30 → r̃ = 0"}`;
    document.getElementById("yesBox").setAttribute("fill", tr.yes && local > 0.3 ? "#D7E7DF" : "#EBF3EF");
    document.getElementById("noBox").setAttribute("fill", !tr.yes && local > 0.3 ? "#F3D3CF" : "#FBEEEC");
  } else {
    tok.setAttribute("opacity", 0);
    document.getElementById("yesBox").setAttribute("fill", "#D7E7DF");
    document.getElementById("noBox").setAttribute("fill", "#FBEEEC");
    document.getElementById("coinText").textContent = "Breaks zero-gradient symmetry without HER";
  }
};
window.renderFrame(0, 7.5);
</script>
</body>
</html>
"""


# =============================================================================
# MATPLOTLIB: SLIDE 24 — Proposition 1 L1 Pruning & O(m·K) Growth (1600 x 544)
# =============================================================================
def render_s24_prop1(fps: int = 30, duration_s: float = 8.0, preview_gif: bool = False) -> None:
    name = "anim_s24_prop1_l1_pruning"
    width, height = 1600, 544
    n_frames = int(round(duration_s * fps))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    mp4_path = OUT_DIR / f"{name}.mp4"
    poster_path = OUT_DIR / f"{name}_poster.png"

    print(f"[{name}] Rendering {n_frames} frames ({width}x{height} @ {fps}fps, {duration_s:.1f}s) via Matplotlib...")
    proc = _open_ffmpeg_pipe(mp4_path, width, height, fps)
    assert proc.stdin is not None

    d_arr = np.arange(1, 38)
    y_linf = 3.0 ** d_arr
    y_l1_full = 2.0 * d_arr + 1.0
    y_prop1 = np.full_like(d_arr, 7.0, dtype=float)

    diags = [(-1, 1), (1, 1), (-1, -1), (1, -1)]
    valid_card = [(0, 1), (-1, 0), (1, 0)]
    pruned_bound = [(0, -1)]

    dpi = 100
    fig = plt.figure(figsize=(width / dpi, height / dpi), dpi=dpi, facecolor=WHITE)
    last_png = b""

    def smooth(x: float) -> float:
        c = max(0.0, min(1.0, x))
        return c * c * (3.0 - 2.0 * c)

    for idx in range(n_frames):
        t = idx / fps
        fig.clf()

        # Two clean side-by-side panels
        ax1 = fig.add_axes([0.055, 0.135, 0.405, 0.74], facecolor=CANVAS)
        ax2 = fig.add_axes([0.535, 0.135, 0.440, 0.74], facecolor=CANVAS)

        # ---- PANEL (a): Geometric L1 Neighborhood Pruning ----
        ax1.set_xlim(-2.45, 2.45)
        ax1.set_ylim(-2.45, 2.55)
        ax1.set_xticks([-2, -1, 0, 1, 2])
        ax1.set_yticks([-2, -1, 0, 1, 2])
        ax1.grid(True, linestyle=":", color=BORDER, linewidth=0.9)
        ax1.set_xlabel("Sensitive Dimension $j_1 \\in \\mathrm{Top\\text{-}}m$", fontsize=11.5, color=INK)
        ax1.set_ylabel("Sensitive Dimension $j_2 \\in \\mathrm{Top\\text{-}}m$", fontsize=11.5, color=INK)
        ax1.set_title("(a) Geometric $L_1$ Pruning (2D Slice of $m=3$)", fontsize=13.5, fontweight="bold", color=FOREST, pad=24)
        for sp in ax1.spines.values():
            sp.set_color(BORDER)

        # Always show nominal center a_0
        ax1.scatter([0], [0], s=220, marker="*", color=FOREST, zorder=6, label="Nominal $a_0$")
        ax1.text(0.12, 0.16, "$a_0$", fontsize=11, fontweight="bold", color=FOREST)

        # Phase 1: Full L_inf grid appears (0.0 -> 1.2s)
        a_grid = smooth((t - 0.1) / 0.8)
        all_pts = diags + valid_card + pruned_bound
        ax1.scatter([p[0] for p in all_pts], [p[1] for p in all_pts], s=110, facecolors="#DDE6F0",
                    edgecolors=BLUE, linewidths=1.3, alpha=a_grid * 0.85, zorder=3)

        # Phase 2: Prune diagonals (1.4 -> 2.8s)
        a_diag = smooth((t - 1.4) / 0.9)
        if a_diag > 0.01:
            ax1.scatter([p[0] for p in diags], [p[1] for p in diags], s=180, marker="x",
                        color=CRIMSON, linewidths=2.6, alpha=a_diag, zorder=5,
                        label="Pruned by $L_1$ ($\\sum|\\Delta|>1$)")
            ax1.text(1.15, 1.32, "Diagonals\nPruned", fontsize=9.5, fontweight="bold",
                     color=CRIMSON, alpha=a_diag, ha="center")

        # Phase 3: Physically infeasible lower boundary (3.0 -> 4.5s)
        a_bound = smooth((t - 3.0) / 0.9)
        if a_bound > 0.01:
            rect = patches.Rectangle((-2.45, -2.45), 4.9, 1.75, facecolor=CRIMSON_SOFT,
                                     edgecolor=CRIMSON, hatch="///", alpha=0.55 * a_bound, linewidth=1.2, zorder=2)
            ax1.add_patch(rect)
            ax1.text(0.0, -1.92, "Physically Infeasible / ECM Bound\n(Strict Inequality: $|\\mathcal{N}(a_0)| < 2m+1$)",
                     fontsize=9.3, fontweight="bold", color=CRIMSON, ha="center", va="center", alpha=a_bound)
            ax1.scatter([0], [-1], s=180, marker="x", color=CRIMSON, linewidths=2.6, alpha=a_bound, zorder=5)

        # Phase 4: Surviving L1 Diamond (4.6 -> 6.0s)
        a_diam = smooth((t - 4.6) / 0.9)
        if a_diam > 0.01:
            diamond = patches.Polygon([(0, 1), (1, 0), (0, -1), (-1, 0)], closed=True,
                                      facecolor=SAGE, edgecolor=BLUE, linewidth=2.4, alpha=0.45 * a_diam, zorder=2)
            ax1.add_patch(diamond)
            diamond_edge = patches.Polygon([(0, 1), (1, 0), (0, -1), (-1, 0)], closed=True,
                                           facecolor="none", edgecolor=BLUE, linewidth=2.5, alpha=a_diam, zorder=4)
            ax1.add_patch(diamond_edge)
            ax1.scatter([p[0] for p in valid_card], [p[1] for p in valid_card], s=165,
                        color=EMERALD, edgecolors=WHITE, linewidths=1.8, alpha=a_diam, zorder=6,
                        label="Surviving ($\\leq 2m+1$)")

        # Live counter badge in Panel (a)
        if t < 1.8:
            cnt_txt = "Unconstrained $L_\\infty$ ($m=3$): $3^3 = 27$ candidates"
            cnt_col = BLUE
        elif t < 3.4:
            cnt_txt = "After $L_1$ Filter ($m=3$): $2m+1 = 7$ candidates"
            cnt_col = GOLD
        else:
            cnt_txt = "After Bounds ($m=3$): $\\leq 7$ (DARTSim mean: 4.6)"
            cnt_col = EMERALD
        ax1.text(0.0, 2.12, cnt_txt, fontsize=10.3, fontweight="bold", color=cnt_col,
                 ha="center", bbox=dict(boxstyle="round,pad=0.35", facecolor=WHITE, edgecolor=cnt_col, linewidth=1.4))
        ax1.legend(loc="lower center", bbox_to_anchor=(0.5, 1.00), ncol=3, fontsize=8.5,
                   frameon=False, handletextpad=0.35, columnspacing=0.9)

        # ---- PANEL (b): Log-Scale Candidate Growth vs d_A ----
        ax2.set_xlim(1, 38)
        ax2.set_ylim(1, 1e19)
        ax2.set_yscale("log")
        ax2.grid(True, which="major", linestyle=":", color=BORDER, linewidth=0.9)
        ax2.set_xlabel("Total Control Action Dimensions ($d_{\\mathcal{A}}$)", fontsize=11.5, color=INK)
        ax2.set_ylabel("Evaluated Candidates $|\\mathcal{N}|$ (Log Scale)", fontsize=11.5, color=INK)
        ax2.set_title("(b) Candidate Growth: Exponential vs. Proposition 1 Bound", fontsize=13.5, fontweight="bold", color=FOREST, pad=24)
        for sp in ax2.spines.values():
            sp.set_color(BORDER)

        # Real-time feasibility line
        ax2.axhline(15, color=EMERALD_MID, linestyle="--", linewidth=1.5, alpha=0.85)
        ax2.annotate("Real-Time Feasibility Limit ($\\leq 15$)",
                     xy=(16, 15), xytext=(2.2, 420),
                     arrowprops=dict(arrowstyle="->", color=EMERALD_MID, lw=1.3),
                     fontsize=8.8, color=EMERALD_MID, fontweight="bold",
                     bbox=dict(boxstyle="round,pad=0.22", facecolor=WHITE, edgecolor=EMERALD_MID, alpha=0.92))

        # Progressive x reveal from t=0.2 -> 6.0s
        prog = smooth((t - 0.2) / 5.7)
        k_end = max(2, int(round(prog * len(d_arr))))
        dx = d_arr[:k_end]

        ax2.plot(dx, y_linf[:k_end], color=CRIMSON, linewidth=2.8, label="Full $L_\\infty$ Grid: $3^{d_{\\mathcal{A}}}$")
        ax2.plot(dx, y_l1_full[:k_end], color=GOLD, linewidth=2.3, linestyle="-.", label="Unconstrained $L_1$: $2d_{\\mathcal{A}}+1$")
        ax2.plot(dx, y_prop1[:k_end], color=EMERALD, linewidth=3.4, label="Proposition 1 ($m=3$): $\\leq 7$")

        # Moving tip markers
        ax2.scatter([dx[-1]], [y_linf[k_end - 1]], color=CRIMSON, s=55, zorder=6)
        ax2.scatter([dx[-1]], [y_prop1[k_end - 1]], color=EMERALD, s=65, zorder=6)

        if k_end >= len(d_arr) - 2:
            ax2.annotate("DeltaIoTv2 ($d_{\\mathcal{A}}=37$)\n$4.5 \\times 10^{17}$ candidates!",
                         xy=(37, 3.0**37), xytext=(22.5, 5e14),
                         arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.8),
                         fontsize=9.6, fontweight="bold", color=CRIMSON,
                         bbox=dict(boxstyle="round,pad=0.3", facecolor=CRIMSON_SOFT, edgecolor=CRIMSON))
            ax2.annotate("Proposed Bound\nStrictly $\\leq 7$!",
                         xy=(37, 7), xytext=(24.0, 1.2e3),
                         arrowprops=dict(arrowstyle="->", color=EMERALD, lw=1.8),
                         fontsize=9.8, fontweight="bold", color=EMERALD,
                         bbox=dict(boxstyle="round,pad=0.3", facecolor=SAGE, edgecolor=EMERALD))

        ax2.legend(loc="upper left", fontsize=9.4, framealpha=0.95, edgecolor=BORDER)

        # Render canvas to PNG bytes in memory
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=dpi, facecolor=WHITE)
        png_bytes = buf.getvalue()
        proc.stdin.write(png_bytes)
        last_png = png_bytes

    plt.close(fig)
    proc.stdin.close()
    stderr = proc.stderr.read().decode("utf-8", "ignore") if proc.stderr else ""
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg failed for {name}: {stderr}")

    poster_path.write_bytes(last_png)
    if preview_gif:
        _export_gif_preview(mp4_path, OUT_DIR / f"{name}.gif")

    size_kb = mp4_path.stat().st_size / 1024
    print(f"[{name}] Done -> {mp4_path.name} ({size_kb:.0f} KB) + {poster_path.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate MP4 animations for the TMU defense deck.")
    parser.add_argument("--mode", choices=["hybrid", "extended"], default="hybrid")
    parser.add_argument("--only", default="", help="Comma-separated subset: s10,s17,s23,s24,s18")
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--preview-gif", action="store_true")
    args = parser.parse_args()

    targets = ["s10", "s17", "s23", "s24"]
    if args.mode == "extended":
        targets.append("s18")
    if args.only:
        targets = [x.strip().lower() for x in args.only.split(",") if x.strip()]

    jobs: dict[str, Callable[[], None]] = {
        "s10": lambda: _render_html_animation("anim_s10_dartsim_mission", HTML_S10, 1440, 790, 8.0, args.fps, args.preview_gif),
        "s17": lambda: _render_html_animation("anim_s17_lockfree_planner", HTML_S17, 1280, 832, 9.0, args.fps, args.preview_gif),
        "s23": lambda: _render_html_animation("anim_s23_pgalr_elastic", HTML_S23, 1280, 896, 9.0, args.fps, args.preview_gif),
        "s24": lambda: render_s24_prop1(fps=args.fps, duration_s=8.0, preview_gif=args.preview_gif),
        "s18": lambda: _render_html_animation("anim_s18_bernoulli_shaping", HTML_S18, 1440, 384, 7.5, args.fps, args.preview_gif),
    }

    for key in targets:
        if key not in jobs:
            print(f"Unknown animation key: {key}", file=sys.stderr)
            sys.exit(1)
        jobs[key]()


if __name__ == "__main__":
    main()
