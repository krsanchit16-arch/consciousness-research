#!/usr/bin/env bash
# Set up Lean + the slice of Mathlib this directory needs, then check the proofs.
# Safe to re-run. See the "Disk" section of README.md for why it is written this way.
set -euo pipefail
cd "$(dirname "$0")"

TC=$(cat .lake/packages/mathlib/lean-toolchain 2>/dev/null || cat lean-toolchain)
VER=${TC#leanprover/lean4:}
export PATH="$HOME/.elan/bin:$PATH"

# 1. elan
if ! command -v elan >/dev/null; then
  curl -fsSL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o /tmp/elan-init.sh
  sh /tmp/elan-init.sh -y --default-toolchain none
fi

# 2. Toolchain. elan's own host (release.lean-lang.org) is often not reachable
#    from a sandbox; the same tarball is on GitHub releases, which usually is.
if [ ! -e "$HOME/.elan/toolchains/leanprover--lean4---$VER" ]; then
  if ! elan toolchain install "$TC" 2>/dev/null; then
    d=$(mktemp -d)
    curl -fL -o "$d/lean.tar.zst" \
      "https://github.com/leanprover/lean4/releases/download/$VER/lean-${VER#v}-linux.tar.zst"
    command -v zstd >/dev/null || (apt-get update -qq && apt-get install -y -qq zstd)
    tar --use-compress-program=unzstd -xf "$d/lean.tar.zst" -C "$d"
    ln -sfn "$d/lean-${VER#v}-linux" "$HOME/.elan/toolchains/leanprover--lean4---$VER"
  fi
fi

# 3. Dependencies. lakefile.toml requires Mathlib by git url, not by Reservoir
#    scope, so reservoir.lean-lang.org is not needed either.
[ -f lake-manifest.json ] || lake update

# 4. Mathlib's prebuilt oleans -- only the import closure of Derrick.lean.
#    Fetching all of Mathlib costs 7.8 GB; these five roots cost 2.9 GB.
lake exe cache get $(grep -oP '(?<=^import )Mathlib[A-Za-z0-9_.]*' Derrick.lean \
  | sed 's|\.|/|g; s|^|.lake/packages/mathlib/|; s|$|.lean|')

# 5. Check.
lake build
lake env lean Check.lean
