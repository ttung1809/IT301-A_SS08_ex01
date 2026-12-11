Dưới đây là nội dung để dán vào `PHAN_TICH.md` và phần sửa trong `thoi_luong.py`.

## `PHAN_TICH.md`

```markdown
# Phân tích lỗi

## 1. Tổng 8:48 là bao nhiêu giây? Thiếu bài nào?

8:48 = 8 * 60 + 48 = 528 giây.

Tổng đúng là 743 giây. Chênh lệch:

743 - 528 = 215 giây.

215 giây đúng bằng thời lượng bài đầu tiên `ZM001 - 215`.

Vì vậy vòng lặp `total_seconds` đã bắt đầu từ `playlist.head.next`, tức là bỏ qua node đầu tiên `playlist.head`.

## 2. Sửa dòng khởi tạo `current` trong `total_seconds`

Phải sửa:

```python
current = playlist.head.next
```

thành:

```python
current = playlist.head
```

Sau khi sửa, với danh sách rỗng `playlist.head` là `None`, vòng lặp `while current is not None` không chạy, hàm trả về `0` và không còn báo lỗi.

## 3. Trong `longest_song`, hai giá trị so sánh thuộc kiểu gì? Vì sao `"95" > "248"` là `True`?

Hai giá trị được so sánh là:

```python
current.value.split(" - ")[1]
best.value.split(" - ")[1]
```

`split(" - ")` trả về danh sách chuỗi, nên phần tử `[1]` là **chuỗi**.

Python so sánh chuỗi theo thứ tự từng ký tự từ trái sang phải. Ký tự `'9'` lớn hơn `'2'`, nên `"95" > "248"` là `True`, dù về giá trị số 95 nhỏ hơn 248.

## 4. Với cách so sánh hiện tại, danh sách `"ZM001 - 95"`, `"ZM002 - 1000"` chọn bài nào? Sửa phép so sánh

Với so sánh chuỗi, `"1000" > "95"` là `False` vì `'1' < '9'`. Do đó bài được chọn là:

```text
ZM001 - 95
```

Phép so sánh đúng phải đổi sang số nguyên:

```python
if int(current.value.split(" - ")[1]) > int(best.value.split(" - ")[1]):
    best = current
```

Hoặc tối ưu hơn:

```python
current_seconds = int(current.value.split(" - ")[1])
best_seconds = int(best.value.split(" - ")[1])
if current_seconds > best_seconds:
    best = current
```

## 5. Khi hai bài cùng số giây, mã giữ bài đứng trước hay đứng sau?

Mã giữ bài **đứng trước**.

Vì điều kiện cập nhật là `>` chứ không phải `>=`. Khi gặp bài có cùng số giây, điều kiện sai nên `best` không bị thay đổi.

## 6. `longest_song` cần thêm kiểm tra gì cho danh sách rỗng?

Cần kiểm tra trước khi truy cập `.next` hoặc `.value`:

```python
if playlist.head is None:
    return None
```

## 7. Vì sao `format_duration(185)` ra `3:5`? Cách sửa

Vì:

```python
185 // 60 = 3
185 % 60 = 5
str(5) = "5"
```

Nên kết quả là `"3:5"`.

Để phần giây luôn đủ hai chữ số, dùng f-string định dạng `02d`:

```python
return f"{minutes}:{rest:02d}"
```

Hoặc:

```python
return str(minutes) + ":" + str(rest).zfill(2)
```

## 8. Ba hàm có làm thay đổi danh sách không? Big-O?

Ba hàm không làm thay đổi danh sách phát: không thêm, xóa hay sửa node.

- `total_seconds`: duyệt toàn bộ danh sách một lần → `O(n)`.
- `longest_song`: duyệt toàn bộ danh sách một lần → `O(n)`.
- `format_duration`: xử lý số học cố định → `O(1)`.

Bộ nhớ phụ của `total_seconds` và `longest_song` là `O(1)`.
```

## `thoi_luong.py` — phần ba hàm cần sửa

Giữ nguyên lớp `Node`, lớp `Playlist` và đoạn chạy thử. Thay ba hàm bằng:

```python
def total_seconds(playlist):
    # Tổng số giây của mọi bài trong danh sách phát
    total = 0
    current = playlist.head
    while current is not None:
        total += int(current.value.split(" - ")[1])
        current = current.next
    return total


def longest_song(playlist):
    # Bài có thời lượng dài nhất; bằng nhau thì lấy bài đứng trước;
    # danh sách rỗng trả None
    if playlist.head is None:
        return None

    best = playlist.head
    best_seconds = int(best.value.split(" - ")[1])
    current = playlist.head.next

    while current is not None:
        current_seconds = int(current.value.split(" - ")[1])
        if current_seconds > best_seconds:
            best = current
            best_seconds = current_seconds
        current = current.next

    return best.value


def format_duration(seconds):
    # Đổi số giây thành chuỗi "phút:giây", phần giây luôn có hai chữ số
    minutes = seconds // 60
    rest = seconds % 60
    return f"{minutes}:{rest:02d}"
```

Kết quả chạy thử sẽ là:

```text
Tổng thời lượng: 12:23
Bài dài nhất: ZM003 - 248
Thời lượng bài ZM004: 3:05
Tổng thời lượng danh sách mới: 0:00
Bài dài nhất của danh sách mới: None
```