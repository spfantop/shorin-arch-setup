"""Apply the desktop profile as the target user, after a successful build."""
import configparser
from io import StringIO
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

home = Path.home()
config = home / ".config"
niri = config / "niri"
binary = home / ".local/lib/shorin-niri/niri"


def write(path, text):
    if path.is_symlink():
        raise ValueError(f"Refusing to replace symlink: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_text() == text:
            return
        backup = path.with_name(path.name + ".before-shorin-tuning")
        if not backup.exists():
            shutil.copy2(path, backup)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as f:
        f.write(text)
    os.replace(f.name, path)


def configure_niri():
    animations = niri / "animations.kdl"
    outputs = niri / "dms/outputs.kdl"
    old = animations.read_text()
    updated, count = re.subn(
        r'(?m)^([ \t]*)horizontal-view-movement\s*\{[^{}]*\}',
        r'\1horizontal-view-movement {\n\1    duration-ms 110\n\1    curve "ease-out-cubic"\n\1}',
        old,
    )
    if count != 1:
        raise ValueError("Expected one horizontal-view-movement block")
    original = outputs.read_text() if outputs.exists() else ""
    try:
        write(animations, updated)
        # Only seed an empty DMS layout. Never disable another output.
        if not original.strip():
            for connector in Path("/sys/class/drm").glob("card*-DP-*"):
                try:
                    data = (connector / "edid").read_bytes()
                except OSError:
                    continue
                if data[8:12] == bytes.fromhex("61 a9 b3 27"):  # XMI27B3
                    name = connector.name.split("-", 1)[1]
                    write(outputs, f'output "{name}" {{\n    mode "3840x2160@159.975"\n    scale 1.7\n}}\n')
                    break
        subprocess.run([binary, "validate"], check=True)
    except Exception:
        write(animations, old)
        write(outputs, original)
        raise


def configure_apps():
    settings = config / "dms/settings.json"
    data = json.loads(settings.read_text()) if settings.exists() else {}
    data.update(acMonitorTimeout=600, batteryMonitorTimeout=300)
    write(settings, json.dumps(data, ensure_ascii=False, indent=2) + "\n")

    path = config / "opensnitch/settings.conf"
    prefs = configparser.RawConfigParser(strict=False)
    prefs.optionxform = str
    prefs.read(path)
    # OpenSnitch 1.7: allow, once, process, 30s.
    if not prefs.has_section("global"):
        prefs.add_section("global")
    prefs["global"].update(dict(default_action="1", default_duration="0",
                           default_target="0", default_timeout="30"))
    buf = StringIO()
    prefs.write(buf, space_around_delimiters=False)
    write(path, buf.getvalue())

    for name, icon, command in [
        ("opensnitch_ui", "opensnitch-ui", "/usr/bin/opensnitch-ui --background"),
        ("remmina-applet", "org.remmina.Remmina", "remmina -i"),
    ]:
        path = config / f"autostart/{name}.desktop"
        if not path.exists():
            write(path, f"[Desktop Entry]\nType=Application\nName={name}\nIcon={icon}\nExec={command}\n")


if __name__ == "__main__":
    if not os.getuid():
        raise SystemExit("Run as the desktop user")
    configure_niri()
    configure_apps()
    write(config / "systemd/user/niri.service.d/90-smithay-2151.conf", """[Service]
ExecStart=
ExecStart=/usr/bin/bash -c 'if "%h/.local/lib/shorin-niri/niri" validate; then exec "%h/.local/lib/shorin-niri/niri" --session; fi; exec /usr/bin/niri --session'
""")
