# 🦠 PARASITICA // BIOHAZARD CULTURE

**GLITCHBYTE PHANTOM LABS · Science Division**

> Every specimen tells a story.

![PARASITICA neon culture artwork](assets/culture.png)

PARASITICA is a Linux-based public science discovery and reading laboratory, combining a C terminal interface, a Python discovery engine and an illustrated browser cockpit. Explore natural science, compare public reading sources, collect selected discoveries and create offline HTML books.

The biohazard theme is decorative. This release is for educational reading, not reconnaissance, target profiling, security scanning, or biological laboratory protocols.

## 🧬 Specialist Study Deck

**20 modules · 49 topics · 78 beginner activities**

| 01–10 | 11–20 |
|---|---|
| 01 · BIOCULTURE — Deep sea and bioluminescence | 11 · INCUBATOR — Illustrated HTML cockpit |
| 02 · MYCELIUM — Fungi and taxonomy | 12 · LAB DOCTOR — Local files and version |
| 03 · GENOME — Ecology and evolution | 13 · BIOWORLD — Global biodiversity |
| 04 · BIOSPHERE — Geology and earthquakes | 14 · BIOHEALTH — Anatomy and health literacy |
| 05 · PULSE — NASA and planetary science | 15 · BIOCOMPUTE — Introductory computing concepts |
| 06 · ARCHIVE — Fossils and encyclopedia studies | 16 · BIOWAR HISTORY — Treaties and bioethics |
| 07 · MUTATION — Mathematical cellular art | 17 · RED OCTOBER — Public history and ethics |
| 08 · BIOPRESS — HTML catalogs and magazines | 18 · XENOCULTURE — Astrobiology and ocean worlds |
| 09 · TREASURE — Saved discoveries | 19 · NEUROCULTURE — Neurons and memory |
| 10 · RECIPE LAB — Beginner activities | 20 · CRYOCULTURE — Polar science |

The historic and computing study chambers are intended for general education, ethics and historical reading, not operational technical or laboratory instructions.

## 🐧 Linux · Install from GitHub without a ZIP

Copy the repository's HTTPS clone URL from its GitHub Code menu and substitute it for `REPO_URL` below.

```bash
git clone https://github.com/Hellfire13666/PARASITICA-BIOHAZARD-CULTURE.git parasitica
cd parasitica
cc -std=c11 -O2 terminal.c -o parasitica-bio
./parasitica-bio
```

Requires Git, Python 3, a C compiler and a browser.

### 📱 Termux (experimental)

```bash
pkg install git clang python
git clone https://github.com/Hellfire13666/PARASITICA-BIOHAZARD-CULTURE.git parasitica
cd parasitica
clang -std=c11 -O2 terminal.c -o parasitica-bio
./parasitica-bio
```

Android/Termux compatibility is not verified. If using the browser cockpit, open the local address displayed in the terminal manually in the Android browser and keep the terminal running.

## 📦 Alternative: install from the release ZIP

The public release contains `terminal.c`, `engine.py`, `cockpit.html`, `assets/culture.png`, and documentation. These steps use an independent source folder, not an upgrade of an installed edition.

### ⚡ Easy one-paste installation (new installations only)

Save `PARASITICA-PUBLIC-RELEASE.zip` to your Downloads folder. Copy this entire block into your Linux terminal. It checks dependencies, extracts the current source, compiles the C interface, checks the Python source, and creates the one-word local launcher. No sudo required. It refuses to overwrite an existing installation.

```bash
bash <<'INSTALL'
set -eu
zip="$HOME/Downloads/PARASITICA-PUBLIC-RELEASE.zip"
app="$HOME/.local/share/parasitica-biohazard-culture-app"
launcher="$HOME/.local/bin/parasitica-bio"

for cmd in unzip cc python3; do
    command -v "$cmd" >/dev/null || {
        echo "Missing required program: $cmd"; exit 1;
    }
done
[ -f "$zip" ] || { echo "Download the source ZIP into Downloads first."; exit 1; }
if [ -e "$app" ] || [ -L "$app" ] || [ -e "$launcher" ] || [ -L "$launcher" ]; then
    echo "Existing installation found. Nothing replaced."
    exit 1
fi

mkdir -p "$HOME/.local/share" "$HOME/.local/bin"
stage="$(mktemp -d "$HOME/.local/share/.parasitica-install.XXXXXX")"
trap 'rm -rf -- "$stage"' EXIT
unzip -q "$zip" -d "$stage"
for file in terminal.c engine.py cockpit.html assets/culture.png; do
    [ -f "$stage/$file" ] || { echo "Missing archive file: $file"; exit 1; }
done
cc -std=c11 -O2 "$stage/terminal.c" -o "$stage/parasitica-bio"
python3 -m py_compile "$stage/engine.py"
mv -T -- "$stage" "$app"

(
    set -C
    cat > "$launcher" <<'LAUNCHER'
#!/bin/sh
exec "$HOME/.local/share/parasitica-biohazard-culture-app/parasitica-bio" "$@"
LAUNCHER
)
chmod +x "$launcher"
echo "PARASITICA installed. Launch with:"
echo '"$HOME/.local/bin/parasitica-bio"'
INSTALL
```

Launch any time:

```bash
"$HOME/.local/bin/parasitica-bio"
```

This installs the C launcher, Python engine, browser cockpit and original artwork from the downloaded archive. The Field Guide is a separate companion file. If a dependency is missing, install it using your Linux distribution's normal package manager before retrying. Firefox is needed for the optional automatic browser opening.

### Manual source installation

1. Download the public release ZIP. Extract it into an empty folder.
2. Open a terminal in that folder. You'll need Linux, Python 3, a C compiler, and a web browser.
3. Compile the terminal interface:

   ```bash
   cc -std=c11 -O2 terminal.c -o parasitica-bio
   ```

4. Start the study deck:

   ```bash
   ./parasitica-bio
   ```

The source archive and one-paste instructions provide a clean user-local installation; they are not an upgrade of an existing build.

## 🔍 Your first discovery

1. Select **01 — BIOCULTURE**.
2. Type `jellyfish bioluminescence` or a plain sentence such as `Why do jellyfish glow`. Enter `?` to see suggested topics.
3. Request 50, 75 or 100 results per batch. Load more when the source offers continuation.
4. Read the returned articles and follow original source links. Save selected article numbers separated by commas. An empty selection skips saving.

The source determines the number and relevance of returned results. Search phrases are not AI-generated answers. Check the original source and skip irrelevant entries. Live searches require an internet connection.

## 📖 Browse, collect and publish

- **11 — INCUBATOR:** Open the illustrated local research cockpit in Firefox. Keep the terminal running while using it. Follow the on-screen instructions to return to the menu.
- **09 — TREASURE:** Browse saved articles, open the white HTML reading brief in Firefox, or explicitly choose items for removal.
- **08 — BIOPRESS:** Choose a catalog or magazine, select saved article numbers, and open the exported HTML.
- **10 — RECIPE LAB:** Work through all 78 learning activities.

Exports are stored locally. HTML books can be read offline; original article links require connectivity. Older fictional practice items, if present, are identified as DEMO.

## 🌱 Learning responsibly

Public science reading sources can contain irrelevant results or misleading summaries. Follow the original articles, compare sources and distinguish confirmed facts from interpretation. Health literacy is educational, not personal medical advice. The cellular art module is a mathematical simulation.

## 📦 Project files

| File | Purpose |
|---|---|
| `terminal.c` | C terminal interface |
| `engine.py` | Python science discovery and collection engine |
| `cockpit.html` | Illustrated browser interface |
| `assets/culture.png` | Original decorative spore artwork |
| `README.md` | Project documentation |

Open the [illustrated Field Guide](PARASITICA-FIELD-GUIDE.html) for module instructions and 78 recipes. It works offline.

**CULTIVATE • DISCOVER • COLLECT**
