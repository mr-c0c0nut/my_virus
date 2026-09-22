import sys
import subprocess
import urllib.request
from io import BytesIO

# 1. Tự động kiểm tra và cài đặt thư viện 'Pillow' nếu chưa có
def check_and_install_dependencies():
    try:
        from PIL import Image, ImageTk
    except ImportError:
        print("Đang cài đặt thư viện 'Pillow' để xử lý hình ảnh...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "Pillow"])

check_and_install_dependencies()

import tkinter as tk
from PIL import Image, ImageTk

class AdvancedLockoutDrill:
    def __init__(self, root):
        self.root = root
        self.root.attributes("-fullscreen", True)
        self.root.attributes("-topmost", True)
        self.root.configure(bg="black")

        # Chặn nút đóng cửa sổ (X)
        self.root.protocol("WM_DELETE_WINDOW", lambda: None)
        
        # Đã loại bỏ phím ESC và F11 theo yêu cầu bài tập nâng cao.
        # Học sinh buộc phải dùng Task Manager (Ctrl + Alt + Del) hoặc Shutdown.

        # Tải hình ảnh từ URL
        self.load_image_from_url()

        # Tiêu đề cảnh báo phong cách Hacker
        self.warning_label = tk.Label(
            root,
            text="Bạn Đã Bị hack , gửi cho tôi 50k hoặc tất cả file của bạn sẽ chết",
            font=("Courier New", 22, "bold"),
            fg="#00FF00",
            bg="black",
            wraplength=1000,
            justify="center"
        )
        self.warning_label.pack(pady=30)

        # Hiển thị ảnh minh họa
        if self.img_tk:
            self.img_label = tk.Label(root, image=self.img_tk, bg="black")
            self.img_label.pack(pady=10)

        # Bộ đếm ngược 24 giờ (24 * 3600 giây)
        self.remaining_time = 24 * 3600
        self.timer_label = tk.Label(
            root,
            text="24:00:00",
            font=("Courier New", 60, "bold"),
            fg="red",
            bg="black"
        )
        self.timer_label.pack(pady=20)

        # Dòng chú thích thử thách
        self.hint_label = tk.Label(
            root,
            text="Tất cả file của bạn sẽ bị xóa sau 24h",
            font=("Arial", 14, "italic"),
            fg="yellow",
            bg="black"
        )
        self.hint_label.pack(pady=10)

        # Bắt đầu chạy đồng hồ đếm ngược
        self.update_timer()

    def load_image_from_url(self):
        url = "https://i.pinimg.com/736x/d1/f6/be/d1f6beba90aa71a8116e6057748610a9.jpg"
        try:
            with urllib.request.urlopen(url) as response:
                image_data = response.read()
            image = Image.open(BytesIO(image_data))
            image = image.resize((300, 300))
            self.img_tk = ImageTk.PhotoImage(image)
        except Exception as e:
            print(f"Không thể tải ảnh: {e}")
            self.img_tk = None

    def update_timer(self):
        if self.remaining_time > 0:
            hours = self.remaining_time // 3600
            minutes = (self.remaining_time % 3600) // 60
            seconds = self.remaining_time % 60
            time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            self.timer_label.config(text=time_str)
            self.remaining_time -= 1
            self.root.after(1000, self.update_timer)
        else:
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = AdvancedLockoutDrill(root)
    root.mainloop()
