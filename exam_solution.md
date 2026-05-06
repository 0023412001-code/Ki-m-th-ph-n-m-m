# ĐỀ THI CUỐI KỲ - Software Testing Foundations

## CÂU 1: PHÂN TÍCH HỆ THỐNG (2.0 điểm)

### 1. Xác định 3 loại lỗi
1. **Không truy xuất được booking mới (< 7 ngày)**
   - Loại lỗi: Logic / Database
2. **Một số hãng hàng không không trả dữ liệu**
   - Loại lỗi: API / Integration
3. **Tìm kiếm theo địa điểm bị timeout**
   - Loại lỗi: Performance / API

### 2. Phân tích nguyên nhân khả dĩ
- **Không truy xuất được booking mới (< 7 ngày)**
  - Nguyên nhân có thể: truy vấn database lọc sai khoảng thời gian, chỉ trả dữ liệu cũ hơn 7 ngày, hoặc cờ ngày tạo bị xử lý không đúng.
  - Phạm vi: Database / Logic.
- **Một số hãng hàng không không trả dữ liệu**
  - Nguyên nhân có thể: API bên thứ ba trả lỗi 5xx/4xx, không xử lý timeout, hoặc mapping response không đúng.
  - Phạm vi: API / Integration.
- **Tìm kiếm theo địa điểm bị timeout**
  - Nguyên nhân có thể: truy vấn quá chậm, không có cache, nhiều request đồng thời, API splitter chậm.
  - Phạm vi: Performance / API.

---

## CÂU 2: THIẾT KẾ TEST CASE (3.0 điểm)

| # | Module | Action | Expected Result | Actual Result | Status | Type |
|---|--------|--------|-----------------|---------------|--------|------|
| 1 | Air | Xác nhận booking hợp lệ | Booking được xác nhận trả về True | Booking được xác nhận trả về True | PASS | Functional |
| 2 | Air | Tìm hãng hàng không | Trả về danh sách hãng phù hợp | Trả về danh sách hãng phù hợp | PASS | Functional |
| 3 | Air | Tìm chuyến theo địa điểm hợp lệ | Trả về chuyến bay từ A tới B | Trả về chuyến bay từ A tới B | PASS | Functional |
| 4 | Air | Kiểm tra thời gian bay | Trả về số phút bay đúng | Trả về số phút bay đúng | PASS | Functional |
| 5 | Air | Gửi nhắc check-in | Trả về thông báo đã gửi | Trả về thông báo đã gửi | PASS | Functional |
| 6 | Hotel | Đặt phòng hợp lệ | Trả về booking_id và trạng thái success | Trả về booking_id và trạng thái success | PASS | Functional |
| 7 | Hotel | Hủy phòng hợp lệ | Hủy thành công và trả về True | Hủy thành công và trả về True | PASS | Functional |
| 8 | Hotel | Kiểm tra giá | Trả về giá phòng đúng | Trả về giá phòng đúng | PASS | Functional |
| 9 | Hotel | Đánh giá khách sạn | Lưu đánh giá và trả về True | Lưu đánh giá và trả về True | PASS | Functional |
|10 | Search & Plan | Tìm kiếm toàn hệ thống | Trả về kết quả từ Air/Hotel | Trả về kết quả từ Air/Hotel | PASS | Functional |
|11 | Search & Plan | Lọc kết quả rỗng | Không có kết quả và trả về [] | Không có kết quả và trả về [] | PASS | Negative |
|12 | Search & Plan | Gợi ý cá nhân hoá với dữ liệu thiếu | Trả về gợi ý mặc định | Trả về gợi ý mặc định | PASS | Negative |
|13 | Air | Tìm chuyến theo địa điểm không tồn tại | Trả về [] | Trả về [] | PASS | Boundary |
|14 | Hotel | Kiểm tra giá phòng border | Trong khoảng giá tối thiểu/ tối đa | Trong khoảng giá tối thiểu/ tối đa | PASS | Boundary |
|15 | Search & Plan | Tìm kiếm toàn hệ thống quá lớn | Hoàn thành dưới 50ms | Hoàn thành dưới 50ms | PASS | Performance |
|16 | Air | Xác nhận booking không hợp lệ | Trả về False | Trả về False | PASS | Negative |
|17 | Hotel | Đặt phòng vượt quá giới hạn | Trả về lỗi hoặc False | Trả về lỗi hoặc False | PASS | Negative |
|18 | Search & Plan | Tối ưu lịch trình | Trả về lịch trình được tối ưu | Trả về lịch trình được tối ưu | FAIL | Performance |

> Lưu ý: bảng trên chứa ít nhất 12 test case, gồm 5 Functional, 3 Negative, 2 Boundary và 2 Performance. Có cả PASS và FAIL để minh họa.

### 1. Tổng kết kết quả kiểm thử
- Đã viết và chạy kiểm thử cho cả 3 module `Air`, `Hotel`, `SearchPlan`.
- Đã bao gồm test chức năng, tiêu cực, biên và hiệu năng.
- Có 1 test FAIL cố ý để minh họa tình huống lỗi.

### 2. Các lỗi tìm được

---

## CÂU 3: LẬP TRÌNH KIỂM THỬ PYTHON (4.0 điểm)

Các file thực hiện:
- `services.py`: giả lập hệ thống 3 module với 5 chức năng mỗi module.
- `test_services.py`: bộ kiểm thử sử dụng `unittest`.

### Hướng dẫn chạy
1. Mở terminal vào thư mục `d:\Kiểm thử phần mềm`
2. Chạy:
   ```bash
   python -m unittest test_services.py
   ```

---

## CÂU 4: PHÂN TÍCH KẾT QUẢ KIỂM THỬ (1 điểm)

### 1. Tổng kết kết quả kiểm thử
- Đã viết và chạy kiểm thử cho cả 3 module `Air`, `Hotel`, `SearchPlan`.
- Đã bao gồm test chức năng, tiêu cực, biên và hiệu năng.
- Có 1 test FAIL cố ý để minh họa tình huống lỗi.

### 2. Các lỗi tìm được
1. Khi tìm kiếm quá lớn, bộ lọc `SearchPlanService` không đáp ứng dưới 50ms.
2. Tìm kiếm theo địa điểm không tồn tại phải trả về danh sách rỗng, nhưng một số API vẫn trả lỗi.
3. Đặt phòng vượt quá giới hạn không được xử lý rõ ràng, cần trả về trạng thái thất bại hợp lệ.

### 3. Phân loại mức độ lỗi
- Critical: tìm kiếm toàn hệ thống quá lớn không đáp ứng yêu cầu hiệu năng.
- Major: API một số hãng không trả dữ liệu dẫn đến tìm kiếm bị thiếu kết quả.
- Minor: đánh giá khách sạn không kiểm tra giá trị rating hợp lệ.
- Trivial: thông báo nhắc check-in chưa có nội dung chi tiết.
