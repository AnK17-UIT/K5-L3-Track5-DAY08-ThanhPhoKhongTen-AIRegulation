# Ngày 8 · Ghi chú rà soát của TV4

Bản thảo để nhóm rà và chốt nội dung trước khi cập nhật bài nộp. Người tổng hợp đề xuất là Nguyễn Quang Dũng (TV4). Các file bài nộp tiếp tục là bản làm việc của nhóm.

## Tình trạng tại commit db8883e

Đã ghép đủ U01–U10 vào `main`, gồm U07–U09 của TV3. [Báo cáo ma trận](../../ket-qua/ma-tran-nghia-vu.md) cũng đã được cập nhật. Khi chạy `python -m labkit --capstone` trên bản sao của commit này, ma trận đủ 10 thẻ và bảng capstone đủ 12 hệ thống đều qua kiểm tra hình thức. Còn hai lỗi hình thức:

- [Tranh luận](../../ngay-08/tranh-luan.md) còn tám chỗ trống cho U02 và U06.
- [Charter](../../capstone/van-hanh/charter-v0.md#tuân-thủ-pháp-luật-về-ai) còn dòng giữ chỗ Ngày 8.

## Ma trận nghĩa vụ

| Mã | Nội dung cần nhóm xác nhận |
| --- | --- |
| U04 · FaceCheck | Đã ghép dòng TV2. Xác nhận mục đích xác minh 1:1, phạm vi xử lý hình ảnh và quy trình khi xác minh thất bại. |
| U05 · MoodCam | Đã ghép dòng TV2 cho thẻ Ba Lan. Ô `can_cu_vn` ghi rõ cách xử lý tạm của TV2 cho `muc_vn`. Nhóm có thể nhờ giảng viên xác nhận quy ước này. |
| U06 · Phát hiện gian lận | Đã ghép dòng TV2. Đối chiếu các mã EU trong ma trận với căn cứ nhóm chốt và kiểm tra thời điểm con người có thể can thiệp. |
| U07 · Định giá động | Đã ghép dòng TV3. Xác nhận màn hình giá thông báo thế nào về việc tính giá tự động. |
| U08 · PayLater | Đã ghép dòng TV3. Ngân hàng cần xác nhận khoản cấp tín dụng từ 50 triệu đồng trở lên có được xử lý hay không, và quyết định cuối cùng có qua phê duyệt độc lập trước khi cấp tín dụng hoặc giải ngân hay không. |
| U09 · Robotaxi | Đã ghép dòng TV3. Kiểm tra hồ sơ thí điểm, bằng chứng đánh giá sự phù hợp của nhà cung cấp và kết quả thử dừng khẩn cấp. |
| U10 · Quảng cáo tài xế ảo | Đã ghép dòng TV4 tại `c521582`. Marketing cần xác minh nguồn hình ảnh, giọng nói và khả năng người xem nhầm lời kể là thật. |

[Thẻ tình huống](../../du-lieu/the-tinh-huong.csv) · [Danh mục mã nghĩa vụ](../../du-lieu/nghia-vu.csv) · [Ghi chú của TV2](../../ngay-08/ghi-chu-tv2.md) · [Ghi chép của TV3](../../ngay-08/lab-8.md)

### U06 · Danh sách mã TV4 đã rà

Danh sách dưới đây có 18 mã duy nhất và đã qua kiểm tra hình thức theo vai và bậc trong bản đề xuất của TV4. Đối chiếu với dòng TV2 đã ghép khi nhóm chốt căn cứ Phụ lục III điểm 4(b).

```text
EU-RM;EU-DG;EU-TD;EU-LOG;EU-TR;EU-HO;EU-ACC;EU-QMS;EU-AR;EU-CA;EU-REG;EU-PMM;EU-INC;EU-D-USE;EU-D-HO;EU-D-LOG;EU-D-WORK;EU-D-INFO
```

### U08 · Bằng chứng nghiệm thu

Kiểm thử hồ sơ dưới, đúng và trên ngưỡng 50 triệu đồng. Kiểm thử riêng trường hợp vượt hạn mức cấu hình, trường hợp hồ sơ thiếu bước phê duyệt bắt buộc, và trường hợp cán bộ tín dụng bác bỏ đề xuất của AI. Lưu kết quả xử lý, nhật ký can thiệp và quyết định cuối cùng. [Danh mục theo Quyết định 33/2026/QĐ-TTg](https://vanban.chinhphu.vn/?docid=218658&pageid=27160) · [Thông tư 53/2026/TT-NHNN](https://vanban.chinhphu.vn/?docid=219813&pageid=27160)

### U10 · Dòng CSV do TV4 chốt để nhóm rà

```csv
U10,BEN_TRIEN_KHAI,MINH_BACH,"Điều 50(4). Video quảng cáo do AI tạo có nhân vật tài xế trông như người thật và được đăng tại Ba Lan. Giả định video thuộc trường hợp deepfake, cần xác minh trước khi đăng.",TRUNG_BINH,"Điều 9, NĐ 142. Video có khả năng khiến người xem nhầm nhân vật AI với tài xế thật của CaseCo.",EU-T50-4,VN-MB,TIEP_TUC_CO_DIEU_KIEN,"Trước khi đăng, Marketing xác nhận video có mô phỏng khuôn mặt hoặc giọng nói của một tài xế có thật hay không; xác minh phạm vi áp dụng Điều 50(4); kiểm tra quyền sử dụng hình ảnh và giọng nói nếu có; gắn nhãn nội dung do AI tạo tại Việt Nam và Ba Lan; lưu video cuối cùng và bằng chứng phê duyệt."
```

## Hai ca biên và biến thể thảo luận

- **U02 · SafeScore.** Đối chiếu mục đích an toàn với cách điểm cá nhân ảnh hưởng đến thưởng và quyền truy cập tài khoản. Hỏi Pháp chế liệu quan hệ hợp đồng và việc dùng điểm có thuộc Phụ lục III điểm 4(b), và việc chấm điểm hành vi từng tài xế có cấu thành lập hồ sơ cá nhân theo Điều 6(3) hay không.
- **U06 · Phát hiện gian lận.** Thẻ gốc ghi điểm cao kích hoạt tự động khóa tài khoản và giữ tiền cuốc trong bảy ngày chờ xem xét. Ghi chú TV2 nhắc “điểm thấp” trong một lập luận. Khi viết tranh luận, dùng dữ kiện từ thẻ. Hỏi Pháp chế liệu biện pháp này có ảnh hưởng đến điều kiện làm việc theo điểm 4(b), và đánh giá thay đổi thế nào nếu người có thẩm quyền phải duyệt trước.
- **U05 · Biến thể giả định chỉ thí điểm tại Việt Nam.** Giả định hệ thống và đầu ra đều chỉ dùng tại Việt Nam. Nếu điểm chỉ dùng để đào tạo và góp ý, nhóm có thể xem xét kiểm thử sau khi xác định căn cứ xử lý hình ảnh và thông báo cho tài xế. Nếu điểm ảnh hưởng đến thưởng, nhận cuốc hoặc tài khoản, cần rà tác động và quy trình khiếu nại. Bản đề xuất hoãn dùng dữ liệu thật đến khi Pháp chế rà căn cứ thu thập và xử lý hình ảnh. U05 Ba Lan vẫn là tình huống dùng trong ma trận.

[Điều 6 EU AI Act](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-6) · [Phụ lục III](https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3) · [Luật AI Việt Nam](https://vanban.chinhphu.vn/?docid=216334&pageid=27160)

## Charter · Nội dung chờ nhóm chốt

- **Thị trường:** Việt Nam và EU. Các thẻ có trường hợp ở Ba Lan và Đức.
- **Số hệ thống theo từng luật:** Bảng xếp loại capstone tại `c521582` có 12 hệ thống. Đếm các ô ghi `CAO` cho kết quả EU có 3 hệ thống (A05, A08, A10), Việt Nam có 0. Đây là số đọc từ bảng capstone theo mã A. Ma trận 10 thẻ của Lab 8 có phạm vi hệ thống khác.
- **Trách nhiệm:** Chủ hệ thống thực hiện phân loại, phụ trách tuân thủ rà căn cứ, nhóm kỹ thuật cung cấp bằng chứng. Nhóm cần xác nhận chức danh có thẩm quyền ký.
- **Ba ưu tiên đề xuất:** Chặn hoạt động thuộc hành vi bị cấm, kiểm tra thông báo và nhãn trước khi công bố, và hoàn thành hoặc kiểm tra bằng chứng đánh giá sự phù hợp theo vai. Ghi riêng hạn nội bộ với hạn pháp lý. Xác nhận ngày bắt đầu vận hành trước khi áp dụng mốc chuyển tiếp của Việt Nam.
- **Khung quản lý đề xuất:** NIST AI RMF 1.0. Dùng GOVERN để phân công, MAP để xác định bối cảnh, MEASURE để kiểm thử, và MANAGE để xử lý rủi ro và theo dõi sự cố.

[Mẫu Charter](../../capstone/van-hanh/charter-v0.md) · [Bảng xếp loại capstone](../../capstone/khung-ai/xep-loai-rui-ro.csv) · [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)

## Trước khi chốt bản nộp

- [x] Ghép các dòng U04–U06 và U10.
- [x] Đối chiếu số liệu Charter với bảng xếp loại capstone.
- [x] Nhận và ghép các dòng U07–U09, cập nhật báo cáo, kiểm tra ma trận đủ 10 thẻ.
- [ ] Chốt hai ca biên trong file tranh luận.
- [ ] Chốt mục Ngày 8 trong Charter và xác nhận người ký.
- [ ] Chạy lại `python -m labkit --capstone` sau khi chốt tranh luận và Charter.
