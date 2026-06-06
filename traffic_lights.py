import RPi.GPIO as GPIO # Tích hợp thư viện điều khiển chân GPIO của Raspberry Pi.
import time             # Tích hợp thư viện thời gian để tạo độ trễ (delay).

GPIO.setmode(GPIO.BOARD) # Cấu hình đếm số chân theo thứ tự VẬT LÝ (từ chân số 1 đến số 40 trên mạch).
GPIO.setup(36, GPIO.OUT) # Thiết lập chân vật lý số 36 làm chân XUẤT tín hiệu (Output).
GPIO.setup(38, GPIO.OUT) # Thiết lập chân vật lý số 38 làm chân XUẤT tín hiệu (Output).
GPIO.setup(40, GPIO.OUT) # Thiết lập chân vật lý số 40 làm chân XUẤT tín hiệu (Output).
 
while (True):                 # Bắt đầu vòng lặp vô hạn (chạy liên tục).
    # --- Trạng thái 1: Bật chân 36, Tắt chân 38 và 40 ---
    GPIO.output(36, GPIO.HIGH) # Bật chân 36 (Cấp điện 3.3V).
    GPIO.output(38, GPIO.LOW)  # Tắt chân 38 (Ngắt điện về 0V).
    GPIO.output(40, GPIO.LOW)  # Tắt chân 40 (Ngắt điện về 0V).
    time.sleep(1)             # Giữ nguyên trạng thái này trong 1 giây.

    # --- Trạng thái 2: Bật chân 38, Tắt chân 36 và 40 ---
    GPIO.output(36, GPIO.LOW)  # Tắt chân 36.
    GPIO.output(38, GPIO.HIGH) # Bật chân 38.
    GPIO.output(40, GPIO.LOW)  # Tắt chân 40.
    time.sleep(1)             # Giữ nguyên trạng thái này trong 1 giây.

    # --- Trạng thái 3: Bật chân 40, Tắt chân 36 và 38 ---
    GPIO.output(36, GPIO.LOW)  # Tắt chân 36.
    GPIO.output(38, GPIO.LOW)  # Tắt chân 38.
    GPIO.output(40, GPIO.HIGH) # Bật chân 40.
    time.sleep(1)             # Giữ nguyên trạng thái này trong 1 giây.