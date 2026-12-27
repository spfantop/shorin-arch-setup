#!/usr/bin/env bash
set -eo pipefail
here=$(cd "$(dirname "$0")" && pwd)
source "$here/00-utils.sh"
check_root
detect_target_user
if [[ -z "$TARGET_USER" || $(id -u "$TARGET_USER") -lt 1000 || ! -d "$HOME_DIR/.config/niri" || ! -x /usr/bin/dms ]]; then
    error "Shorin DMS + Niri must be initialized for a regular user first."
    exit 1
fi
section "Shorin DMS" "Niri desktop tuning"
packages=(base-devel clang libdisplay-info libpipewire python python-pyasn python-qt-material)
if ! as_user cargo --version >/dev/null 2>&1 || ! as_user rustc --version >/dev/null 2>&1; then
    packages+=(rust)
fi
pacman -S --needed --noconfirm "${packages[@]}"
assets="$here/../resources/niri-tuning"
as_user env HOME="$HOME_DIR" bash "$assets/build.sh"
as_user env HOME="$HOME_DIR" python "$assets/configure.py"
systemctl enable --now opensnitchd.service
success "优化已安装。重新登录 Niri 后生效。"
