"""Generate dark 'card' SVGs for the waegns profile README.

Palette and card feel borrowed from the portfolio template:
navy background, blue + mint accents, rounded bordered panels, mono tag pills.
Usage: python3 gen.py OUTPUT_DIR
"""
import sys
import textwrap
from html import escape
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

BG = "#0b1220"
PANEL = "#101a30"
TEXT = "#e8eefc"
MUTED = "#a9b7d6"
ACCENT = "#7aa7ff"
ACCENT2 = "#7affc7"
BORDER = "rgba(255,255,255,0.12)"
SANS = "'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "Consolas, Menlo, 'DejaVu Sans Mono', monospace"
MONO_CHAR = 6.7  # approx width of one 11px mono character


def defs(uid):
    return f"""
  <defs>
    <radialGradient id="glowA{uid}" cx="15%" cy="0%" r="75%">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity="0.22"/>
      <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowB{uid}" cx="85%" cy="10%" r="60%">
      <stop offset="0" stop-color="{ACCENT2}" stop-opacity="0.12"/>
      <stop offset="1" stop-color="{ACCENT2}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="badge{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity="0.95"/>
      <stop offset="1" stop-color="{ACCENT2}" stop-opacity="0.75"/>
    </linearGradient>
    <linearGradient id="speed{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/>
      <stop offset="1" stop-color="{ACCENT2}" stop-opacity="0.55"/>
    </linearGradient>
  </defs>"""


def card(w, h, body, uid, speed_lines=False):
    lines = ""
    if speed_lines:
        # thin angled streaks on the right edge for the "high speed" feel
        for i, (y, length, op) in enumerate([(34, 260, .5), (58, 180, .35), (86, 320, .45),
                                             (118, 140, .3), (150, 240, .4), (182, 120, .25)]):
            x2 = w - 24
            lines += (f'<line x1="{x2 - length}" y1="{y + 18}" x2="{x2}" y2="{y}" '
                      f'stroke="url(#speed{uid})" stroke-width="{1.5 if i % 2 else 2}" '
                      f'stroke-linecap="round" opacity="{op}"/>\n')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{defs(uid)}
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{BG}"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{PANEL}" fill-opacity="0.75"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#glowA{uid})"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#glowB{uid})"/>
  {lines}
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="none" stroke="{BORDER}"/>
{body}
</svg>
"""


def text(x, y, s, size=14, color=TEXT, weight=400, family=SANS, anchor="start", spacing=0):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}" '
            f'letter-spacing="{spacing}">{escape(s)}</text>')


def pills(x, y, labels, color=MUTED, stroke=BORDER):
    out, cx = [], x
    for label in labels:
        pw = len(label) * MONO_CHAR + 18
        out.append(f'<rect x="{cx}" y="{y}" width="{pw:.0f}" height="24" rx="12" '
                   f'fill="{BG}" fill-opacity="0.45" stroke="{stroke}"/>')
        out.append(text(cx + 9, y + 16, label, 11, color, family=MONO))
        cx += pw + 6
    return "\n".join(out)


def wrapped(x, y, s, width_px, size=14, color=MUTED, line_h=20):
    chars = int(width_px / (size * 0.52))
    return "\n".join(text(x, y + i * line_h, ln, size, color)
                     for i, ln in enumerate(textwrap.wrap(s, chars)))


def save(name, svg):
    (OUT / name).write_text(svg, encoding="utf-8")


# ---------- header ----------
W = 1040
body = f"""
  <rect x="32" y="30" width="30" height="30" rx="9" fill="url(#badgeH)"/>
  {text(74, 51, "WAEGNS  //  IT · INFRASTRUCTURE · SECURITY", 12, MUTED, 600, MONO, spacing=1)}
  <text x="32" y="114" font-family="{SANS}" font-size="40" font-weight="700" fill="{TEXT}">Hi, I'm <tspan fill="{ACCENT}">Wayne Caudill</tspan>.</text>
  {text(32, 150, "IT Infrastructure · Data Center Operations · Network & Security Support", 18, MUTED)}
  {text(32, 178, "U.S. Army combat veteran · 10+ years state and federal procurement · Dallas–Fort Worth, TX", 15, MUTED)}
  {text(32, 224, "COMPTIA", 11, ACCENT2, 700, MONO, spacing=1.5)}
  {pills(96, 208, ["CySA+", "Security+", "Network+", "A+"], TEXT, "rgba(122,255,199,0.35)")}
"""
save("header.svg", card(W, 256, body, "H", speed_lines=True))


# ---------- buttons ----------
def button(label, primary):
    w = int(len(label) * 8.6 + 36)
    fill = (f'<rect x="1" y="1" width="{w-2}" height="38" rx="12" fill="url(#btnG)" '
            f'stroke="rgba(122,167,255,0.55)"/>' if primary else
            f'<rect x="1" y="1" width="{w-2}" height="38" rx="12" fill="{BG}" stroke="{BORDER}"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="40" viewBox="0 0 {w} 40">
  <defs><linearGradient id="btnG" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#1b2d55"/><stop offset="1" stop-color="#12303a"/>
  </linearGradient></defs>
  {fill}
  {text(w / 2, 25, label, 14, TEXT, 600, anchor="middle")}
</svg>
"""


save("btn-linkedin.svg", button("LinkedIn", True))
save("btn-email.svg", button("Email", False))
save("btn-labs.svg", button("All Labs", False))

# ---------- quick facts ----------
facts = [
    ("Target Roles", "Data center tech, NOC and SOC associate"),
    ("Certifications", "CompTIA CySA+, Security+, Network+, A+"),
    ("Core Stack", "Proxmox, OPNsense, RHEL, Windows 11, Python"),
    ("Focus", "Security-minded ops, documented end to end"),
]
mw = (W - 48 - 3 * 12) / 4
body = text(24, 40, "Quick Facts", 18, TEXT, 700)
for i, (k, v) in enumerate(facts):
    x = 24 + i * (mw + 12)
    body += f'\n<rect x="{x:.0f}" y="58" width="{mw:.0f}" height="82" rx="14" fill="{BG}" fill-opacity="0.45" stroke="{BORDER}"/>'
    body += "\n" + text(x + 14, 84, k, 14, TEXT, 700)
    body += "\n" + wrapped(x + 14, 106, v, mw - 40, 13, MUTED, 18)
save("quick-facts.svg", card(W, 160, body, "Q"))

# ---------- project cards ----------
projects = [
    ("ironforge", "01 · HOME LAB", "IRONFORGE Home Lab",
     "Lab architecture and build status: Proxmox hypervisor, OPNsense firewall with VLAN segmentation, "
     "Cisco switching, WireGuard VPN, and RHEL virtual machines.",
     ["Proxmox", "OPNsense", "VLANs", "WireGuard", "Cisco", "RHEL"], True),
    ("rhel", "02 · LINUX", "RHEL Ops Lab",
     "Three-node RHEL 10 lab: static networking, SSH, permissions, services, LVM storage, "
     "and blind break-and-recover drills.",
     ["RHEL 10", "SSH", "LVM", "systemd", "break/fix"], False),
    ("labs", "03 · DETECTION", "Waegns-labs",
     "Windows event log threat detection, security controls, and offensive security labs "
     "with commands and evidence.",
     ["Event IDs", "Detection", "Kali", "Metasploit"], False),
    ("scribe", "04 · AUTOMATION", "Scribe",
     "Python + local LLM tool that turns raw terminal output into sanitized lab notes.",
     ["Python", "Ollama", "Local LLM", "Sanitization"], False),
    ("partscout", "05 · AUTOMATION", "Part Scout",
     "Python deal tracker: local model flags real discounts against price history, "
     "sends email and text alerts.",
     ["Python", "SQLite", "Local LLM", "Alerts"], False),
    ("netgear", "06 · NETWORKING", "Netgear Switch Recovery",
     "Recovered a locked used switch over serial console, bootloader, and TFTP (guided).",
     ["Serial Console", "Bootloader", "TFTP"], False),
    ("winfreeze", "07 · TROUBLESHOOTING", "Windows UI Freeze",
     "Root-cause analysis of a Windows 11 Explorer freeze caused by an unstable SMB share.",
     ["Windows 11", "SMB", "Root Cause"], False),
]
for slug, label, title, desc, tags, wide in projects:
    w = W if wide else 512
    body = f"""
  <rect x="24" y="24" width="8" height="8" rx="2" fill="{ACCENT2}"/>
  {text(40, 33, label, 11, ACCENT2, 700, MONO, spacing=1.2)}
  {text(w - 24, 33, "VIEW →", 11, ACCENT, 700, MONO, anchor="end", spacing=1)}
  {text(24, 68, title, 21, TEXT, 700)}
  {wrapped(24, 96, desc, w - 48, 14, MUTED, 20)}
  {pills(24, 150, tags)}
"""
    save(f"card-{slug}.svg", card(w, 192, body, slug))

# ---------- toolbox ----------
body = f"""
  {text(24, 40, "Toolbox", 18, TEXT, 700)}
  {text(24, 74, "BUILT AND RUNNING", 11, ACCENT2, 700, MONO, spacing=1.5)}
  {pills(24, 84, ["Proxmox", "OPNsense", "WireGuard", "Kali Linux", "Windows 11", "Ollama", "Git"], TEXT, "rgba(122,255,199,0.30)")}
  {text(24, 136, "CURRENTLY LEARNING", 11, ACCENT, 700, MONO, spacing=1.5)}
  {pills(24, 146, ["Red Hat Enterprise Linux", "Ubuntu", "Cisco IOS", "Python", "PowerShell"], TEXT, "rgba(122,167,255,0.35)")}
"""
save("toolbox.svg", card(W, 184, body, "T"))
print("written:", sorted(p.name for p in OUT.iterdir()))

# ---------- about ----------
about = [
    "Combat veteran moving into IT infrastructure and cybersecurity after 10+ years of state and "
    "federal contracting. I build and break things in a home lab, then document what I learned.",
    "I'm early on the Linux and Python side. I learn fast from documentation, logs, people who've done "
    "it before, and AI tools I check against the docs, and I document as I go.",
    "Targeting data center, Network Operations Center (NOC), and Security Operations Center (SOC) "
    "associate roles.",
]
body = f"""
  <rect x="24" y="24" width="8" height="8" rx="2" fill="{ACCENT2}"/>
  {text(40, 33, "ABOUT ME", 11, ACCENT2, 700, MONO, spacing=1.5)}"""
y = 64
for para in about:
    lines = textwrap.wrap(para, 118)
    body += "\n" + wrapped(24, y, para, (W - 48) * 0.97, 15, TEXT if y == 64 else MUTED, 22)
    y += len(textwrap.wrap(para, int((W - 48) * 0.97 / (15 * 0.52))))*22 + 12
save("about.svg", card(W, y + 6, body, "A"))
