#!/usr/bin/env bash
# Run as the desktop user. No package files are replaced.
set -euo pipefail
(( EUID != 0 )) || exit 1
assets=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$HOME/.cache"
work=$(mktemp -d "$HOME/.cache/shorin-niri.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
cd "$work"
fetch() {
    local name=$1 url=$2 hash=$3
    curl --proto '=https' --proto-redir '=https' -fsSL --retry 3 "$url" -o "$name.tar.gz"
    echo "$hash  $name.tar.gz" | sha256sum -c -
    mkdir "$name"
    tar -xzf "$name.tar.gz" --strip-components=1 -C "$name"
    patch -p0 --batch --fuzz=0 < "$assets/$name.patch"
}
fetch smithay https://codeload.github.com/Smithay/smithay/tar.gz/ff5fa7df392cecfba049ffed55cdaa4e98a8e7ef \
    2df0f01fd83ee01dc2fcd5976ac0004334b03ef567f467b6c511f11fc1c8a7b9
fetch niri-26.04 https://codeload.github.com/YaLTeR/niri/tar.gz/refs/tags/v26.04 \
    134c602d8e0d53413a52d6cd58f9ce7e79a07d03288ee0a51ba1abd5db1b1ad9
cp "$assets/input-tests.rs" .
rustc --edition 2021 --test input-tests.rs -o input-tests
./input-tests
cd niri-26.04
export NIRI_BUILD_VERSION_STRING='26.04 (2151-wheel2-cache-a5920c9)'
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=32
export CARGO_PROFILE_RELEASE_OPT_LEVEL=2 CARGO_TARGET_DIR="$work/target"
cargo build --release --locked --bin niri -j "${CARGO_BUILD_JOBS:-4}"
bin="$CARGO_TARGET_DIR/release/niri"
"$bin" validate
dest="$HOME/.local/lib/shorin-niri"
mkdir -p "$dest"
install -m755 "$bin" "$dest/niri.new"
mv -fT "$dest/niri.new" "$dest/niri"
