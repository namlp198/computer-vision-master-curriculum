# M01 — Mã nguồn

| Thư mục | Nội dung |
|---|---|
| `lab-01-01/` … `lab-01-05/` | Mã nền Python (bạn điền vào) và test |
| `reference/` | Lời giải tham khảo; chỉ xem sau khi đã tự làm |
| `cpp/` | Phần C++: `include/` là mã nền, `reference/` là lời giải, test bằng GoogleTest |
| `conftest.py` | Chọn mã được test |

Các lab cộng dồn thành một thư viện: `se3` dùng `rotation`, `camera` dùng `se3`.

## Python

Chạy từ thư mục gốc repo.

```bash
python -m pytest                       # test mã của bạn
CVM_REFERENCE=1 python -m pytest       # test lời giải (PowerShell: $env:CVM_REFERENCE=1)
python tools/check_labs.py             # lời giải đạt và mã nền chưa đạt
```

## C++

```bash
cmake -S 01-math/implementations/cpp -B build/m01            # thêm -DCVM_REFERENCE=ON để test lời giải
cmake --build build/m01
ctest --test-dir build/m01
```

Với generator nhiều cấu hình (Visual Studio), thêm `--config Release` khi build và `-C Release` khi chạy ctest.
