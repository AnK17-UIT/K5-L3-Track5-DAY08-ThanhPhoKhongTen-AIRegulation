# Khung quản trị AI của CaseCo

Phần thứ hai của capstone, nộp ở **Checkpoint 2 (Ngày 10)**. Thư mục này lớn dần qua các ngày:

| Ngày | Thêm vào thư mục này |
|---|---|
| 7 | `danh-muc-ai.csv`: danh mục hệ thống AI, ai bị ảnh hưởng, ai chịu trách nhiệm |
| 8 | `xep-loai-rui-ro.csv`: mức rủi ro theo EU AI Act và Luật 134/2025, nghĩa vụ chính, người chịu trách nhiệm tuân thủ, hạn |
| 9 | Đánh giá tác động cho hệ thống rủi ro cao nhất |
| 10 | Kiểm định công bằng, ghép thành Khung quản trị AI hoàn chỉnh |

## Trước khi làm Ngày 8
`danh-muc-ai.csv` trong repo này là **bản tham khảo của lớp** (đáp án Ngày 7). Nếu nhóm đã có danh mục riêng ở fork Ngày 7,
chép đè bằng bản của nhóm, rồi thêm dòng tương ứng vào `xep-loai-rui-ro.csv` cho mọi hệ thống có `la_ai = CO`.

## Cách điền `xep-loai-rui-ro.csv`
- Giả định thị trường: CaseCo hoạt động ở Việt Nam và **chuẩn bị mở dịch vụ ở Ba Lan**. Hệ thống chỉ dùng ở Việt Nam thì `bac_eu = NGOAI_PHAM_VI`.
- `bac_eu`: `CAM`, `CAO`, `MINH_BACH`, `TOI_THIEU`, `NGOAI_PHAM_VI`. `muc_vn`: `CAO`, `TRUNG_BINH`, `THAP`, `CAM`.
- `can_cu`: điều, phụ lục hoặc dòng danh mục cho cả hai luật.
- `nghia_vu_chinh`: 1–5 mã quan trọng nhất trong `du-lieu/nghia-vu.csv`, cách nhau bằng `;`. Bắt buộc với hệ thống rủi ro cao.
- `owner_tuan_thu`: chức danh nghiệp vụ chịu trách nhiệm hoàn thành nghĩa vụ; không phải IT.
- `han`: tháng hoàn thành, dạng `2027-09`.
