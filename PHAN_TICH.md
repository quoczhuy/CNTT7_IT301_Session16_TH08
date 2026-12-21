# Phân tích và thiết kế: tài xế gần nhất Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tìm k tài xế gần nhất | Lựa chọn `"1"` (`str`), Số tài xế `k_text` (`str`, `"1"`..`min(10, len)`) | `Giải pháp <1\|2>: <mã1> (<d1> m), ...` (gần trước, cùng khoảng cách theo mã) | - **Bẫy 1**: `AH202` đứng trước `AH204` khi cùng `650 m`<br>- **Bẫy 2 (`0`, `> min(10, len)`, chữ)**: `Lỗi: Số tài xế phải từ 1 đến <m>`<br>- **Bẫy 3**: giữ nguyên `drivers`<br>- **Bẫy 4 (`50.000` tài xế, `k=5`)**: giải pháp 2 chạy trong `~3,8 ms` (< 1 giây) |
| 2. Thêm tài xế đang rảnh | Lựa chọn `"2"` (`str`), Mã tài xế (`str`, `AH` + 3 chữ số), Khoảng cách (`str`, `0`–`20000`) | Chuẩn hóa mã in hoa, thêm `[mã, mét]` vào `drivers`, in:<br>`Đã thêm <MÃ>` | **Bẫy 5**:<br>- Sai dạng mã: `Lỗi: Mã tài xế phải có dạng AH và 3 chữ số`<br>- Trùng mã: `Lỗi: Tài xế đã có: <MÃ>`<br>- Sai khoảng cách: `Lỗi: Khoảng cách phải là số nguyên từ 0 đến 20000` |
| 3. Chọn giải pháp | Lựa chọn `"3"` (`str`), Giải pháp `"1"` hoặc `"2"` (`str`) | `Đang dùng giải pháp <1\|2>` | **Bẫy 5 (menu phụ sai)**: `Lỗi: Giải pháp phải là 1 hoặc 2` |
| 4. Đo so sánh hai giải pháp | Lựa chọn `"4"` (`str`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` cho `n = 1000, 2000, 4000`, `k = 5` | Dùng danh sách giả lập độc lập (`random.Random(8)`) |
| 5. Thoát | Lựa chọn `"5"` (`str`) | In `Tạm biệt!` và kết thúc | **Bẫy 5 (menu chính sai)**: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
1. Khởi tạo drivers <- make_drivers(), solution <- "2"
2. LẶP VÔ HẠN:
   a. In menu chính (show_menu)
   b. Đọc choice <- input("Chọn chức năng (1-5): ").strip()
   c. NẾU choice == "1": đọc k_text -> gọi nearest_v1/v2(drivers, k_text); lỗi -> "Lỗi: <error>"
      NGƯỢC LẠI NẾU choice == "2": đọc mã, khoảng cách -> add_driver(drivers, ...); lỗi -> "Lỗi: <error>"
      NGƯỢC LẠI NẾU choice == "3": đọc sub -> nếu "1" hoặc "2" thì cập nhật solution, ngược lại "Lỗi: Giải pháp phải là 1 hoặc 2"
      NGƯỢC LẠI NẾU choice == "4": gọi benchmark() và in bảng
      NGƯỢC LẠI NẾU choice == "5": in "Tạm biệt!" và THOÁT
      NGƯỢC LẠI: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Hai giải pháp: ý tưởng, hình, mã giả

### Giải pháp 1 (`nearest_v1`)

- **Ý tưởng:** Tạo bản sao `arr = [d[:] for d in drivers]`, sắp xếp toàn bộ `arr` tăng dần theo cặp `(khoảng cách, mã)` bằng **Selection Sort**, rồi trả về `arr[:k]`.
- **Hình danh sách làm việc với 6 tài xế mẫu và `k = 3`** (`[AH201(1800), AH202(650), AH203(3200), AH204(650), AH205(120), AH206(940)]`):
  - Bước `i=0`: đưa `AH205(120)` lên đầu → `[AH205(120), AH202(650), AH203(3200), AH204(650), AH201(1800), AH206(940)]`
  - Bước `i=1`: `AH202(650)` nhỏ nhất đoạn sau (vì `AH202 < AH204`) → giữ nguyên ở `1`
  - Bước `i=2`: đưa `AH204(650)` lên vị trí `2`
  - Bước `i=3`: đưa `AH206(940)` lên vị trí `3`
  - Bước `i=4`: đưa `AH201(1800)` lên vị trí `4` → lấy 3 phần tử đầu: `[AH205(120), AH202(650), AH204(650)]`.
- **Mã giả:**
  ```text
  HÀM nearest_v1(drivers, k_text):
      k <- check_k(drivers, k_text)
      arr <- bản sao drivers
      Sắp xếp toàn bộ arr tăng dần theo (distance, code) bằng Selection Sort
      TRẢ VỀ arr[:k]
  ```

### Giải pháp 2 (`nearest_v2`)

- **Ý tưởng:** Không sắp xếp cả danh sách mà chỉ duy trì một danh sách `best` chứa tối đa `k` tài xế gần nhất (luôn xếp tăng dần theo `(distance, code)`). Duyệt `drivers` một lượt: chỉ khi `len(best) < k` hoặc tài xế đang xét nhỏ hơn phần tử cuối `best[-1]`, ta mới chèn vào đúng vị trí trong `best` và bỏ phần tử cuối nếu vượt `k`.
- **Hình `best` sau mỗi bước với 6 tài xế mẫu và `k = 3`:**
  - Xét `AH201(1800)`: `best = [AH201(1800)]`
  - Xét `AH202(650)`: `best = [AH202(650), AH201(1800)]`
  - Xét `AH203(3200)`: `best = [AH202(650), AH201(1800), AH203(3200)]`
  - Xét `AH204(650)`: nhỏ hơn `best[-1]` (`3200`), chèn sau `AH202` và bỏ `3200` → `best = [AH202(650), AH204(650), AH201(1800)]`
  - Xét `AH205(120)`: nhỏ hơn `1800`, chèn đầu và bỏ `1800` → `best = [AH205(120), AH202(650), AH204(650)]`
  - Xét `AH206(940)`: `940 > 650` (`best[-1]`) → bỏ qua ngay → kết quả `[AH205(120), AH202(650), AH204(650)]`.
- **Mã giả:**
  ```text
  HÀM nearest_v2(drivers, k_text):
      k <- check_k(drivers, k_text)
      best <- []
      VỚI MỖI driver TRONG drivers:
          NẾU len(best) < k HOẶC key(driver) < key(best[-1]):
              chèn driver vào đúng vị trí tăng dần trong best
              NẾU len(best) > k: bỏ phần tử cuối của best
      TRẢ VỀ best
  ```

## 4. Số phép so sánh theo n và k

- **Giải pháp 1 (Selection Sort toàn bộ):** Luôn thực hiện $\frac{n(n - 1)}{2}$ phép so sánh (không phụ thuộc `k`), tức **$O(n^2)$**.
- **Giải pháp 2 (Top-`k`):** Mỗi trong `n` tài xế chỉ cần `1` phép so sánh với `best[-1]` (khi bị loại) hoặc tối đa `k` phép so sánh để chèn vào `best` (khi lọt top `k`). Tổng số phép so sánh nằm trong khoảng **`n` đến `n * k`** ($O(n \cdot k)$, với $k \le 10$ là hằng số nên thực tế gần **$O(n)$**).

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 (`nearest_v1`) | Giải pháp 2 (`nearest_v2`) |
|---|---|---|
| Tốc độ (Big-O, số đo) | $O(n^2)$ (`29.3 -> 118.1 -> 512.7 ms`, tăng ~4 lần khi `n` gấp đôi) | $O(n \cdot k)$ (`0.1 -> 0.2 -> 0.3 ms`; `50.000` tài xế, `k=5` chỉ mất `3.8 ms`) |
| Bộ nhớ phụ | $O(n)$ (chép toàn bộ `drivers`) | $O(k)$ (chỉ giữ tối đa `k` phần tử trong `best`) |
| Độ dễ đọc | Dễ đọc (Selection Sort chuẩn) | Gọn, dễ hiểu |
| Dễ bảo trì | Dễ sửa | Dễ bảo trì, không dùng `sort()`/`sorted()` |
| Phù hợp bối cảnh | Không phù hợp: `50.000` tài xế sẽ mất hàng chục giây | Rất phù hợp: `50.000` tài xế chỉ mất `3.8 ms` (< 1 giây) |

Phiên bản Python, máy đo: `Python 3.14.6`, `Apple M3 Pro`, `macOS 26.7.3`.

| n | giải pháp 1 (ms) | giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 29.3 | 0.1 |
| 2.000 | 118.1 | 0.2 |
| 4.000 | 512.7 | 0.3 |

## 6. Lựa chọn

- **Chọn Giải pháp 2 (`nearest_v2`)** vì với $k \le 10$ rất nhỏ so với $n$, tốc độ đạt $O(n \cdot k) \approx O(n)$ (`3.8 ms` cho `50.000` tài xế) và chỉ tốn $O(k)$ bộ nhớ phụ.
- **Khi nào giải pháp kia (hoặc sắp xếp $O(n \log n)$) hợp hơn?** Khi **`k` lớn gần bằng `n`** ($k \approx n$). Lúc đó độ phức tạp $O(n \cdot k)$ của Giải pháp 2 trở thành $O(n^2)$ ngang với Selection Sort (thậm chí chậm hơn do `insert` trên list), nên sắp xếp toàn bộ bằng thuật toán $O(n \log n)$ (như Merge Sort / Timsort) sẽ nhanh hơn.
