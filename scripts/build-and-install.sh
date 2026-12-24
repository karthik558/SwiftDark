#!/usr/bin/env bash
set -euo pipefail

# Build SwiftDark .vsix and install it into your IDE.
# Usage:
#   ./scripts/build-and-install.sh                       # Prompt for version bump (Enter = patch), build & install
#   ./scripts/build-and-install.sh --bump [patch|minor|major] # Auto-bump version (default: patch)
#   ./scripts/build-and-install.sh --version 1.0.2       # Set explicit version
#   ./scripts/build-and-install.sh --no-bump             # Keep current version without prompting
#   ./scripts/build-and-install.sh --ide antigravity-ide # Install to a specific IDE CLI (name or path)
#   ./scripts/build-and-install.sh --no-install          # Only build the .vsix file
#   ./scripts/build-and-install.sh --dry-run             # Show what would run without modifying anything

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

TARGET_IDE=""
NO_INSTALL=false
DRY_RUN=false
BUMP_MODE=""
EXPLICIT_VERSION=""
NO_BUMP=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --ide)
      TARGET_IDE="${2:-}"
      shift 2
      ;;
    --bump)
      if [[ $# -ge 2 && "${2:-}" =~ ^(patch|minor|major)$ ]]; then
        BUMP_MODE="$2"
        shift 2
      else
        BUMP_MODE="patch"
        shift
      fi
      ;;
    --version)
      EXPLICIT_VERSION="${2:-}"
      shift 2
      ;;
    --no-bump)
      NO_BUMP=true
      shift
      ;;
    --no-install)
      NO_INSTALL=true
      shift
      ;;
    --dry-run)
      DRY_RUN=true
      shift
      ;;
    -h|--help)
      sed -n '3,11p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 1
      ;;
  esac
done

if [[ -n "$BUMP_MODE" && -n "$EXPLICIT_VERSION" ]]; then
  echo "Error: Use either --bump or --version, not both." >&2
  exit 1
fi

PKG_NAME="$(python3 -c "import json; print(json.load(open('package.json'))['name'])")"
CUR_VERSION="$(python3 -c "import json; print(json.load(open('package.json'))['version'])")"

compute_bump() {
  python3 - "$1" "$2" <<'PY'
import sys, re
ver, mode = sys.argv[1], sys.argv[2]
m = re.match(r'^(\d+)\.(\d+)\.(\d+)', ver)
if not m:
    print(f"Error: Current version '{ver}' is not valid semver.", file=sys.stderr)
    sys.exit(1)
maj, min_, pat = map(int, m.groups())
if mode == "major":
    print(f"{maj + 1}.0.0")
elif mode == "minor":
    print(f"{maj}.{min_ + 1}.0")
else:
    print(f"{maj}.{min_}.{pat + 1}")
PY
}

validate_version() {
  [[ "$1" =~ ^[0-9]+\.[0-9]+\.[0-9]+(-[0-9A-Za-z.-]+)?$ ]]
}

NEW_VERSION="$CUR_VERSION"

if [[ -n "$EXPLICIT_VERSION" ]]; then
  if ! validate_version "$EXPLICIT_VERSION"; then
    echo "Error: Invalid semver version '$EXPLICIT_VERSION' (expected e.g. 1.0.1)." >&2
    exit 1
  fi
  NEW_VERSION="$EXPLICIT_VERSION"
elif [[ -n "$BUMP_MODE" ]]; then
  NEW_VERSION="$(compute_bump "$CUR_VERSION" "$BUMP_MODE")"
elif [[ "$NO_BUMP" == false && -t 0 ]]; then
  DEFAULT_NEXT="$(compute_bump "$CUR_VERSION" "patch")"
  echo "Current version: ${CUR_VERSION}"
  read -r -p "New version [Enter for ${DEFAULT_NEXT}, type x.y.z, or 'keep']: " INPUT_VER
  INPUT_VER="${INPUT_VER#"${INPUT_VER%%[![:space:]]*}"}"
  INPUT_VER="${INPUT_VER%"${INPUT_VER##*[![:space:]]}"}"
  if [[ -z "$INPUT_VER" ]]; then
    NEW_VERSION="$DEFAULT_NEXT"
  elif [[ "$INPUT_VER" == "keep" || "$INPUT_VER" == "$CUR_VERSION" ]]; then
    NEW_VERSION="$CUR_VERSION"
  else
    if ! validate_version "$INPUT_VER"; then
      echo "Error: Invalid semver version '$INPUT_VER' (expected e.g. 1.0.1)." >&2
      exit 1
    fi
    NEW_VERSION="$INPUT_VER"
  fi
fi

# Update package.json if version changed
if [[ "$NEW_VERSION" != "$CUR_VERSION" ]]; then
  if [[ "$DRY_RUN" == true ]]; then
    echo "[dry-run] Would bump package.json version: ${CUR_VERSION} -> ${NEW_VERSION}"
  else
    python3 - "$NEW_VERSION" <<'PY'
import sys, re
new_ver = sys.argv[1]
with open("package.json", "r", encoding="utf-8") as f:
    content = f.read()
updated, count = re.subn(
    r'("version"\s*:\s*")[^"]+(")',
    rf'\g<1>{new_ver}\2',
    content,
    count=1,
)
if count != 1:
    print("Error: Could not update 'version' field in package.json", file=sys.stderr)
    sys.exit(1)
with open("package.json", "w", encoding="utf-8") as f:
    f.write(updated)
PY
    echo "Updated package.json version: ${CUR_VERSION} -> ${NEW_VERSION}"
  fi
fi

VSIX_FILE="$ROOT_DIR/${PKG_NAME}-${NEW_VERSION}.vsix"

# Fail early if a theme contribution or one of its assets is missing.
python3 - <<'PYTHON'
import json
from pathlib import Path

license_file = Path("PHOSPHOR-LICENSE.txt")
if not license_file.is_file() or "Copyright (c) 2023 Phosphor Icons" not in license_file.read_text():
    raise SystemExit("Missing Phosphor Icons license. Restore PHOSPHOR-LICENSE.txt before packaging.")

package = json.loads(Path("package.json").read_text())
mapping = json.loads(Path("scripts/product-icons.json").read_text())
expected = {alias: {"fontCharacter": f"\\{code:04X}"}
            for code, aliases in enumerate(mapping.values(), 0xE001) for alias in aliases}
for kind in ("themes", "iconThemes", "productIconThemes"):
    for entry in package["contributes"][kind]:
        path = Path(entry["path"])
        theme = json.loads(path.read_text())
        if kind == "productIconThemes" and theme["iconDefinitions"] != expected:
            raise SystemExit(f"{path}: product icon mappings changed. Rebuild both fonts and manifests.")
        assets = [icon["iconPath"] for icon in theme.get("iconDefinitions", {}).values() if "iconPath" in icon]
        assets.extend(src["path"] for font in theme.get("fonts", []) for src in font["src"])
        for asset in assets:
            if not (path.parent / asset).is_file():
                raise SystemExit(f"{path}: missing {asset}")
        print(f"Validated {entry['label']}.")
PYTHON

echo "Packaging ${PKG_NAME} v${NEW_VERSION} -> ${VSIX_FILE}"

build_vsix() {
  if command -v vsce >/dev/null 2>&1; then
    vsce package --no-dependencies -o "$VSIX_FILE"
  elif command -v npx >/dev/null 2>&1; then
    npx --yes @vscode/vsce@4.1.1 package --no-dependencies -o "$VSIX_FILE"
  else
    echo "Error: Neither 'vsce' nor 'npx' is available." >&2
    exit 1
  fi
}

if [[ "$DRY_RUN" == true ]]; then
  echo "[dry-run] Would package: $VSIX_FILE"
else
  build_vsix
fi

if [[ "$NO_INSTALL" == true ]]; then
  echo "Done (skipped install)."
  exit 0
fi

# Detect IDE CLIs (PATH first, then standard macOS app bundles)
IDES=()
if [[ -n "$TARGET_IDE" ]]; then
  if [[ -x "$TARGET_IDE" ]]; then
    IDES=("$TARGET_IDE")
  elif command -v "$TARGET_IDE" >/dev/null 2>&1; then
    IDES=("$(command -v "$TARGET_IDE")")
  else
    echo "Error: IDE CLI '$TARGET_IDE' not found." >&2
    exit 1
  fi
else
  for candidate in antigravity-ide code cursor codium; do
    if command -v "$candidate" >/dev/null 2>&1; then
      IDES+=("$(command -v "$candidate")")
    fi
  done
  if [[ ${#IDES[@]} -eq 0 ]]; then
    for bundle_bin in \
      "/Applications/Antigravity IDE.app/Contents/Resources/app/bin/antigravity-ide" \
      "/Applications/Antigravity.app/Contents/Resources/app/bin/antigravity" \
      "/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code" \
      "/Applications/Cursor.app/Contents/Resources/app/bin/cursor" \
      "/Applications/VSCodium.app/Contents/Resources/app/bin/codium"; do
      if [[ -x "$bundle_bin" ]]; then
        IDES+=("$bundle_bin")
      fi
    done
  fi
fi

if [[ ${#IDES[@]} -eq 0 ]]; then
  echo "No supported IDE CLI found (checked: antigravity-ide, code, cursor, codium, and /Applications/*.app)." >&2
  echo "Install manually via Extensions -> '...' -> Install from VSIX... -> $VSIX_FILE" >&2
  exit 1
fi

for ide in "${IDES[@]}"; do
  if [[ "$DRY_RUN" == true ]]; then
    echo "[dry-run] Would run: $ide --install-extension \"$VSIX_FILE\" --force"
  else
    echo "Installing into $ide..."
    "$ide" --install-extension "$VSIX_FILE" --force
  fi
done

echo ""
echo "Done! Reload your IDE window (Cmd+Shift+P -> Developer: Reload Window) to apply changes."
