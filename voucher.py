import timeit

DU_LIEU_MAU = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
CAC_MENH_GIA = (10, 20, 50, 100)


def make_vouchers():
    return [the[:] for the in DU_LIEU_MAU]


def make_big_vouchers(n):
    return [[f"LZ{(chi_so * 7919) % (n - n // 100):06d}", 10] for chi_so in range(n)]


def issue(vouchers, code_text, value_text):
    ma = code_text.strip().upper()
    if not (len(ma) == 8 and ma.startswith("LZ") and ma.isalnum() and ma.isascii()):
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    try:
        gia_tri = int(value_text.strip())
    except ValueError:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    if gia_tri not in CAC_MENH_GIA:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    voucher_moi = [ma, gia_tri]
    vouchers.append(voucher_moi)
    return voucher_moi


def total_value(vouchers):
    tong = 0
    chi_so = 0
    while chi_so < len(vouchers):
        tong += vouchers[chi_so][1]
        chi_so += 1
    return tong


def find_duplicates_v1(vouchers):
    ds_trung = []
    da_kiem_tra = []

    chi_so_ngoai = 0
    while chi_so_ngoai < len(vouchers):
        ma = vouchers[chi_so_ngoai][0]
        if ma not in da_kiem_tra:
            da_kiem_tra.append(ma)
            dem = 0
            chi_so_trong = 0
            while chi_so_trong < len(vouchers):
                if vouchers[chi_so_trong][0] == ma:
                    dem += 1
                chi_so_trong += 1
            if dem >= 2:
                ds_trung.append((ma, dem))
        chi_so_ngoai += 1

    ds_trung.sort()
    return ds_trung


def find_duplicates_v2(vouchers):
    if not vouchers:
        return []

    ds_ma = []
    chi_so = 0
    while chi_so < len(vouchers):
        ds_ma.append(vouchers[chi_so][0])
        chi_so += 1
    ds_ma.sort()

    ds_trung = []
    ma_hien_tai = ds_ma[0]
    dem = 1
    chi_so = 1
    while chi_so < len(ds_ma):
        if ds_ma[chi_so] == ma_hien_tai:
            dem += 1
        else:
            if dem >= 2:
                ds_trung.append((ma_hien_tai, dem))
            ma_hien_tai = ds_ma[chi_so]
            dem = 1
        chi_so += 1

    if dem >= 2:
        ds_trung.append((ma_hien_tai, dem))

    return ds_trung


def benchmark(sizes, number=1):
    ket_qua = []
    chi_so = 0
    while chi_so < len(sizes):
        kich_co = sizes[chi_so]
        lo_voucher = make_big_vouchers(kich_co)
        tg_1 = timeit.timeit(lambda: find_duplicates_v1(lo_voucher), number=number) * 1000 / number
        tg_2 = timeit.timeit(lambda: find_duplicates_v2(lo_voucher), number=number) * 1000 / number
        ket_qua.append((kich_co, tg_1, tg_2))
        chi_so += 1
    return ket_qua
