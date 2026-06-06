import RPi.GPIO as GPIO # Tích hợp thư viện điều khiển chân cắm GPIO của Raspberry Pi.
import requests         # Tích hợp thư viện giúp gửi các yêu cầu HTTP (gửi link Webhook) lên Internet.

GPIO.setmode(GPIO.BCM)  # Cấu hình đếm số chân theo tên chip Broadcom (BCM).
GPIO.setup(21, GPIO.IN) # Thiết lập chân BCM 21 làm chân NHẬN tín hiệu vào (Input) từ cảm biến PIR.

# Khai báo đường link Webhook của IFTTT chứa tên sự kiện "motion_detected" và mã khóa cá nhân (Secret Key) của bạn.
url = "https://maker.ifttt.com/trigger/motion_detected/json/with/key/mkK5u4TfiAeqVhv7-LeXBA9fdrBW7-C6JcI4DansRye"

while(True):             # Bắt đầu vòng lặp vô hạn để liên tục giám sát an ninh.
    x = GPIO.input(21)  # Đọc trạng thái điện áp tại chân 21 (1: có trộm, 0: không có gì).
    
    if(x == 1):         # NẾU phát hiện chuyển động (Cảm biến PIR xuất mức cao 3.3V):
        print("sending email")       # In thông báo "đang gửi email" ra màn hình Terminal để bạn theo dõi.
        r = requests.get(url)        # Kích hoạt đường link Webhook trên để IFTTT tự động gửi email cho bạn.
        print("response: ", r.text)  # In phản hồi từ server IFTTT (thường là "Congratulations! You've fired...") để biết gửi thành công hay chưa.
        
    else:               # NGƯỢC LẠI, nếu không có chuyển động (x == 0):
        print("No motion detected")  # In thông báo "Không phát hiện chuyển động" ra màn hình.