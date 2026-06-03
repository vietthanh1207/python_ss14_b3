danh_sach_hoc_vien = [
    {
        "ma_hoc_vien": "RA001",
        "ten": "Nguyễn Văn A",
        "diem_toan": 8.5,
        "diem_anh": 7.0
    },
    {
        "ma_hoc_vien": "RA002",
        "ten": "Trần Thị B",
        "diem_toan": 9.0,
        "diem_anh": 9.5
    }
]


def hien_thi_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi")
    print("4. Đánh giá học lực")
    print("5. Thoát")


def kiem_tra_diem(diem):
    try:
        diem = float(diem)

        if 0 <= diem <= 10:
            return True

        return False

    except:
        return False


def nhap_diem(thong_bao):
    while True:
        diem = input(thong_bao)

        if kiem_tra_diem(diem):
            return float(diem)

        print("Điểm không hợp lệ, phải là số từ 0 đến 10")


def tim_hoc_vien_theo_ma(danh_sach, ma):
    for vi_tri in range(len(danh_sach)):
        if danh_sach[vi_tri]["ma_hoc_vien"] == ma:
            return vi_tri

    return -1


def hien_thi_danh_sach(danh_sach):
    if len(danh_sach) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    for hoc_vien in danh_sach:
        print(
            f"Mã: {hoc_vien['ma_hoc_vien']} | "
            f"Tên: {hoc_vien['ten']} | "
            f"Toán: {hoc_vien['diem_toan']} | "
            f"Anh: {hoc_vien['diem_anh']}"
        )


def them_hoc_vien(danh_sach):
    ma = input("Nhập mã học viên: ").strip().upper()

    if tim_hoc_vien_theo_ma(danh_sach, ma) != -1:
        print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        return

    while True:
        ten = input("Nhập tên học viên: ").strip()

        if ten != "":
            ten = ten.title()
            break

        print("Tên học viên không được để trống!")

    diem_toan = nhap_diem("Nhập điểm Toán: ")
    diem_anh = nhap_diem("Nhập điểm Anh: ")

    hoc_vien_moi = {
        "ma_hoc_vien": ma,
        "ten": ten,
        "diem_toan": diem_toan,
        "diem_anh": diem_anh
    }

    danh_sach.append(hoc_vien_moi)

    print("Thêm học viên thành công!")


def cap_nhat_diem(danh_sach):
    ma = input("Nhập mã học viên cần cập nhật: ").strip().upper()

    vi_tri = tim_hoc_vien_theo_ma(danh_sach, ma)

    if vi_tri == -1:
        print(f"Không tìm thấy học viên mang mã {ma}!")
        return

    danh_sach[vi_tri]["diem_toan"] = nhap_diem("Nhập điểm Toán mới: ")
    danh_sach[vi_tri]["diem_anh"] = nhap_diem("Nhập điểm Anh mới: ")

    print("Cập nhật điểm thành công!")


def xep_loai(diem_trung_binh):
    if diem_trung_binh >= 8:
        return "Giỏi"
    elif diem_trung_binh >= 6.5:
        return "Khá"
    elif diem_trung_binh >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def danh_gia_hoc_luc(danh_sach):
    if len(danh_sach) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    for hoc_vien in danh_sach:
        diem_trung_binh = (
            hoc_vien["diem_toan"] +
            hoc_vien["diem_anh"]
        ) / 2

        print(
            f"Mã: {hoc_vien['ma_hoc_vien']} | "
            f"Tên: {hoc_vien['ten']} | "
            f"ĐTB: {diem_trung_binh:.2f} | "
            f"Xếp loại: {xep_loai(diem_trung_binh)}"
        )


while True:
    hien_thi_menu()

    lua_chon = input("Nhập lựa chọn: ")

    if lua_chon == "1":
        hien_thi_danh_sach(danh_sach_hoc_vien)

    elif lua_chon == "2":
        them_hoc_vien(danh_sach_hoc_vien)

    elif lua_chon == "3":
        cap_nhat_diem(danh_sach_hoc_vien)

    elif lua_chon == "4":
        danh_gia_hoc_luc(danh_sach_hoc_vien)

    elif lua_chon == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")