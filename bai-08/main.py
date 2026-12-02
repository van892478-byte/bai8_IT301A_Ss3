from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

DS_CO = (1000, 2000, 4000)


def show_menu():
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    if not vouchers:
        print("Lô voucher đang trống.")
        return

    print("1. Toàn bộ  2. k voucher gần nhất")
    lua_chon = input("Chọn cách xem: ").strip()

    match lua_chon:
        case "1":
            chi_so = 0
            while chi_so < len(vouchers):
                print(f"{chi_so + 1}. {vouchers[chi_so][0]} | {vouchers[chi_so][1]}k")
                chi_so += 1
            print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
        case "2":
            so_nhap = input("Số voucher: ").strip()
            if not so_nhap.isdigit() or int(so_nhap) <= 0:
                print("Lỗi: Số voucher phải là số nguyên dương")
                return
            so_luong = int(so_nhap)
            chi_so = len(vouchers) - 1
            dem = 0
            while chi_so >= 0 and dem < so_luong:
                print(f"{dem + 1}. {vouchers[chi_so][0]} | {vouchers[chi_so][1]}k")
                chi_so -= 1
                dem += 1
        case _:
            print("Lựa chọn không hợp lệ.")


def duplicate_menu(vouchers):
    print("1. Giải pháp 1  2. Giải pháp 2")
    lua_chon = input("Chọn giải pháp: ").strip()

    match lua_chon:
        case "1":
            ds_trung = find_duplicates_v1(vouchers)
        case "2":
            ds_trung = find_duplicates_v2(vouchers)
        case _:
            print("Lựa chọn không hợp lệ.")
            return

    if not ds_trung:
        print("Không có mã trùng.")
    else:
        muc_in = []
        chi_so = 0
        while chi_so < len(ds_trung):
            ma, so_lan = ds_trung[chi_so]
            muc_in.append(f"{ma} ({so_lan} lần)")
            chi_so += 1
        print(f"Mã trùng: {', '.join(muc_in)}")


def benchmark_menu():
    ds_ket_qua = benchmark(DS_CO)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    tg1_truoc = None
    tg2_truoc = None
    chi_so = 0
    while chi_so < len(ds_ket_qua):
        kich_co, tg_1, tg_2 = ds_ket_qua[chi_so]
        if tg1_truoc is None:
            cot_1 = f"{tg_1:.1f}"
            cot_2 = f"{tg_2:.1f}"
        else:
            ti_le_1 = tg_1 / tg1_truoc if tg1_truoc > 0 else 0.0
            ti_le_2 = tg_2 / tg2_truoc if tg2_truoc > 0 else 0.0
            cot_1 = f"{tg_1:.1f} (x{ti_le_1:.1f})"
            cot_2 = f"{tg_2:.1f} (x{ti_le_2:.1f})"
        print(f"{kich_co} | {cot_1} | {cot_2}")
        tg1_truoc = tg_1
        tg2_truoc = tg_2
        chi_so += 1


def main():
    lo_voucher = make_vouchers()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()
        match lua_chon:
            case "1":
                view_menu(lo_voucher)
            case "2":
                ma_nhap = input("Mã voucher: ")
                gia_nhap = input("Giá trị (nghìn đồng): ")
                try:
                    voucher = issue(lo_voucher, ma_nhap, gia_nhap)
                    print(f"Đã phát {voucher[0]} trị giá {voucher[1]}k. Lô có {len(lo_voucher)} voucher.")
                except ValueError as loi:
                    print(f"Lỗi: {loi}")
            case "3":
                duplicate_menu(lo_voucher)
            case "4":
                benchmark_menu()
            case "5":
                print("Đã khóa lô voucher. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
