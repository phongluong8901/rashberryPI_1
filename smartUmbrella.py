import RPi.GPIO as GPIO # Tích hợp thư viện điều khiển các chân cắm GPIO của Raspberry Pi.
from time import sleep  # Tích hợp hàm sleep từ thư viện time để tạo độ trễ khi cần.
import requests         # Tích hợp thư viện gửi yêu cầu HTTP để lấy dữ liệu từ Internet.

# --- CẤU HÌNH PHẦN CỨNG ĐÈN LED RGB ---
rPin = 16 # Khai báo chân GPIO 16 (BCM) điều khiển màu Đỏ (Red).
gPin = 20 # Khai báo chân GPIO 20 (BCM) điều khiển màu Xanh lá (Green).
bPin = 21 # Khai báo chân GPIO 21 (BCM) điều khiển màu Xanh dương (Blue).

GPIO.setmode(GPIO.BCM)    # Chọn cách đếm số chân theo tên chip Broadcom (BCM).
GPIO.setup(16, GPIO.OUT)  # Thiết lập chân 16 làm chân XUẤT tín hiệu (Output) để cấp điện cho LED Đỏ.
GPIO.setup(20, GPIO.OUT)  # Thiết lập chân 20 làm chân XUẤT tín hiệu (Output) để cấp điện cho LED Xanh lá.
GPIO.setup(21, GPIO.OUT)  # Thiết lập chân 21 làm chân XUẤT tín hiệu (Output) để cấp điện cho LED Xanh dương.

# --- HÀM ĐỔI MÀU LED ---
# Hàm nhận vào 3 giá trị x, y, z (chỉ nhận trạng thái 0 hoặc 1) để bật/tắt các màu tương ứng.
def setColor(x, y, z):
    GPIO.output(rPin, x)  # Xuất trạng thái (0 hoặc 1) ra chân LED Đỏ.
    GPIO.output(gPin, y)  # Xuất trạng thái (0 hoặc 1) ra chân LED Xanh lá.
    GPIO.output(bPin, z)  # Xuất trạng thái (0 hoặc 1) ra chân LED Xanh dương.

# --- VÒNG LẶP CHÍNH CỦA CHƯƠNG TRÌNH ---
while(True):
    # Hiển thị thông báo yêu cầu nhập tên thành phố từ bàn phím và gán vào biến 'city'.
    city = input("Enter city name") 
    
    # Tạo đường dẫn URL chứa tên thành phố và mã API Key (appid) để truy vấn dữ liệu thời tiết.
    url = "https://api.openweathermap.org/data/2.5/weather?q=%s&appid=4561f60c5669a8cbb4952b2e7640b9db" % city
    
    r = requests.get(url) # Gửi yêu cầu lên OpenWeatherMap để tải dữ liệu thời tiết về.
    print(r)              # In mã phản hồi HTTP (Ví dụ: <Response [200]> nghĩa là thành công).
    
    s = r.json()          # Chuyển đổi dữ liệu thời tiết nhận được (đang ở dạng chuỗi) thành cấu trúc JSON (Dictionary trong Python).
    
    # Trích xuất dữ liệu từ cấu trúc file JSON:
    t = s["main"]["temp"]     # Lấy giá trị nhiệt độ (Mặc định của API này là độ Kelvin - K).
    h = s["main"]["humidity"] # Lấy giá trị độ ẩm (tính theo %).
    
    print("temperature: ", t) # In giá trị nhiệt độ ra màn hình.
    print("humidity: ", h)    # In giá trị độ ẩm ra màn hình.
    
    # --- THUẬT TOÁN ĐIỀU KHIỂN MÀU ĐÈN THEO NHIỆT ĐỘ (ĐỘ KELVIN) ---
    # Mức 1: Nếu nhiệt độ từ hơn 285K (~12°C) đến 295K (~22°C) - Thời tiết mát mẻ/lạnh:
    if(t > 285 and t <= 295):
        setColor(1, 0, 1) # Bật Đỏ + Bật Xanh dương = Đèn LED sẽ sáng màu TÍM.
        
    # Mức 2: Nếu nhiệt độ từ hơn 295K (~22°C) đến 302K (~29°C) - Thời tiết ấm áp:
    elif(t > 295 and t <= 302):
        setColor(1, 1, 0) # Bật Đỏ + Bật Xanh lá = Đèn LED sẽ sáng màu VÀNG.
        
    # Mức 3: Các trường hợp còn lại (Quá lạnh < 12°C hoặc Quá nóng > 29°C):
    else:
        setColor(0, 1, 1) # Bật Xanh lá + Bật Xanh dương = Đèn LED sẽ sáng màu XANH NGỌC (Cyan).