# language-indicator
w10-language-indicator

# language-indicator

一个轻量级的 Windows 置顶状态小窗，用于实时显示当前输入法中/英状态以及 Caps Lock 大小写锁定状态，减少打字误触。

## 功能
- 置顶悬浮显示中/英状态与 Caps Lock 状态（大写开启时高亮提醒）
- 支持鼠标拖拽调整位置，右键菜单支持切换置顶与退出
- 使用 Python (`tkinter` + `ctypes`) 编写，可通过 PyInstaller 打包为独立 `language-indicator.exe`
