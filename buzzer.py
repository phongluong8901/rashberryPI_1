import RPi.GPIO as GPIO # Tích hợp thư viện điều khiển chân cắm GPIO của Raspberry Pi.
import time             # Tích hợp thư viện thời gian để tạo độ trễ (delay).

GPIO.setmode(GPIO.BOARD) # Cấu hình đếm số chân theo vị trí VẬT LÝ thực tế trên bo mạch (từ 1 đến 40).
GPIO.setup(40, GPIO.OUT) # Thiết lập chân vật lý số 40 làm chân XUẤT tín hiệu điện (Output).
 
while (True):                 # Bắt đầu vòng lặp vô hạn (lặp đi lặp lại liên tục).
    GPIO.output(40, GPIO.HIGH) # Xuất điện áp mức CAO (3.3V) ra chân số 40 -> Bật thiết bị (LED sáng).
    time.sleep(1)             # Giữ nguyên trạng thái bật trong vòng 1 giây.
    GPIO.output(40, GPIO.LOW)  # Xuất điện áp mức THẤP (0V) ra chân số 40 -> Tắt thiết bị (LED tắt).
    time.sleep(1)             # Giữ nguyên trạng thái tắt trong vòng 1 giây.