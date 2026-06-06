# Nhập các mô-đun lõi từ thư viện mã nguồn thấp (AWS Common Runtime) để xử lý mạng và bảo mật.
from awscrt import io, mqtt, auth, http
# Nhập bộ dựng kết nối MQTT chuyên dụng cho AWS IoT.
from awsiot import mqtt_connection_builder
import time as time     # Tích hợp thư viện thời gian để tạo độ trễ.
import json             # Tích hợp thư viện JSON để đóng gói cấu trúc dữ liệu gửi đi.
import Adafruit_DHT as dht # Tích hợp thư viện đọc cảm biến nhiệt độ/độ ẩm DHT.

# --- CẤU HÌNH THÔNG SỐ ĐƯỜNG TRUYỀN VÀ BẢO MẬT ---
# Địa chỉ URL Endpoint duy nhất của tài khoản AWS IoT Core của bạn.
ENDPOINT = "a3vm########.iot.us-east-1.amazonaws.com" 
CLIENT_ID = "rpiDevice"         # Tên định danh duy nhất của thiết bị trên AWS (Thường trùng với tên 'Thing').
PATH_TO_CERT = "certificate.pem.crt" # Đường dẫn tới file Chứng chỉ thiết bị công khai (tải từ AWS).
PATH_TO_KEY = "private.pem.key"      # Đường dẫn tới file Khóa bí mật (Private Key) của thiết bị.
PATH_TO_ROOT = "AmazonRootCA1.pem"   # Đường dẫn tới file Chứng chỉ gốc của Amazon để xác thực Server tin cậy.
TOPIC = "iotdata"               # Tên kênh/chủ đề (Topic MQTT) mà thiết bị sẽ bắn dữ liệu vào.

# --- KHỞI TẠO TÀI NGUYÊN HỆ THỐNG PHẦN CỨNG ---
event_loop_group = io.EventLoopGroup(1) # Khởi tạo vòng lặp sự kiện (Event Loop) sử dụng 1 luồng xử lý (thread) nền.
host_resolver = io.DefaultHostResolver(event_loop_group) # Bộ phân giải để biến đổi tên miền Endpoint thành địa chỉ IP.
client_bootstrap = io.ClientBootstrap(event_loop_group, host_resolver) # Trình khởi động giúp thiết lập kết nối mạng.

# --- CẤU HÌNH KẾT NỐI MQTT MÃ HÓA (mTLS) ---
# Hàm này tự động nạp các chứng chỉ bảo mật để tạo ra đường truyền mã hóa an toàn tuyệt đối.
mqtt_connection = mqtt_connection_builder.mtls_from_path(
            endpoint=ENDPOINT,
            cert_filepath=PATH_TO_CERT,
            pri_key_filepath=PATH_TO_KEY,
            client_bootstrap=client_bootstrap,
            ca_filepath=PATH_TO_ROOT,
            client_id=CLIENT_ID,
            clean_session=False, # Giữ lại phiên làm việc trước đó, không xóa các tin nhắn cũ chưa xử lý.
            keep_alive_secs=6    # Cứ mỗi 6 giây, thiết bị sẽ tự động gửi gói tin Ping nhỏ để báo cho AWS là mình còn Online.
            )

print("Connecting to {} with client ID '{}'...".format(ENDPOINT, CLIENT_ID))

# --- TIẾN HÀNH KẾT NỐI ---
connect_future = mqtt_connection.connect() # Bắt đầu gửi yêu cầu kết nối không đồng bộ lên AWS.
connect_future.result()                    # Chặn chương trình lại, đợi đến khi AWS xác thực chứng chỉ thành công và báo về.
print("Connected!")

print('Begin Publish')

# --- VÒNG LẶP GỬI DỮ LIỆU VÔ HẠN ---
while(True):
    h, t = dht.read_retry(11, 21) # Đọc dữ liệu từ cảm biến DHT11 kết nối tại chân GPIO 21 (BCM).
    print("Temperature is {} and Humidity is {}".format(t, h)) # In kết quả đọc thô ra màn hình máy tính.
    
    # Đóng gói dữ liệu thành một cấu trúc Dictionary của Python.
    message = {"id" : "Rpi_Device", "Temperature": t, "Humidity": h}
    
    # Publish (Xuất bản) gói tin lên AWS IoT Core:
    # - topic: gửi vào kênh "iotdata"
    # - payload: dùng json.dumps() để chuyển cấu trúc dữ liệu Python thành một chuỗi văn bản JSON chuẩn hóa.
    # - qos: Đặt chất lượng dịch vụ ở mức AT_LEAST_ONCE (Đảm bảo tin nhắn tới đích ít nhất 1 lần, nếu lỗi sẽ tự gửi lại).
    mqtt_connection.publish(topic=TOPIC, payload=json.dumps(message), qos=mqtt.QoS.AT_LEAST_ONCE)
    
    print("Published: '" + json.dumps(message) + "' to the topic: " + "'iotdata'")
    time.sleep(1) # Tạm dừng 1 giây trước khi lặp lại (Lưu ý quan trọng: xem giải thích bên dưới).

# Các dòng lệnh bên dưới sẽ không bao giờ được thực thi vì vòng lặp 'while(True)' phía trên chạy mãi mãi.
print('Publish End')
disconnect_future = mqtt_connection.disconnect() # Lệnh ngắt kết nối an toàn.
disconnect_future.result()