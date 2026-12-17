# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:**
- **Lớp:**
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
hashkidev@hashkidev phonedoc % python3 -m pytest -q test_roi_hang.py

..                                                                                                                                                                                            [100%]
2 passed in 0.00s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
H1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False

```

|            Trường hợp                      | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai     |
|                                            |                         |                      |
| TH1. Hàng rỗng                             |          Đúng           |       Không có       |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng    | Đúng                    |       Không có       |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới |           Đúng       |       Không có       |
| TH4. Mã bảo hành không có trong hàng       |          Đúng           |     Không có         |


### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trường hợp xấu nhất (node nằm cuối hàng hoặc không tồn tại), thuật toán phải duyệt tuần tự qua toàn bộ n node từ `head` đến `tail`. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần cập nhật một số lượng hằng số con trỏ (`prev.next`, `head`, `tail`) và giảm `_size`, không phụ thuộc vào số phần tử n. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, độ phức tạp tổng thể của `roi_hang` vẫn là O(n). Danh sách liên kết đôi chỉ giúp gỡ node trong O(1) khi đã có sẵn tham chiếu tới node đó, còn bước tìm node theo `value` vẫn bắt buộc duyệt tuyến tính tối đa n phần tử.

