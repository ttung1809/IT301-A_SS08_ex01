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