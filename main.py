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