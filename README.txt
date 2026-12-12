MATCHA KHUM V12 — TEST FEEDBACK TRÊN NHIỀU MÁY

1. Giải nén ZIP vào một thư mục.
2. Cài Python 3 nếu chưa có. Mở Terminal tại thư mục vừa giải nén.
3. Chạy: python3 server.py (macOS/Linux) hoặc py server.py (Windows).
4. Máy chủ mở http://localhost:8000 bằng Chrome.
5. Các máy khác kết nối cùng Wi-Fi, mở http://IP-CUA-MAY-CHU:8000 .
   Địa chỉ IP nội bộ xem trong cài đặt Wi-Fi (ví dụ 192.168.1.10).
   Nếu không truy cập được, kiểm tra firewall và chế độ cô lập thiết bị của Wi-Fi.
6. Máy A mở chi tiết món và gửi feedback. Máy B mở cùng món; danh sách tự cập nhật khoảng 4 giây/lần.

Không mở index.html trực tiếp nếu muốn dùng chung dữ liệu. Giữ Terminal chạy trong thời gian test.
Các feedback mới được lưu ở feedback.sqlite3. Feedback cũ ở V11 không tự nhập vào máy chủ.
Chỉ feedback và điểm sao được đồng bộ; vote, giỏ hàng, điểm thưởng, referral vẫn lưu trên trình duyệt.
Để test từ các mạng khác nhau cần triển khai lên hosting Python có ổ lưu trữ bền vững, HTTPS và một cơ sở dữ liệu dùng chung. PORT và KHUM_DB có thể được đặt bằng biến môi trường.
Đây là máy chủ prototype cho nhóm thử nghiệm tin cậy, không có xác thực người dùng hoặc kiểm duyệt nội dung; không dùng để bán hàng thật hoặc mở công khai khi chưa bổ sung bảo mật. Không nhập dữ liệu cá nhân thật.
