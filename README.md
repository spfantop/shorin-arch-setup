## Shorin Arch Setup

## 使用方法

```
curl -fsSL https://raw.githubusercontent.com/spfantop/shorin-arch-setup/main/strap.sh | bash
```

以上入口从 spfantop 的 GitHub 仓库下载 main 分支。也可以先检查本地源码，再在仓库根目录执行 `sudo bash install.sh`。

## 默认桌面应用和壁纸

选择任意桌面后，默认安装 Chromium、ChatGPT、OpenSnitch、Remmina 和 FreeRDP，无需选择 Common Apps。优先使用系统仓库的 chatgpt-desktop，其次尝试 AUR 的 chatgpt-desktop-bin。两者均不可用时会明确提示并添加网页入口。新增星系壁纸和 wall_1798268507.png，保留已有壁纸。

所有桌面默认安装 Qt 5/6 SVG 支持、librsvg 和图标缓存工具，补齐 OpenSnitch 和 Remmina 的应用菜单与托盘图标别名，保留用户已有图标。无需启用 Niri 优化。

保留本地 Rime 输入和普通终端，不自动安装输入法大模型、终端智能体和 OpenCode。关闭 pac 的 AI 审核、工具调用和供应商导入，安装 AUR 软件时请自行检查构建文件。Shorin DMS 和 Shorin Niri 使用 ~/.local/bin 下的同名更新入口，直接运行 /usr/bin 下的上游命令会绕过过滤。

## 可选的 Shorin DMS + Niri 优化

选择 **Shorin_DMS_Niri** 后，在可选模块菜单结束时会单独询问。输入 `y` 启用整套优化，直接回车跳过。其他桌面不加载此模块。安装期间需能访问 GitHub 和 crates.io，并预留数 GB 编译空间。

- 从固定版本源码构建 Niri 26.04。Smithay 多保留一帧以缓解 4K 高刷闪烁，代价是多用一帧缓冲。合入定期清理渲染缓存的补丁，缓解锁屏期间的缓存增长。
- 安装时如检测到 DP 连接的 XMI27B3，且 DMS 输出配置为空，写入 3840×2160 @ 159.975 Hz、1.7 倍缩放。保留内屏和已有布局。首次登录后可用 `niri msg outputs` 核实实际模式。
- 按住前进侧键，滚轮上、下分别聚焦左、右列。按住后退侧键则切换上、下工作区。单击仍可前进、后退。横移动画为 110 ms。
- 按住 Super（Win）移入左下角锁屏。插电空闲 10 分钟、电池空闲 5 分钟熄屏，不改变锁屏和挂起计时。
- Remmina 小程序和 OpenSnitch 界面随登录启动。
- 启用 OpenSnitch 系统服务。按进程询问联网，30 秒未响应时仅允许本次连接。沿用已有规则，不复制个人规则或连接记录。

此选项不包含临时诊断、色彩配置或 DP 唤醒修复。配置文件首次被修改时会在同目录保留 `.before-shorin-tuning` 副本。更新 Shorin 主题后，如动画被重置，可在退出桌面后从 TTY 运行 `sudo bash scripts/04z-niri-tuning.sh` 重建。

### 切回系统 Niri

补丁版独立安装在 `~/.local/lib/shorin-niri/niri`，不会覆盖系统包。它不随系统 Niri 自动更新。若启动前校验失败，会尝试原版。若需手动切回，在目标用户的终端执行以下命令并重新登录。此操作仅切换 Niri，保留应用、熄屏和显示配置。

```bash
mv ~/.config/systemd/user/niri.service.d/90-smithay-2151.conf{,.disabled}
systemctl --user daemon-reload
```

上游安装说明见[ShorinWiki_一键安装桌面环境](https://github.com/SHORiN-KiWATA/Shorin-ArchLinux-Guide/blob/main/wiki/archlinux/%E4%B8%80%E9%94%AE%E9%85%8D%E7%BD%AE%E6%A1%8C%E9%9D%A2%E7%8E%AF%E5%A2%83.md)

## QQ

一键配置的桌面环境都预装了 [linuxqq-wayland-fix](https://github.com/SHORiN-KiWATA/linuxqq-wayland-fix)，修复 QQ 以 Wayland 运行时屏幕共享、共享电脑声音和剪贴板的问题。请从应用菜单的「QQ（Wayland修复版）」打开 QQ。

## 赞助

如果这个项目帮到了你，欢迎请我喝杯咖啡 ☕ 你的支持会让它持续更新下去。

<img src="https://raw.githubusercontent.com/SHORiN-KiWATA/.github/main/images/wechat.jpg" width="200" alt="微信赞赏码"> <img src="https://raw.githubusercontent.com/SHORiN-KiWATA/.github/main/images/alipay.png" width="134" alt="支付宝收款码">

手机上看可以打开 [赞助页](https://github.com/SHORiN-KiWATA/.github/blob/main/SPONSOR.md)，支付宝能直接点链接付款。

## License

Unless otherwise noted, original scripts, configuration files, and dotfiles in this repository are licensed under the GNU Affero General Public License v3.0 or later. See [LICENSE](LICENSE).

Third-party resources keep their original licenses and copyright notices. See [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
