<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# T1 — Software Engineering & Quality

**Mục tiêu:** Xây dựng phần mềm CV có cấu trúc, kiểm thử được và có thể phát triển lâu dài — rèn **từ tháng đầu tiên**, không để đến cuối.

**Tầng:** Core · **Thời lượng:** ~120 giờ, chia theo phase

| Giai đoạn | Phase | Nội dung | Mốc bắt buộc |
|---|---|---|---|
| **T1.1** | 1 | Git workflow, cấu trúc repo, pytest, GoogleTest, CMake cơ bản, code style, pre-commit | Thư viện M01 và toolkit M02 có tests, chạy bằng một lệnh |
| **T1.2** | 2 | Chuyển notebook thành package; configuration-driven design; logging; CI (GitHub Actions/GitLab CI); Docker | SDK M05 có CI chạy test + lint trên mỗi commit |
| **T1.3** | 3–4 | Kiến trúc layered/plugin, interfaces, error handling; C++ production: RAII, ownership, thread safety, lock contention, SIMD concepts, ABI, CMake package, pybind11; model serving (preprocess/inference/postprocess, async, versioning) | C++ inference wrapper có benchmark tự động và sanitizer trong CI |
| **T1.4** | 4 | Static analysis (clang-tidy), code review checklist, tài liệu kiến trúc, release process | Capstone A có tài liệu kiến trúc và hướng dẫn build/deploy |

**Tài liệu tham khảo**
- S. Meyers – *Effective Modern C++*; C++ Core Guidelines.
- Winters, Manshreck, Wright – *Software Engineering at Google*.
