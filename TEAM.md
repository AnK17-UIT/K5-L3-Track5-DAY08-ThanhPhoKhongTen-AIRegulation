# TEAM · Track 5 · Day 08

- **Tên nhóm**
- **Lớp**
- **Nhóm đọc chéo ma trận nghĩa vụ của chúng tôi**

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 8 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | @AnK17-UIT | | | EU · U01–U03 · rà căn cứ EU của capstone |
| 2 | @Jay-Gabriel | | | Hai luật · U04–U06 · bảng xếp loại capstone |
| 3 | @thbao4545 | | | NIST · U07–U09 · ghi chép Lab 8 · danh mục AI |
| 4 | @NguyenQuangDunghe161764 | | | Hai ca biên · U10 · ghép ma trận · Charter và kiểm tra cuối |

## Cách bắt đầu

TV1–TV4 tương ứng với số thứ tự trong bảng thành viên. Từ thư mục repo, mỗi người chạy `git switch main`, `git pull --ff-only origin main` rồi `python3 check_setup.py`. Các mốc dưới đây tính từ đầu buổi.

| Người | Việc có thể bắt đầu ngay | Bàn giao cho nhóm |
|---|---|---|
| TV1 | Làm E1–E6 trong `ngay-08/bac-eu.csv`, kiểm bằng `python3 scripts/kiem_bac_eu.py`. Đọc thẻ U01–U03. | Gửi TV4 giả định và căn cứ của U02 để đối chiếu ca biên. Cuối buổi rà căn cứ EU trong bảng của TV2. |
| TV2 | Làm S1–S3 trong `ngay-08/so-sanh.csv`, kiểm bằng `python3 scripts/kiem_so_sanh.py`. Đọc thẻ U04–U06. | Gửi TV4 lập luận về U06. Với capstone, dùng mã hệ thống TV3 xác nhận để hoàn thiện `capstone/khung-ai/xep-loai-rui-ro.csv`; ghi chức danh nghiệp vụ chịu trách nhiệm cho từng hệ thống. |
| TV3 | Làm N1–N8 trong `ngay-08/nist.csv`, kiểm bằng `python3 scripts/kiem_nist.py`. Đối chiếu danh mục Day 7 với `capstone/khung-ai/danh-muc-ai.csv`; gửi danh sách mã cho TV2 sớm. | Hoàn thiện U07–U09. Sau khi ghép, dùng ví dụ từ ma trận để trả lời ba câu và ghi câu hỏi cho Ngày 9 trong `ngay-08/lab-8.md`. |
| TV4 | Đọc U02, U06 và soạn hai phía trong `ngay-08/tranh-luan.md` trong khi ba bạn làm CSV. Phụ trách U10. | Đối chiếu với TV1, TV2 để chốt giả định, kết luận và câu hỏi Pháp chế cho từng ca. Ghép ma trận, điều phối đọc chéo; viết mục “Tuân thủ pháp luật về AI” trong `capstone/van-hanh/charter-v0.md`. |

**Ghép ma trận lúc 1:20–1:58.** Mỗi người điền đủ các cột cho các mã U mình nhận trên bản cục bộ của `ngay-08/ma-tran.csv`. Gửi riêng các dòng đó cho TV4 qua chat nhóm, giữ nguyên thứ tự cột và cách trích dẫn CSV. Chỉ TV4 commit file ma trận. TV4 kiểm đủ U01–U10, chạy `python3 scripts/kiem_ma_tran.py`, chuyển cảnh báo cho đúng người sửa và gửi kết quả cho TV3. TV1 và TV2 rà chéo phần nghĩa vụ theo vai.

**Chốt Lab 8 trước 2:10.** Mỗi người commit theo tên file mình phụ trách, chạy `git pull --rebase --autostash origin main` rồi `git push origin main`. Nếu push bị từ chối vì bạn khác vừa đẩy, lặp lại pull và push. TV4 lấy đủ bài, chạy `python3 -m labkit` và đẩy cả `ket-qua/ma-tran-nghia-vu.md`. Mỗi người gửi một việc đã làm và một điều học được để TV4 ghi vào mục INDIVIDUAL dưới tên GitHub tương ứng.

**Capstone lúc 2:10–2:45.** TV3 chốt danh mục, TV2 chốt bảng xếp loại sau khi TV1 rà căn cứ, TV4 đối chiếu Charter với bảng cuối. TV4 chạy `python3 -m labkit --capstone` trên main đã ghép và đẩy bản cuối trước 23:59 giờ Việt Nam. Mỗi người nộp link fork trên LMS.

## Vai trong ba chu trình và Lab 8

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to thẻ tình huống, đối chiếu tóm tắt luật, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-08/lab-8.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · EU AI Act | TV1 | TV2 | TV3 |
| Chu trình 2 · Luật AI Việt Nam | TV2 | TV3 | TV4 |
| Chu trình 3 · NIST AI RMF | TV3 | TV4 | TV1 |
| Lab 8 | TV4 | TV1 | TV2 |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @ten-github

- Việc đã làm:
- Điều học được:
