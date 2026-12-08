# Các chặng và điểm tự kiểm · Ngày 8

Mỗi chặng có một điểm kiểm tra. Chưa qua điểm kiểm tra thì gọi giảng viên trước khi sang chặng sau; hết giờ thì vẫn chữa theo đáp án.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| 0:10–0:30 | Chu trình 1 · EU AI Act | `ngay-08/bac-eu.csv`: E1–E6 có bậc và căn cứ | `python3 scripts/kiem_bac_eu.py` không còn `✗`, không còn `!` về căn cứ |
| 0:30–0:50 | Chu trình 2 · Luật AI Việt Nam | `ngay-08/so-sanh.csv`: S1–S3 theo hai luật, kèm mã nghĩa vụ | `python3 scripts/kiem_so_sanh.py` không còn `✗`; mỗi `!` về nghĩa vụ tối thiểu đã được nhóm xem |
| 0:50–1:10 | Chu trình 3 · NIST AI RMF | `ngay-08/nist.csv`: N1–N8 có chức năng và lý do | `python3 scripts/kiem_nist.py` in đủ bốn chức năng |
| 1:20–1:28 | Lab 8 · Bước 1 · Vai | Cột `vai_caseco` cho U01–U10 | Nhóm nói được vì sao CaseCo là bên triển khai với FaceCheck và Robotaxi |
| 1:28–1:38 | Lab 8 · Bước 2 · Bậc EU | `bac_eu`, `can_cu_eu` | Không còn `!` “thẻ chỉ dùng ở Việt Nam” hay “căn cứ chưa nhắc điều luật” |
| 1:38–1:48 | Lab 8 · Bước 3 · Mức Việt Nam | `muc_vn`, `can_cu_vn` | Mọi dòng `CAO` dẫn QĐ 33/2026 và lĩnh vực |
| 1:48–1:58 | Lab 8 · Bước 4 · Nghĩa vụ | `nghia_vu_eu`, `nghia_vu_vn`, `quyet_dinh` | `python3 scripts/kiem_ma_tran.py` không còn `✗`; đọc mục “Hai luật xếp rất khác nhau” |
| 1:58–2:06 | Lab 8 · Bước 5 · Ca biên | `ngay-08/tranh-luan.md` | Mỗi ca có lập luận hai phía, kết luận và câu hỏi cho Pháp chế |
| 2:06–2:10 | Lab 8 · Bước 6 · Ghi chép | `ngay-08/lab-8.md` | `python3 -m labkit` in `Sẵn sàng nộp` |
| 2:10–2:45 | Capstone | `capstone/khung-ai/xep-loai-rui-ro.csv` cho mọi hệ thống AI; mục “Tuân thủ pháp luật về AI” trong Charter | `python3 -m labkit --capstone` |
