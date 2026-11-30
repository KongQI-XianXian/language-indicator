import ctypes
from ctypes import wintypes
import tkinter as tk

user32 = ctypes.windll.user32
imm32 = ctypes.windll.imm32

# Win32 常量
VK_CAPITAL = 0x14
IMC_GETCONVERSIONMODE = 0x0001
IME_CMODE_NATIVE = 0x0001

user32.GetForegroundWindow.restype = wintypes.HWND
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
imm32.ImmGetDefaultIMEWnd.argtypes = [wintypes.HWND]
imm32.ImmGetDefaultIMEWnd.restype = wintypes.HWND
user32.SendMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.SendMessageW.restype = ctypes.c_ssize_t


def is_caps_on() -> bool:
    return bool(user32.GetKeyState(VK_CAPITAL) & 0x0001)


def is_chinese_ime() -> bool:
    hwnd = user32.GetForegroundWindow()
    if not hwnd:
        return False
    ime_hwnd = imm32.ImmGetDefaultIMEWnd(hwnd)
    if not ime_hwnd:
        return False
    mode = user32.SendMessageW(ime_hwnd, 0x0283, IMC_GETCONVERSIONMODE, 0)  # WM_IME_CONTROL
    return bool(mode & IME_CMODE_NATIVE)


class StatusWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("输入状态")
        self.root.overrideredirect(True)      # 无边框独立小窗
        self.root.attributes("-topmost", True)  # 始终置顶
        self.root.attributes("-alpha", 0.92)  # 轻微半透明

        # 初始放在屏幕右上角附近，可鼠标拖动
        self.root.geometry("+1400+80")

        self.frame = tk.Frame(self.root, bg="#1E1E2E", padx=10, pady=5, highlightbackground="#45475A", highlightthickness=1)
        self.frame.pack()

        self.label = tk.Label(
            self.frame,
            text="英 | a",
            font=("Microsoft YaHei UI", 12, "bold"),
            fg="#89B4FA",
            bg="#1E1E2E",
        )
        self.label.pack()

        # 绑定拖动与右键菜单
        for widget in (self.frame, self.label):
            widget.bind("<ButtonPress-1>", self.start_move)
            widget.bind("<B1-Motion>", self.do_move)
            widget.bind("<Button-3>", self.show_menu)

        self.menu = tk.Menu(self.root, tearoff=0)
        self.menu.add_command(label="切换置顶 (当前: 开启)", command=self.toggle_topmost)
        self.menu.add_separator()
        self.menu.add_command(label="退出", command=self.root.destroy)
        self.topmost = True

        self._drag_x = 0
        self._drag_y = 0

        self.update_status()
        self.root.mainloop()

    def start_move(self, event):
        self._drag_x = event.x
        self._drag_y = event.y

    def do_move(self, event):
        x = self.root.winfo_x() + event.x - self._drag_x
        y = self.root.winfo_y() + event.y - self._drag_y
        self.root.geometry(f"+{x}+{y}")

    def toggle_topmost(self):
        self.topmost = not self.topmost
        self.root.attributes("-topmost", self.topmost)
        state_text = "开启" if self.topmost else "关闭"
        self.menu.entryconfigure(0, label=f"切换置顶 (当前: {state_text})")

    def show_menu(self, event):
        self.menu.tk_popup(event.x_root, event.y_root)

    def update_status(self):
        cn = is_chinese_ime()
        caps = is_caps_on()

        lang_text = "中" if cn else "英"
        caps_text = "CAP:开(A)" if caps else "小写(a)"

        if caps:
            fg_color = "#F38BA8"   # 红色提醒 Caps Lock 开启
        elif cn:
            fg_color = "#A6E3A1"   # 绿色表示中文输入状态
        else:
            fg_color = "#89DCEB"   # 青色表示英文输入状态

        self.label.config(text=f"{lang_text} | {caps_text}", fg=fg_color)
        self.root.after(120, self.update_status)


if __name__ == "__main__":
    StatusWindow()