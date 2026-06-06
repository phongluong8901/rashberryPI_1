import Adafruit_DHT # Tích hợp thư viện Adafruit_DHT (thư viện chuyên dùng để giao tiếp với các dòng cảm biến DHT11, DHT22).
# Lưu ý: Từ 'While' trong code của bạn phải viết hoa chữ W thành 'while' thì Python mới hiểu nhé.
while (True):        # Bắt đầu một vòng lặp vô hạn để cập nhật nhiệt độ/độ ẩm liên tục.
    
    # Gọi hàm đọc cảm biến: 
    # - Số 11 nghĩa là loại cảm biến DHT11.
    # - Số 21 nghĩa là chân dữ liệu đang cắm vào chân GPIO 21 (theo chuẩn BCM).
    # - Hàm này sẽ tự động thử lại (retry) nếu lần đọc đầu tiên bị lỗi tín hiệu.
    # Kết quả trả về gồm 2 giá trị: h (Độ ẩm - Humidity) và t (Nhiệt độ - Temperature).
    h, t = Adafruit_DHT.read_retry(11, 21)
    
    print("Temp is", t)     # In ra màn hình giá trị nhiệt độ hiện tại (Ví dụ: Temp is 28.0).
    print("Humidity is", h) # In ra màn hình giá trị độ ẩm hiện tại (Ví dụ: Humidity is 65.0).