import RPi.GPIO as GPIO # Tích hợp thư viện điều khiển chân cắm GPIO của Raspberry Pi.

GPIO.setmode(GPIO.BCM)  # Cấu hình đếm số chân theo tên chip Broadcom (BCM).
GPIO.setup(21, GPIO.IN) # Thiết lập chân BCM 21 đóng vai trò là chân NHẬN tín hiệu vào (Input).
 
while(True):             # Bắt đầu một vòng lặp vô hạn để liên tục kiểm tra trạng thái chân cắm.
    x = GPIO.input(21)  # Đọc trạng thái điện áp tại chân số 21 và gán vào biến x.
    print(x)            # In giá trị của biến x ra màn hình (Kết quả sẽ là số 1 hoặc số 0).