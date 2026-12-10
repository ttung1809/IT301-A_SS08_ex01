Dưới đây là bài làm tham khảo đầy đủ theo cấu trúc đề yêu cầu. Bạn giữ nguyên `Node`, `to_text`, `kiem_tra.py` gốc của thư mục khởi đầu; nếu tên thuộc tính/ hàm trong skeleton khác, chỉ cần đổi tên tương ứng.

---

## 1. `PHAN_TICH.md`

```markdown
# PHÂN TÍCH & THIẾT KẾ — CELLPHONES PRE-ORDER CLI

## 1. Cấu trúc dữ liệu

- `Node`: gồm `data` (mã khách) và `next`.
- `PreorderList`: quản lý `head`, `tail`. Không dùng `list` Python để lưu danh sách khách.
- Danh sách mẫu: `make_list()` tạo `KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None`.

## 2. Input / Output từng chức năng

### Chức năng 1 — Xem danh sách
Menu phụ:
- `1`: in toàn bộ bằng `to_text(head)` và `Tổng: <n> khách`.
- `2`: nhập `Từ vị trí`, in tối đa 3 khách từ vị trí đó, mỗi dòng dạng `<vị trí>. <mã>`.
- Menu phụ sai: `Lựa chọn không hợp lệ.`
- Vị trí sai: `Vị trí không hợp lệ (1-<n>).`

### Chức năng 2 — Khách đặt cọc
- Nhập `Mã khách`.
- Chuẩn hóa chữ hoa, kiểm tra dạng `KH` + 3 chữ số.
- Nếu sai dạng: `Mã khách không hợp lệ.`
- Nếu trùng: `Mã khách đã tồn tại.`
- Nếu hợp lệ: thêm cuối, in `Đã nhận cọc của <mã>, vị trí <n+1>.`

### Chức năng 3 — Chèn khách ưu tiên
- Nhập mã trước, kiểm tra dạng và trùng trước khi nhập vị trí.
- Vị trí hợp lệ: `1 .. n+1`.
- Nếu vị trí sai: `Vị trí không hợp lệ (1-<n+1>).`
- Thành công: chèn vào đúng vị trí, cập nhật `head`/`tail` nếu cần.

### Chức năng 4 — Hủy suất theo vị trí
- Nếu danh sách rỗng: `Danh sách trống.`
- Vị trí hợp lệ: `1 .. n`.
- Nếu vị trí sai: `Vị trí không hợp lệ (1-<n>).`
- Hủy đầu: đổi `head`; nếu rỗng thì `tail = None`.
- Hủy cuối: `prev.next = None`, `tail = prev`.

### Chức năng 5 — Thoát
- Kết thúc chương trình.

## 3. Luồng chương trình

```
make_list()
in tiêu đề
lặp:
    in menu chính
    đọc lựa chọn
    nếu 1: xử lý menu phụ xem danh sách
    nếu 2: nhập mã, kiểm tra, append cuối
    nếu 3: nhập mã, kiểm tra, nhập vị trí, insert_at
    nếu 4: nhập vị trí, remove_at
    nếu 5: thoát
    ngược lại: in "Lựa chọn không hợp lệ."
```

## 4. Sơ đồ con trỏ

### Chèn vị trí 1
```
new.next = head
head = new
nếu tail is None: tail = new
```

### Chèn giữa vị trí k
```
prev = node thứ k-1
new.next = prev.next
prev.next = new
```

### Chèn vị trí n+1
```
tail.next = new
tail = new
```

### Hủy vị trí n
```
prev = node thứ n-1
prev.next = None
tail = prev
```

### Hủy vị trí 1
```
head = head.next
nếu head is None: tail = None
```

## 5. Độ phức tạp

- `append`: O(1) nếu có `tail`.
- `get(k)`: O(k) ≤ O(n).
- `insert_at(k)`: O(k); vị trí 1 là O(1); vị trí n+1 là O(1) nếu dùng `tail`.
- `remove_at(k)`: O(k); hủy đầu O(1); hủy cuối O(n) vì cần node trước.
- `page(start, 3)`: O(start + 3) ≤ O(n).
- So với `list` Python: chèn/xóa đầu bằng linked list chỉ đổi con trỏ O(1), còn `list.insert(0, x)` / `list.pop(0)` phải dời O(n) phần tử.
```

---

## 2. `dat_coc.py`

```python
# dat_coc.py
# Giữ nguyên Node và to_text nếu skeleton đã có.
# Toàn bộ hàm nghiệp vụ không gọi input()/print().

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def to_text(head):
    """Trả về chuỗi dạng: A -> B -> ... -> None"""
    parts = []
    cur = head
    while cur is not None:
        parts.append(str(cur.data))
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)


class PreorderList:
    def __init__(self):
        self.head = None
        self.tail = None

    def is_empty(self):
        return self.head is None

    def size(self):
        """Đếm số node."""
        count = 0
        cur = self.head
        while cur is not None:
            count += 1
            cur = cur.next
        return count

    def contains(self, ma_kh):
        """Kiểm tra mã khách đã tồn tại chưa."""
        cur = self.head
        while cur is not None:
            if cur.data == ma_kh:
                return True
            cur = cur.next
        return False

    def append(self, ma_kh):
        """Thêm khách vào cuối danh sách."""
        node = Node(ma_kh)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def get(self, vi_tri):
        """Lấy dữ liệu node tại vị trí đếm từ 1. Trả None nếu sai."""
        if vi_tri < 1:
            return None

        cur = self.head
        idx = 1
        while cur is not None and idx < vi_tri:
            cur = cur.next
            idx += 1

        if cur is None:
            return None
        return cur.data

    def insert_at(self, vi_tri, ma_kh):
        """
        Chèn mã khách vào vị trí vi_tri (1..n+1).
        Trả True nếu chèn thành công, False nếu vị trí sai.
        """
        n = self.size()
        if vi_tri < 1 or vi_tri > n + 1:
            return False

        node = Node(ma_kh)

        # Bẫy 2: chèn đầu / danh sách rỗng
        if vi_tri == 1:
            node.next = self.head
            self.head = node
            if self.tail is None:
                self.tail = node
            return True

        # Bẫy 1: chèn cuối
        if vi_tri == n + 1:
            self.tail.next = node
            self.tail = node
            return True

        # Chèn giữa
        prev = self.head
        for _ in range(1, vi_tri - 1):
            prev = prev.next

        node.next = prev.next
        prev.next = node
        return True

    def remove_at(self, vi_tri):
        """
        Hủy node tại vị trí vi_tri (1..n).
        Trả về mã khách vừa hủy, hoặc None nếu vị trí sai / danh sách rỗng.
        """
        n = self.size()
        if vi_tri < 1 or vi_tri > n:
            return None

        # Hủy đầu
        if vi_tri == 1:
            removed = self.head
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return removed.data

        # Hủy giữa hoặc cuối
        prev = self.head
        for _ in range(1, vi_tri - 1):
            prev = prev.next

        removed = prev.next
        prev.next = removed.next

        # Bẫy 1: hủy cuối phải cập nhật tail
        if removed is self.tail:
            self.tail = prev

        return removed.data

    def page(self, start, page_size=3):
        """
        Trả về list các tuple (vị_trí, mã_khách) trong một trang.
        Chỉ dùng list cho kết quả trả về, không dùng list để lưu danh sách.
        """
        if start < 1:
            return []

        cur = self.head
        idx = 1
        while cur is not None and idx < start:
            cur = cur.next
            idx += 1

        result = []
        while cur is not None and len(result) < page_size:
            result.append((idx, cur.data))
            cur = cur.next
            idx += 1

        return result


def make_list():
    """Tạo danh sách mẫu KH101 -> KH105."""
    ds = PreorderList()
    for i in range(101, 106):
        ds.append(f"KH{i}")
    return ds
```

---

## 3. `main.py`

```python
# main.py
import re

from dat_coc import make_list, to_text

MAU_KHACH = re.compile(r"^KH\d{3}$")

MSG_CHON_SAI = "Lựa chọn không hợp lệ."
MSG_MA_SAI = "Mã khách không hợp lệ."
MSG_MA_TRUNG = "Mã khách đã tồn tại."
MSG_DANH_SACH_TRONG = "Danh sách trống."


def in_menu_chinh():
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def msg_vi_tri(max_pos):
    return f"Vị trí không hợp lệ (1-{max_pos})."


def nhap_va_kiem_tra_ma(ds):
    """
    Nhập mã khách, chuẩn hóa chữ hoa.
    Trả về mã nếu hợp lệ và chưa trùng; ngược lại trả None.
    Hàm này chỉ dùng trong main nên được phép input/print.
    """
    ma = input("Mã khách: ").strip().upper()

    if not MAU_KHACH.fullmatch(ma):
        print(MSG_MA_SAI)
        return None

    if ds.contains(ma):
        print(MSG_MA_TRUNG)
        return None

    return ma


def xu_ly_xem_danh_sach(ds):
    print("1. Toàn bộ  2. Một trang 3 khách")
    cach_xem = input("Chọn cách xem: ").strip()

    if cach_xem == "1":
        print(to_text(ds.head))
        print(f"Tổng: {ds.size()} khách")
        return

    if cach_xem == "2":
        raw = input("Từ vị trí: ").strip()
        try:
            start = int(raw)
        except ValueError:
            print(msg_vi_tri(ds.size()))
            return

        if start < 1 or start > ds.size():
            print(msg_vi_tri(ds.size()))
            return

        for vi_tri, ma in ds.page(start, 3):
            print(f"{vi_tri}. {ma}")
        return

    print(MSG_CHON_SAI)


def xu_ly_dat_coc(ds):
    ma = nhap_va_kiem_tra_ma(ds)
    if ma is None:
        return

    vi_tri = ds.size() + 1
    ds.append(ma)
    print(f"Đã nhận cọc của {ma}, vị trí {vi_tri}.")


def xu_ly_chen_uu_tien(ds):
    ma = nhap_va_kiem_tra_ma(ds)
    if ma is None:
        return

    raw = input("Vị trí: ").strip()
    try:
        vi_tri = int(raw)
    except ValueError:
        print(msg_vi_tri(ds.size() + 1))
        return

    if vi_tri < 1 or vi_tri > ds.size() + 1:
        print(msg_vi_tri(ds.size() + 1))
        return

    ds.insert_at(vi_tri, ma)
    print(f"Đã chèn {ma} vào vị trí {vi_tri}.")


def xu_ly_huy_suat(ds):
    if ds.is_empty():
        print(MSG_DANH_SACH_TRONG)
        return

    raw = input("Vị trí: ").strip()
    try:
        vi_tri = int(raw)
    except ValueError:
        print(msg_vi_tri(ds.size()))
        return

    if vi_tri < 1 or vi_tri > ds.size():
        print(msg_vi_tri(ds.size()))
        return

    ma = ds.remove_at(vi_tri)
    print(f"Đã hủy suất của {ma} tại vị trí {vi_tri}.")


def main():
    ds = make_list()

    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")

    while True:
        in_menu_chinh()
        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            xu_ly_xem_danh_sach(ds)
        elif lua_chon == "2":
            xu_ly_dat_coc(ds)
        elif lua_chon == "3":
            xu_ly_chen_uu_tien(ds)
        elif lua_chon == "4":
            xu_ly_huy_suat(ds)
        elif lua_chon == "5":
            break
        else:
            print(MSG_CHON_SAI)

        print()


if __name__ == "__main__":
    main()
```

---
