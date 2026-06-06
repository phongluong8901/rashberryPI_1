import Adafruit_DHT as dht # Tích hợp thư viện đọc cảm biến DHT và đặt tên viết tắt là dht.
import time                # Tích hợp thư viện thời gian để tạo độ trễ.
import requests            # Tích hợp thư viện giúp gửi các yêu cầu HTTP (gửi link web) lên Internet.

while(True):               # Bắt đầu vòng lặp vô hạn để liên tục đọc và gửi dữ liệu.
    h, t = dht.read_retry(11, 21) # Đọc cảm biến DHT11 ở chân GPIO 21 (BCM), trả về độ ẩm (h) và nhiệt độ (t).
    
    print("Temperature", t) # In giá trị nhiệt độ ra màn hình Terminal để kiểm tra tại chỗ.
    print("Humidity", h)    # In giá trị độ ẩm ra màn hình Terminal để kiểm tra tại chỗ.
    
    time.sleep(1)           # Tạm dừng 1 giây (Lưu ý: Thời gian này cần chỉnh lại, xem giải thích bên dưới).
    
    # Tạo chuỗi URL chứa API Key của ThingSpeak và chèn giá trị nhiệt độ vào field1, độ ẩm vào field2.
    # Cú pháp %s sẽ lần lượt được thay thế bằng giá trị của biến t và h.
    url = "https://api.thingspeak.com/update?api_key=FF2QQAK4DCGGEGMB&field1=%s&field2=%s" % (t, h)
    
    print(url)              # In đường link URL hoàn chỉnh ra màn hình để bạn kiểm tra cấu trúc link.
    requests.get(url)       # Thực hiện lệnh "gõ cửa" truy cập vào đường link trên để đẩy dữ liệu lên server ThingSpeak.