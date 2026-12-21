"""Tìm k tài xế gần nhất cho một đơn giao hàng Ahamove: hai giải pháp cùng kết quả, đo so sánh."""
import random
import timeit


def make_drivers():
    """Có sẵn. Dữ liệu mẫu: list [mã tài xế, khoảng cách tới điểm lấy hàng (mét)]."""
    return [["AH201", 1800], ["AH202", 650], ["AH203", 3200], ["AH204", 650], ["AH205", 120], ["AH206", 940]]


def add_driver(drivers, code, distance_text):
    """Thêm tài xế đang rảnh; mã AH + 3 chữ số, không trùng; khoảng cách nguyên 0 đến 20000; trả mã."""
    clean_code = code.strip().upper()
    valid_code = (
        len(clean_code) == 5
        and clean_code.startswith("AH")
        and all("0" <= ch <= "9" for ch in clean_code[2:])
    )
    if not valid_code:
        raise ValueError("Mã tài xế phải có dạng AH và 3 chữ số")

    for driver in drivers:
        if driver[0] == clean_code:
            raise ValueError(f"Tài xế đã có: {clean_code}")

    dist_clean = distance_text.strip()
    if not dist_clean or not all("0" <= ch <= "9" for ch in dist_clean) or int(dist_clean) > 20000:
        raise ValueError("Khoảng cách phải là số nguyên từ 0 đến 20000")

    drivers.append([clean_code, int(dist_clean)])
    return clean_code


def check_k(drivers, k_text):
    """Có sẵn. k là số nguyên từ 1 đến min(10, số tài xế); trả k."""
    m = min(10, len(drivers))
    t = k_text.strip()
    if not t.isdigit() or not 1 <= int(t) <= m:
        raise ValueError("Số tài xế phải từ 1 đến %d" % m)
    return int(t)


def nearest_v1(drivers, k_text):
    """Giải pháp 1: k tài xế gần nhất [mã, mét], gần trước, cùng khoảng cách theo mã; không sửa drivers."""
    k = check_k(drivers, k_text)
    arr = [d[:] for d in drivers]
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if (arr[j][1], arr[j][0]) < (arr[min_idx][1], arr[min_idx][0]):
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr[:k]


def nearest_v2(drivers, k_text):
    """Giải pháp 2: cùng kết quả với giải pháp 1; không xếp cả danh sách."""
    k = check_k(drivers, k_text)
    best = []
    for driver in drivers:
        key = (driver[1], driver[0])
        if len(best) < k or key < (best[-1][1], best[-1][0]):
            pos = len(best)
            while pos > 0 and key < (best[pos - 1][1], best[pos - 1][0]):
                pos -= 1
            best.insert(pos, driver[:])
            if len(best) > k:
                best.pop()
    return best


def benchmark(sizes=(1000, 2000, 4000), k="5"):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2) trên n tài xế ngẫu nhiên (hạt giống 8)."""
    results = []
    for size in sizes:
        rng = random.Random(8)
        drivers = [[f"AH{j:03d}", rng.randint(0, 20000)] for j in range(size)]
        ms_v1 = timeit.timeit(lambda: nearest_v1(drivers, k), number=1) * 1000
        ms_v2 = timeit.timeit(lambda: nearest_v2(drivers, k), number=1) * 1000
        results.append((size, ms_v1, ms_v2))
    return results
