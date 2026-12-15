<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/cover-dark.png">
  <img src="docs/cover.png" width="100%" alt="Apex 语音切换器 · 保留中文界面，自由切换游戏配音">
</picture>

<p align="center">
  <a href="https://github.com/BEIMINGruoxi/apex-voice-switcher/releases/download/v1.15.0/ApexVoiceSwitcher-v1.15.0.exe"><img src="docs/download.png" width="152" alt="下载 Windows 版 EXE"></a>
  &nbsp;
  <a href="https://github.com/BEIMINGruoxi/apex-voice-switcher/raw/refs/heads/main/docs/Apex语音切换器_上手教程.docx"><img src="docs/manual.png" width="152" alt="下载 Word 图文教程"></a>
</p>

<p align="center">
  <a href="https://github.com/BEIMINGruoxi/apex-voice-switcher/releases/tag/v1.15.0"><strong>v1.15.0</strong></a>　·　Windows 10 / 11 x64　·　Steam 版　·　单文件免安装
</p>

<p align="center">
  <a href="#快速上手">快速上手</a> &nbsp;·&nbsp; <a href="#语音包管理">语音包管理</a> &nbsp;·&nbsp; <a href="#固定配音">固定配音</a> &nbsp;·&nbsp; <a href="#常见问题">常见问题</a>
</p>

## 快速上手

**新版启动动画**　蓝白声波散开后，碎片会在约 1 秒内拼成主界面。单击窗口或按 <kbd>Esc</kbd> 可跳过，按 <kbd>F1</kbd> 可直接打开使用指南。关闭 Windows 动画效果或使用 <code>--no-animation</code> 启动即可免动画打开。

<sub>下方截图和 Word 教程沿用 1.14 版，配音操作步骤不变。</sub>

**想保留中文菜单，听日语配音？** 先完全退出 Apex，打开切换器，在「游戏配音」里选中日语。换成英语或普通话时，步骤相同。

| 使用场景 | 点击按钮 | 结果 |
| :--- | :--- | :--- |
| 只换这一次 | **启动游戏** | 本次启动带上所选配音，保留原来的 Steam 启动项 |
| 以后从 Steam 库启动也生效 | **切换配音** | 按提示保存设置，确认右侧显示绿色「与当前一致」 |
| 配音跟随界面语言 | **恢复默认** | 先退出 Steam 再操作。清除固定配音，保留语音包和备份 |

<p align="center">
  <img src="docs/main-window.png" width="760" alt="主界面示例。上方检查目录，中间选择配音，下方查看操作日志。日语已安装，韩语仅有备份。">
</p>

> [!TIP]
> **已安装**的语言可以直接启动。**仅有备份**的语言需先点「切换配音」并确认恢复。只选中一行不会更改设置。

在切换器中按 <kbd>F1</kbd> 打开[使用指南](docs/quick-guide.png)，按 <kbd>Esc</kbd> 关闭。

<sub>下载 EXE 即可运行，无需安装 Python。适用于 Steam 版，EA App 版未经验证。</sub>

## 语音包管理

工具不附带游戏语音包。**如果日语已经安装，可以跳过本节。** 第一次下载时，记得先备份日语包，再把界面切回中文。

1. **确认目录。** 点「自动检测 / 刷新」。游戏目录应包含 `audio\ship`，配置文件应指向 `profile.cfg`。把备份目录放在游戏安装目录之外，并预留足够空间。
2. **下载日语。** 在 Steam 库右键 Apex Legends，打开「属性」，在语言设置中选择日语。等待下载完成，回到工具点「自动检测 / 刷新」。
3. **先备份，再改回中文。** 点「备份语音包」。默认会勾选所有已检测到的语言。只想备份日语时，点「全不选」，再勾选「日语」。确认「备份到」的路径，点「开始备份」。等日志显示完成，检查失败数和备份目录中的文件。
4. **恢复中文界面。** 在 Steam 把游戏语言改回简体中文，等下载或更新结束，再刷新工具。若日语显示「仅有备份」，选中它，点「切换配音」并确认恢复。工具会把文件复制回游戏目录，再继续切换。

<details>
<summary><strong>查看备份窗口示例</strong></summary>

<p align="center">
  <img src="docs/backup.png" width="570" alt="只勾选日语，确认备份位置后点击开始备份。">
</p>

</details>

## 固定配音

「切换配音」先保存游戏配置，再更新 Steam 中 Apex 的启动项。看到「第一步完成」后，请继续核对右侧的 **Steam 启动项**。

- **Steam 已完全退出**时，工具会自动尝试写入。看到绿色「与当前一致」后，再从 Steam 库启动游戏。
- **Steam 仍在运行**时，右键 Windows 系统托盘中的 Steam 图标，选择退出。仅关闭 Steam 主窗口可能仍会留在后台。等弹窗显示「Steam 已退出」，检查预览并点「立即写入」。
- **点了「稍后再说」**时，第一步保留，原来的 Steam 启动项可能仍然生效。稍后完全退出 Steam，重新选中语言，再点「切换配音」。

<details>
<summary><strong>查看 Steam 启动项写入示例</strong></summary>

<p align="center">
  <img src="docs/steam.png" width="500" alt="确认 Steam 已退出，核对启动项预览，点击立即写入。">
</p>

图中的 `-novid +fps_max 159` 是示例里已有的参数，不需要照抄。日语对应的配音参数是 `+miles_language japanese`。

</details>

## 常见问题

先查看主界面底部最新的「操作日志」，再展开对应问题。

<details>
<summary><strong>目录和文件　·　列表为空、找不到 profile.cfg</strong></summary>

**列表为空或找不到语言**

检查游戏目录。可选择 Apex 根目录、`audio` 或 `audio\ship`。若只有某个语言缺失，检查备份目录或通过 Steam 下载。

**找不到 `profile.cfg`**

先运行一次 Apex 并正常退出，再刷新。仍未找到时，在「配置文件」一行点「浏览」，手动选择下文列出的文件。

</details>

<details>
<summary><strong>启动和配音　·　配音没有变化、启动项不一致</strong></summary>

**启动项显示红色「≠」**

Steam 固定的语言与本地配置不同。完全退出 Apex 和 Steam，重新选择目标语言并点「切换配音」。

**日志显示「未附带配音参数」**

确认已选中已安装的语言。若日志显示通过 `steam://` 启动，工具未找到 Steam 可执行文件，可改用「切换配音」完成固定设置。

**无法确定 Steam 账号或读取启动项**

用目标账号登录 Steam，启动一次 Apex，再依次正常退出游戏和 Steam。重试前确认日志中的提示已解决。

</details>

<details>
<summary><strong>备份和恢复　·　新备份 0 个、更新后没有声音</strong></summary>

**「新备份 0 个」**

先看「跳过」和「失败」。备份目录已有同名、同大小的文件时会跳过。若有失败，按日志检查空间、目录和写入权限。

**更新后缺少声音或提示 `CSOM_MilesAsync_openOrFindFile`**

先恢复默认，在 Steam 验证游戏文件完整性。若仅旧备份出错，重新下载对应语言，选一个空的备份目录重新备份。

**配音为空或想撤销切换**

完全退出游戏和 Steam，再点「恢复默认」。已有语音包和备份会保留。

</details>

<details>
<summary><strong>配置文件　·　备份位置与手动还原</strong></summary>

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
<summary><strong>开发者　·　构建、自检与发布</strong></summary>

在 Windows 上使用 Python 3.12，在仓库根目录运行以下命令。

```powershell
python -m pip install pyinstaller
python -X utf8 test_startup_animation.py -v
python -X utf8 apex_voice_switcher.py --selftest
python -m PyInstaller "Apex语音切换器.spec" --noconfirm
```

生成文件位于 `dist\Apex语音切换器.exe`。窗口图标和版本信息分别来自 `app_icon.ico` 与 `version_info.txt`。作者标记可用 `_verify_mark.py` 检查。

维护者可使用 `python scripts/release.py patch -m "本次改动说明"` 更新版本、提交并推送标签。新增功能用 `minor`，不兼容变更用 `major`。该脚本会向远端推送，请在运行前核对改动和目标分支。

推送版本标签后，GitHub Actions 会校验版本、运行自检、构建 EXE 并创建 Release。也可在「Build & Release」工作流中手动运行，版本号取自所选提交的源码。发布前请同步核对截图和教程。

</details>

## 关于项目

**北冥若曦（蝶梦影）**　·　[全部版本](https://github.com/BEIMINGruoxi/apex-voice-switcher/releases)　·　[提交问题](https://github.com/BEIMINGruoxi/apex-voice-switcher/issues)　·　[邮件反馈](mailto:beimingruoxi@foxmail.com)

反馈时请附版本号、操作步骤和相关日志，并遮盖账号及个人路径。

本项目是非官方社区工具，与 Electronic Arts、Respawn Entertainment 无隶属或合作关系。工具会修改本地配置和 Steam 启动项，恢复语音包时会复制文件到游戏目录。游戏更新可能影响兼容性，使用前请保留备份。作者不提供适用性或账号安全保证。

<sub>采用 <a href="LICENSE">PolyForm Noncommercial License 1.0.0</a>，仅限非商业用途。转载和分发请保留作者署名与许可证。</sub>
