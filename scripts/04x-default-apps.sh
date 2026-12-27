#!/usr/bin/env bash
set -eo pipefail
here=$(cd "$(dirname "$0")" && pwd)
source "$here/00-utils.sh"
detect_target_user
section "Desktop" "Chromium / ChatGPT / OpenSnitch / Remmina"
pacman -S --needed --noconfirm chromium python qt5-svg qt6-svg librsvg hicolor-icon-theme gtk-update-icon-cache opensnitch remmina freerdp
# Menu and StatusNotifier clients request different aliases for the same SVG.
# Work as the selected user and leave existing icon overrides intact.
as_user env HOME="$HOME_DIR" python - <<'PY'
from pathlib import Path
import subprocess

system = Path("/usr/share/icons/hicolor")
theme = Path.home() / ".local/share/icons/hicolor"
for folder, source, names in [
    ("apps", "scalable/apps/opensnitch-ui.svg",
     ("opensnitch", "opensnitch_ui", "OpenSnitch")),
    ("apps", "scalable/apps/org.remmina.Remmina.svg",
     ("remmina", "Remmina", "org.remmina.remmina")),
    ("status", "64x64/status/org.remmina.Remmina-status.svg",
     ("org.remmina.Remmina-status", "remmina-icon", "remmina-status")),
]:
    directory = theme / "scalable" / folder
    target = system / source
    if not target.is_file():
        target = system / "scalable" / folder / target.name
    if not target.is_file():
        print(f"图标源不存在，跳过 {source}")
        continue
    directory.mkdir(parents=True, exist_ok=True)
    for name in names:
        link = directory / (name + ".svg")
        if not link.exists() and not link.is_symlink():
            link.symlink_to(target)

if theme.is_dir():
    subprocess.run(["gtk-update-icon-cache", "-f", "-t", theme], check=True)
PY

as_user env HOME="$HOME_DIR" python "$here/../resources/shorin-profile.py" --disable-pac-ai
as_user mkdir -p "$HOME_DIR/Pictures/Wallpapers"
for img in 星系壁纸.png wall_1798268507.png; do
    as_user cp --update=none "$here/../resources/Wallpapers/$img" "$HOME_DIR/Pictures/Wallpapers/"
done
if pacman -Q chatgpt-desktop >/dev/null 2>&1 || pacman -Q chatgpt-desktop-bin >/dev/null 2>&1; then
    log "ChatGPT is already installed."
elif pacman -Si chatgpt-desktop >/dev/null 2>&1; then
    pacman -S --needed --noconfirm chatgpt-desktop
else
    if as_user yay -Si chatgpt-desktop-bin >/dev/null 2>&1; then
        as_user yay -S --needed chatgpt-desktop-bin
    else
        warn "没有找到 ChatGPT 桌面包，已添加 ChatGPT 官网快捷方式。"
        as_user mkdir -p "$HOME_DIR/.local/share/applications"
        as_user tee "$HOME_DIR/.local/share/applications/chatgpt-web.desktop" >/dev/null <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=ChatGPT (Web)
Exec=xdg-open https://chatgpt.com/
Icon=web-browser
Categories=Network;
DESKTOP
    fi
fi
pacman -Q chromium opensnitch remmina freerdp >/dev/null || exit 1
