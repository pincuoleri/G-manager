import mss
import time
import threading
from collections import deque
from config import SCREEN_FILE


class ScreenCapture:
    def __init__(self, monitor_index=1, fps=24):
        self.fps = fps
        self.sct = mss.mss()
        self.monitor = self.sct.monitors[monitor_index]
        # 【循环缓冲区】最新24帧
        self.frame_buffer = deque(maxlen=self.fps)
        # 线程运行标志
        self.running = False
        self.capture_thread = None

    # 后台持续截屏（内部使用）
    def _capture_loop(self):
        interval = 1.0 / self.fps
        while self.running:
            start = time.time()
            frame = self.sct.grab(self.monitor)
            self.frame_buffer.append(frame)
            # 精准帧率控制
            cost = time.time() - start
            if cost < interval:
                time.sleep(interval - cost)

    # 启动后台线程（外部调用）
    def start(self):
        if not self.running:
            self.running = True
            self.capture_thread = threading.Thread(
                target=self._capture_loop,
                daemon=True  # 主线程退出自动关闭
            )
            self.capture_thread.start()
            print("✅ 屏幕捕获后台线程已启动（24帧/秒）")

    # 停止线程（外部调用）
    def stop(self):
        self.running = False
        if self.capture_thread:
            self.capture_thread.join()
        print("🛑 屏幕捕获已停止")

    # 【外部调用接口】
    # 获取最新一帧（最常用）
    def get_lastest_frame(self):
        return self.frame_buffer[-1] if self.frame_buffer else None

    # 获取最近1秒所有24帧
    def get_all_frames(self):
        return list(self.frame_buffer)

    # 获取最老一帧（1秒前）
    def get_oldest_frame(self):
        return self.frame_buffer[0] if self.frame_buffer else None

    # 获取当前缓存帧数
    def get_frame_count(self):
        return len(self.frame_buffer)

    # 保存最后一帧图像到本地
    def save_last_frame(self):
        last_frame = self.get_lastest_frame()
        if last_frame:
            getattr(mss, "tools").to_png(
                getattr(last_frame, "rgb"),
                getattr(last_frame, "size"),
                output=SCREEN_FILE)


if __name__ == "__main__":
    screen = ScreenCapture()
    # 1. 启动后台线程（只需要调用一次）
    screen.start()
    print("主程序继续运行...")
    try:
        while True:
            # 模拟你其他业务逻辑
            time.sleep(2)
            latest = screen.get_lastest_frame()
            print(f"当前缓存帧数: {screen.get_frame_count()} | 最新帧尺寸: {latest.size if latest else '无'}")
    except KeyboardInterrupt:
        screen.stop()