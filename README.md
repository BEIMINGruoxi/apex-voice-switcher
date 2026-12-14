# Apex 语音切换器

保留中文界面，单独切换《Apex Legends》的日语、英语或普通话配音。适用于 **Windows 10 / 11（64 位）上的 Steam 版**。EA App 版未经验证。

**[下载 v1.14.0 单文件 EXE](https://github.com/BEIMINGruoxi/apex-voice-switcher/releases/download/v1.14.0/ApexVoiceSwitcher-v1.14.0.exe)**　·　[全部版本](https://github.com/BEIMINGruoxi/apex-voice-switcher/releases)　·　[下载 Word 图文教程](https://github.com/BEIMINGruoxi/apex-voice-switcher/raw/refs/heads/main/docs/Apex语音切换器_上手教程.docx)　·　[反馈问题](https://github.com/BEIMINGruoxi/apex-voice-switcher/issues)

下载后直接运行，无需安装 Python。工具不附带游戏语音包，首次使用一种语言时需先通过 Steam 下载。v1.14.0 已移除语音试听，主界面右上角的「使用指南」可用 **F1** 打开，按 **Esc** 关闭。

## 先看你想怎么用

请先完全退出 Apex。游戏在启动时读取配音设置，已在运行的游戏不会立即换声。

| 你的目标 | 操作 | 如何确认 |
| --- | --- | --- |
| 只在这次启动时换配音 | 选中标为「已安装」的语言，点**「启动游戏」** | 日志显示已附带配音参数。不会改写固定启动项 |
| 以后从 Steam 库启动也用这个配音 | 选中语言，点**「切换配音」**，按提示完成写入 | 右侧 Steam 启动项显示绿色「与当前一致」 |
| 让配音重新跟随界面语言 | 完全退出 Apex 和 Steam，点**「恢复默认」** | 当前配音跟随界面语言，Steam 启动项显示「未固定」 |

![主界面示例。目录设置在上方，游戏配音和操作按钮在中间，操作日志在下方。](docs/main-window.png)

**选中一行只是选定目标语言。** 上图中，日语已安装，选中后可以直接启动。韩语显示「仅有备份」，要先点「切换配音」并确认恢复。列表里没有目标语言时，请按下面的步骤下载。

## 第一次用中文界面听日语配音

如果日语已经显示「已安装」，可以跳过本节。其他语言的准备方法相同。

1. **确认目录。** 点「自动检测 / 刷新」。游戏目录应包含 `audio\ship`，配置文件应指向 `profile.cfg`。把备份目录放在游戏安装目录之外，并预留足够空间。
2. **下载日语。** 在 Steam 库右键 Apex Legends，打开「属性」，在语言设置中选择日语。等待下载完成，回到工具点「自动检测 / 刷新」。
3. **先备份，再改回中文。** 点「备份语音包」。默认会勾选所有已检测到的语言。只想备份日语时，点「全不选」，再勾选「日语」。确认「备份到」的路径，点「开始备份」。等日志显示完成，检查失败数和备份目录中的文件。
4. **恢复中文界面。** 在 Steam 把游戏语言改回简体中文，等下载或更新结束，再刷新工具。若日语显示「仅有备份」，选中它，点「切换配音」并确认恢复。工具会把文件复制回游戏目录，再继续切换。

<details>
<summary>查看备份窗口示例</summary>

![只勾选日语，确认备份位置后点击开始备份。](docs/backup.png)

</details>

## 固定配音时如何完成第二步

「切换配音」先保存游戏配置，再更新 Steam 中 Apex 的启动项。**日志里的「第一步完成」只表示游戏配置已保存。**

- **Steam 已完全退出**时，工具会自动尝试写入。看到绿色「与当前一致」后，再从 Steam 库启动游戏。
- **Steam 仍在运行**时，右键 Windows 系统托盘中的 Steam 图标，选择退出。仅关闭 Steam 主窗口可能仍会留在后台。等弹窗显示「Steam 已退出」，检查预览并点「立即写入」。
- **点了「稍后再说」**时，第一步保留，原来的 Steam 启动项可能仍然生效。稍后完全退出 Steam，重新选中语言，再点「切换配音」。

![第二步弹窗。确认 Steam 已退出，核对启动项预览，点击立即写入。](docs/steam.png)

图中的 `-novid +fps_max 159` 是示例里已有的参数，不需要照抄。日语对应的配音参数是 `+miles_language japanese`。

## 遇到问题先看操作日志

| 看到的现象 | 下一步 |
| --- | --- |
| 列表为空或找不到语言 | 检查游戏目录。可选择 Apex 根目录、`audio` 或 `audio\ship`。若只有某个语言缺失，检查备份目录或通过 Steam 下载 |
| 找不到 `profile.cfg` | 先运行一次 Apex 并正常退出，再刷新。仍未找到时，在「配置文件」一行点「浏览」，手动选择下文列出的文件 |
| 启动项显示红色「≠」 | Steam 固定的语言与本地配置不同。完全退出 Apex 和 Steam，重新选择目标语言并点「切换配音」 |
| 日志显示「未附带配音参数」 | 确认已选中已安装的语言。若日志显示通过 `steam://` 启动，工具未找到 Steam 可执行文件，可改用「切换配音」完成固定设置 |
| 「新备份 0 个」 | 先看「跳过」和「失败」。备份目录已有同名、同大小的文件时会跳过。若有失败，按日志检查空间、目录和写入权限 |
| 无法确定 Steam 账号或读取启动项 | 用目标账号登录 Steam，启动一次 Apex，再依次正常退出游戏和 Steam。重试前确认日志中的提示已解决 |
| 更新后缺少声音或提示 `CSOM_MilesAsync_openOrFindFile` | 先恢复默认，在 Steam 验证游戏文件完整性。若仅旧备份出错，重新下载对应语言，选一个空的备份目录重新备份 |
| 配音为空或想撤销切换 | 完全退出游戏和 Steam，再点「恢复默认」。已有语音包和备份会保留 |

<details>
<summary>配置文件、备份和手动还原</summary>

| 文件 | 作用 |
| --- | --- |
| `%APPDATA%\ApexVoiceSwitcher\config.json` | 保存工具的目录设置 |
| `%USERPROFILE%\Saved Games\Respawn\Apex\profile\profile.cfg` | 游戏配音设置。若移动过“保存的游戏”文件夹，以实际路径为准 |
| `%USERPROFILE%\Saved Games\Respawn\Apex\local\settings.cfg` | 文件存在时同步写入配音设置 |
| `Steam\userdata\<账号目录>\config\localconfig.vdf` | 只更新 Apex（应用 ID 1172470）的配音启动参数，保留其他参数 |

语音包备份是手动保存的 `.mstr` 文件。配置备份由工具在内容发生变化时自动创建，位于相应配置文件旁边。

- `.bak.apexvoice` 保留最初的备份。若已有同名备份，新版会保留它。
- `.bak.apexvoice.prev` 在已经有原始备份时，保存本次修改前的版本。

日常撤销优先使用「恢复默认」。需要手动还原时，先完全退出 Apex 和 Steam，另存当前文件，再从对应备份中恢复所需设置。Steam 的 `localconfig.vdf` 还存有其他游戏的设置，整份覆盖可能丢失后续修改。

</details>

<details>
<summary>开发者使用的构建、自检与发布命令</summary>

在 Windows 上使用 Python 3.12，在仓库根目录运行以下命令。

```powershell
python -m pip install pyinstaller
python -X utf8 apex_voice_switcher.py --selftest
python -m PyInstaller "Apex语音切换器.spec" --noconfirm
```

生成文件位于 `dist\Apex语音切换器.exe`。窗口图标和版本信息分别来自 `app_icon.ico` 与 `version_info.txt`。作者标记可用 `_verify_mark.py` 检查。

维护者可使用 `python scripts/release.py patch -m "本次改动说明"` 更新版本、提交并推送标签。新增功能用 `minor`，不兼容变更用 `major`。该脚本会向远端推送，请在运行前核对改动和目标分支。

推送版本标签后，GitHub Actions 会校验版本、运行自检、构建 EXE 并创建 Release。也可在「Build & Release」工作流中手动运行，版本号取自所选提交的源码。发布前请同步核对截图和教程。

</details>

## 作者与使用范围

北冥若曦（蝶梦影） · [反馈邮箱](mailto:beimingruoxi@foxmail.com) · [小黑盒上手文稿](docs/小黑盒发布_上手文档.md) · [程序内使用指南截图](docs/quick-guide.png)

本项目为非官方社区工具，与 Electronic Arts、Respawn Entertainment 无隶属或合作关系。工具会修改本地配置和 Steam 启动项，恢复语音包时会复制文件到游戏目录。游戏更新可能影响兼容性，使用前请保留备份。作者不提供适用性或账号安全保证。

代码采用 [PolyForm Noncommercial License 1.0.0](LICENSE)。仅限非商业用途，转载和分发请保留作者署名与许可证。反馈时请附版本号、操作步骤和相关日志，注意遮盖账号及个人路径。
