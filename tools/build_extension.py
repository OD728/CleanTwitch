#!/usr/bin/env python3
"""Rebuild the browser extension from twitch_clutter_removal.css.

Run after every CSS change:  python3 tools/build_extension.py
Writes the CSS, toggle list and version into extension/ and a zip into dist/.
"""
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXT = ROOT / "extension"
src = (ROOT / "twitch_clutter_removal.css").read_text(encoding="utf-8")

header, body = src.split("==/UserStyle== */", 1)
# Raise BUILD for extension-only fixes; set it back to 0 when the CSS version goes up.
BUILD = 1
version = re.search(r"@version\s+([\d.]+)", header)[1] + (f".{BUILD}" if BUILD else "")

# The browser limits the CSS to twitch.tv through the manifest, so drop the wrapper.
wrapped = re.fullmatch(r'\s*@-moz-document domain\("twitch\.tv"\) \{\n(.*)\}\s*', body, re.S)
if not wrapped:
    raise SystemExit("The @-moz-document wrapper changed; update this script.")
css = re.sub(r"^ {4}", "", wrapped[1], flags=re.M)

options = []
for name, label, block in re.findall(
    r'@advanced dropdown (\S+) "([^"]+)" \{\n(.*?)\n\}(?=\s*(?:@advanced|$))', header, re.S
):
    rules = re.search(rf'^{name}-on\s+"[^"]*"\s*<<<EOT\n(.*?)\s*EOT;', block, re.S | re.M)
    marker = f"/*[[{name}]]*/"
    if not rules or marker not in css:
        raise SystemExit(f"Could not read the option {name}.")
    css = css.replace(
        marker, f'&[data-cleantwitch~="{name}"] {{\n{rules[1]}\n}}\n'
    )
    options.append({"name": name, "label": label})

if len(options) != header.count("@advanced dropdown") or "[[" in css:
    raise SystemExit("Some options were not converted.")

# In Chrome, extension CSS loads before the page's own and Stylus styles, so on a tie it loses
# where a Stylus style wins. The unused id makes every rule stronger to prevent that.
css = f"html:not(#cleantwitch) {{\n{css.strip()}\n}}\n"

note = "/* Generated from twitch_clutter_removal.css by tools/build_extension.py. Do not edit. */\n"
(EXT / "clean.css").write_text(note + css, encoding="utf-8", newline="\n")
(EXT / "options.json").write_text(
    json.dumps(options, indent=2) + "\n", encoding="utf-8", newline="\n"
)

manifest_path = EXT / "manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
manifest["version"] = version
manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")

out = ROOT / "dist" / f"cleantwitch-{version}.zip"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(EXT.rglob("*")):
        if f.is_file():
            z.write(f, f.relative_to(EXT).as_posix())
print(f"{out.relative_to(ROOT)}: version {version}, {len(options)} toggles")
