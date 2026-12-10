# Phân tích và thiết kế: lịch sử xem Galaxy Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (Xem lịch sử) | `choice` (`str`: `1` mới nhất trước, `2` cũ nhất trước) | `1`: `to_text_backward()` và `<n> mục`; `2`: `to_text()` và `<n> mục` | Lịch sử rỗng in `None` và `0 mục`; đi xuôi và đi ngược luôn khớp nhau |
| 2 (Xem một phim) | `text` (`str`, `1..40` ký tự) | Ghi vào cuối (`tail`), in `Đã ghi <Tên> vào lịch sử.`; nếu vượt `6` mục bỏ mục cũ nhất và in thêm `Đã bỏ mục cũ nhất: <Tên>.` | Tên rỗng/quá 40 ký tự: `Lỗi: Tên phim phải có từ 1 đến 40 ký tự` (dữ liệu giữ nguyên) |
| 3 (Xóa mục vừa xem) | Không cần nhập thêm | Xóa mục ở `tail` và in `Đã xóa <Tên> khỏi lịch sử.` | Lịch sử rỗng: `Lỗi: Lịch sử xem đang trống` (`remove_first`/`remove_last` báo `IndexError("danh sách rỗng, không có phần tử để xóa")`) |
| 4 (Nhập mục cũ) | `text` (`str`, `1..40` ký tự) | Thêm vào `head` và in `Đã nhập <Tên> vào đầu lịch sử.` | Kiểm tra tên trước; nếu đủ `6` mục báo `Lỗi: Lịch sử đã đủ 6 mục, không nhập thêm mục cũ` |
| Menu chính, menu phụ | `choice` (`str`) | Chạy chức năng tương ứng; chọn `5` in `Hẹn gặp lại trên Galaxy Play!` và thoát | Menu phụ sai: `Lựa chọn không hợp lệ.`; Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
Khởi tạo history = make_history() (4 phim mẫu, head là cũ nhất, tail là mới nhất)
Lặp vô hạn:
    In menu chính (1..5) và đọc lựa chọn
    Nếu chọn 1 (Xem lịch sử):
        Đọc thứ tự (1: to_text_backward, 2: to_text) và in số mục
        Nếu khác 1 và 2: in "Lựa chọn không hợp lệ."
    Nếu chọn 2 (Xem một phim):
        Đọc tên phim -> kiểm tra 1..40 ký tự
        Nếu size >= 6: remove_first() ở head -> add_last() ở tail -> in tên phim (và tên mục bị bỏ nếu có)
    Nếu chọn 3 (Xóa mục vừa xem):
        Nếu size == 0: in "Lỗi: Lịch sử xem đang trống"
        Ngược lại: remove_last() ở tail -> in tên vừa xóa
    Nếu chọn 4 (Nhập mục cũ từ thiết bị khác):
        Đọc tên phim -> kiểm tra 1..40 ký tự -> kiểm tra size < 6 -> add_first() ở head
    Nếu chọn 5 (Thoát):
        In lời chào và dừng vòng lặp
    Khác:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Sơ đồ prev, next

**Trường hợp có 3 node:** `None <- [A] <-> [B] <-> [C] -> None` (`head = A`, `tail = C`, `size = 3`):
- **`remove_first()`:**
  - Trước: `head = A` (`A.prev = None`, `A.next = B`), `B.prev = A`.
  - Sau: `head = B`, đặt `B.prev = None`, `size = 2` $\rightarrow$ `None <- [B] <-> [C] -> None` (`tail` vẫn là `C`).
- **`remove_last()`:**
  - Trước: `tail = C` (`C.prev = B`, `C.next = None`), `B.next = C`.
  - Sau: `tail = B`, đặt `B.next = None`, `size = 2` $\rightarrow$ `None <- [A] <-> [B] -> None` (`head` vẫn là `A`).

**Trường hợp có 1 node:** `None <- [A] -> None` (`head = tail = A`, `size = 1`):
- Cả **`remove_first()`** lẫn **`remove_last()`** đều nhận biết `self.head is self.tail` nên đưa cả `head = None`, `tail = None`, `size = 0` (tránh để sót con trỏ `head` hoặc `tail` trỏ vào node vừa xóa).

## 4. Danh sách đơn và danh sách đôi

| Thao tác | Danh sách đơn (Big-O) | Danh sách đôi (Big-O) | Ghi chú |
|---|---|---|---|
| `add_first` | $O(1)$ | $O(1)$ | Cả hai chỉ nối node mới vào `head` |
| `add_last` | $O(1)$ *(nếu có `tail`)* | $O(1)$ | Nối sau `tail` và cập nhật `tail` |
| `remove_first` | $O(1)$ | $O(1)$ | Đẩy `head = head.next` (danh sách đôi đặt thêm `head.prev = None`) |
| `remove_last` | **$O(n)$** | **$O(1)$** | Danh sách đơn phải duyệt từ `head` để tìm node đứng trước `tail`; danh sách đôi lùi thẳng qua `tail.prev` |
| In mới nhất trước | **$O(n)$ bộ nhớ phụ** *(hoặc $O(n^2)$)* | **$O(n)$ thời gian, đi trực tiếp theo `prev`** | Danh sách đơn không có `prev` nên muốn đảo phải lưu thêm bản sao hoặc đảo list; danh sách đôi đi ngược trực tiếp từ `tail` theo `prev` |

- **Bộ nhớ thêm mỗi node:** Mỗi node danh sách đôi cần thêm **1 con trỏ `prev`** (ngoài `value` và `next` như danh sách đơn), đổi lại thao tác xóa ở cuối `remove_last()` giảm từ $O(n)$ xuống **$O(1)$** và duyệt ngược không cần đảo danh sách.
