#!/usr/bin/python3
"""Apply the local policy to both init and update without modifying /usr/bin."""
from pathlib import Path
import json
import os
import re
import subprocess
import sys
import tempfile


def filtered(source):
    source = re.sub(r"""["'](?:litemiyu-bin|rime-llm-translator-git|opencode)["']""", '', source)
    source = re.sub(r'(?ms)^setup_ai_assistant\(\) \{.*?^\}', '', source)
    source = re.sub(r'(?m)^[ \t]*setup_ai_assistant[ \t]*$', '', source)
    source = re.sub(r'(?ms)^    if command -v rime-llm-config [^\n]*; then\n.*?^    fi$', '', source)
    source = re.sub(r'(?im)^#.*(?:miyu|AI 助手).*$', '', source)
    if re.search(r'(?i)litemiyu|rime[-_]llm|llm_translator|setup_ai_assistant|opencode', source):
        raise SystemExit("上游助手配置已变更，请先检查安装脚本。")
    source = source.replace('"firefox"', '"chromium"').replace('"python-pywalfox"', '')
    source = re.sub(r'(?ms)^    local POL_DIR="/etc/firefox/policies"\n.*?^    sudo chmod [^\n]*"\$POL_DIR/policies\.json"\n', '', source)
    source = re.sub(r'(?ms)^    if \[\[ -f "/etc/firefox/policies/policies\.json" \]\]; then\n.*?^    fi\n', '', source)
    if '/etc/firefox/' in source:
        raise SystemExit("请检查上游浏览器策略变更")
    if Path("/usr/bin/fcitx5").exists():
        source = source.replace('"fcitx5-shorin-patched-git"', '')
    return source


def manual(text):
    text = re.sub(r'(?ms)^## AI 助手.*?(?=^## |\Z)', '', text)
    text = re.sub(r'(?ms)^### 输入法 AI .*?(?=^## |\Z)', '', text)
    return re.sub(r'(?m)^- \x60(pacr?)\x60 命令(安装|卸载)软件。.*$', r'- \1 命令\2软件。', text)


def disable_pac_ai():
    path = Path.home() / ".config/shorin-pac/config.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.loads(path.read_text()) if path.exists() else {
        "version": 1, "selected": {"provider": "", "model": ""}, "providers": []
    }
    data.update(ai_enabled=False, allow_tools=False, import_miyu=False)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(f.name, path)


def main():
    name = Path(sys.argv[0]).name
    if name == "shorin-profile.py" and sys.argv[1:] == ["--disable-pac-ai"]:
        disable_pac_ai()
        return
    if name not in ("shorindms", "shorinniri"):
        raise SystemExit("Install as shorindms or shorinniri")
    source = filtered((Path("/usr/bin") / name).read_text())
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / name
        doc = re.search(r'local doc_src="(/usr/share/doc/[^"]+\.md)"', source)
        if doc and Path(doc[1]).is_file():
            clean = Path(tmp) / "guide.md"
            clean.write_text(manual(Path(doc[1]).read_text()))
            source = source.replace(doc[0], 'local doc_src="$SHORIN_CLEAN_DOC"')
            os.environ["SHORIN_CLEAN_DOC"] = str(clean)
        script.write_text(source)
        subprocess.run(["/usr/bin/bash", "-n", script], check=True)
        result = subprocess.run(["/usr/bin/bash", script, *sys.argv[1:]])
        if result.returncode == 0 and sys.argv[1:2] in (["init"], ["update"]):
            root = Path.home() / ".config/niri"
            for path in (root / "dms/binds.kdl", root / "binds.kdl", root / "config.kdl"):
                if path.is_file() and not path.is_symlink():
                    text = path.read_text()
                    updated = re.sub(r'(?m)^( *Mod\+B\s+[^\n]*?spawn )"firefox";', r'\1"chromium";', text)
                    if updated != text:
                        path.write_text(updated)
        raise SystemExit(result.returncode)


if __name__ == "__main__":
    main()
