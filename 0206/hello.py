# hello.py

import tkinter as tk
from tkinter import ttk
import pyautogui
import threading
import time

class MouseClickerApp:
    def __init__(self, root):
        v = 0
        v = 1.0
        str1 = "1"
        v = int(str1)
        num = str(v)

        self.root = root
        self.root.title("鼠标连点器")
        self.root.geometry("300x250")

        # 控制点击状态的变量
        self.clicking = False
        self.click_position = None  # 存储用户选择的点击位置

        # 创建界面元素
        self.label = ttk.Label(root, text="设置点击间隔（秒）:")
        self.label.pack(pady=10)

        self.interval_entry = ttk.Entry(root)
        self.interval_entry.insert(0, "0.1")  # 默认间隔为0.1秒
        self.interval_entry.pack(pady=5)

        self.select_pos_button = ttk.Button(root, text="选取点击位置", command=self.select_position)
        self.select_pos_button.pack(pady=5)

        self.start_button = ttk.Button(root, text="开始点击", command=self.start_clicking)
        self.start_button.pack(pady=10)

        self.stop_button = ttk.Button(root, text="停止点击", command=self.stop_clicking)
        self.stop_button.pack(pady=5)

    def select_position(self):
        """让用户选择点击位置"""
        self.root.iconify()  # 最小化窗口以便用户操作
        self.root.after(100, self._wait_for_click)  # 等待用户点击

    def _wait_for_click(self):
        """监听鼠标点击事件并获取坐标"""
        try:
            x, y = pyautogui.position()  # 获取当前鼠标位置
            self.click_position = (x, y)
            print(f"已选择点击位置: {self.click_position}")
            self.root.deiconify()  # 恢复窗口
        except Exception as e:
            print(f"选取位置失败: {e}")

    def start_clicking(self):
        if not self.clicking:
            try:
                interval = float(self.interval_entry.get())
                self.clicking = True
                # 在新线程中执行点击操作，避免阻塞GUI
                threading.Thread(target=self.click_loop, args=(interval,), daemon=True).start()
            except ValueError:
                tk.messagebox.showerror("错误", "请输入有效的数字作为间隔时间")

    def stop_clicking(self):
        self.clicking = False

    def click_loop(self, interval):
        while self.clicking:
            if self.click_position:
                pyautogui.click(self.click_position[0], self.click_position[1])  # 使用自定义位置点击
            else:
                pyautogui.click()  # 如果未设置位置，则默认当前位置点击
            time.sleep(interval)

if __name__ == "__main__":
    root = tk.Tk()
    app = MouseClickerApp(root)
    root.mainloop()
