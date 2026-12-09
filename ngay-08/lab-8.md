# Lab 8 · Ghi chép của nhóm Thành Phố Không Tên

**Thành viên có mặt** — Nguyễn Hoàng Gia An, Trần Gia Bảo, Từ Huy Bảo, Nguyễn Quang Dũng

## 1. Hệ thống nào hai luật xếp khác nhau nhiều nhất? Vì sao?

Trong các dòng đã hoàn thành, nhóm chọn **U01 · DriverFast**. Ở EU, hệ thống đề xuất duyệt hoặc từ chối hồ sơ tài xế cho hãng taxi ở Berlin. Đề xuất này ảnh hưởng trực tiếp đến cơ hội được tuyển, nên DriverFast thuộc bậc cao theo Phụ lục III, điểm 4(a), kể cả khi người tuyển dụng ký quyết định cuối cùng.

Ở Việt Nam, nhóm xếp cùng hệ thống ở mức thấp. Theo tài liệu của lab, danh mục tại QĐ 33/2026 không bao gồm tuyển dụng. Dù CaseCo kinh doanh vận tải, DriverFast được dùng để xét hồ sơ ứng viên. Thẻ U01 cũng không mô tả việc ứng viên tương tác với AI mà dễ nhầm là người thật. Chính mục đích xét tuyển dẫn đến kết quả **EU cao, Việt Nam thấp**. Mục VI.5 của danh mục Việt Nam giới hạn vào chấm hồ sơ trong hoạt động quản lý nhà nước hoặc dịch vụ công thuộc phạm vi Bộ Xây dựng. [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) · [QĐ 33/2026](https://vanban.chinhphu.vn/?docid=218658&pageid=27160) · [NĐ 142/2026](https://vanban.chinhphu.vn/?docid=218029&pageid=27160)

## 2. CaseCo đóng vai gì với FaceCheck và Robotaxi? Vai đó dẫn đến nghĩa vụ nào?

CaseCo là **bên triển khai** trong cả hai ca. Công ty mua FaceCheck để xác minh tài xế trước ca và mua phần mềm lái để vận hành Robotaxi tại Hà Nội. Cùng vai trò, nhưng nhóm vận hành cần xử lý hai rủi ro khác nhau.

- **U04 · FaceCheck.** Mỗi lần kiểm tra chỉ so ảnh của tài xế với ảnh hồ sơ của chính người đó. Xác minh 1:1 được loại khỏi mục nhận dạng sinh trắc từ xa ở Phụ lục III, điểm 1(a). CaseCo vẫn phải bảo vệ dữ liệu sinh trắc trong quá trình sử dụng. Nếu đối chiếu thất bại, nhóm đề xuất cho người phụ trách xác minh lại trước khi từ chối ca làm.
- **U09 · Robotaxi.** Xe chỉ thí điểm tại Hà Nội nên EU AI Act nằm ngoài phạm vi của thẻ. Theo danh mục Việt Nam trong lab, lái tự động mức cao thuộc lĩnh vực giao thông vận tải. Trước chuyến đầu tiên, CaseCo cần kiểm tra bằng chứng đánh giá sự phù hợp từ nhà cung cấp. Khi vận hành, CaseCo phải bố trí người có quyền can thiệp hoặc dừng xe (VN-HO), đồng thời tổ chức xử lý và báo cáo sự cố (VN-SC). Nhà cung cấp thực hiện đánh giá sự phù hợp theo Điều 13 khoản 2 điểm b và phải có đầu mối hợp pháp tại Việt Nam. [Luật 134, Điều 12–14](https://vanban.chinhphu.vn/?docid=216334&pageid=27160)

## 3. Nếu chỉ làm một nghĩa vụ trước 2/12/2027 cho DriverFast, nhóm chọn gì?

Nhóm ưu tiên **thiết kế cơ chế giám sát của con người (EU-HO, Điều 14)**. CaseCo vừa dùng DriverFast vừa cung cấp phần mềm cho hãng taxi ở Berlin, nên thiết kế này bảo vệ ứng viên ở cả hai nơi. Với một hồ sơ bị đề xuất từ chối, người tuyển dụng cần xem được căn cứ của đề xuất, kiểm tra hồ sơ gốc và có quyền đảo quyết định trước khi gửi kết quả. Để nghiệm thu, nhóm sẽ dùng một hồ sơ thử bị mô hình đánh giá sai và kiểm tra xem người tuyển dụng có sửa được kết quả, ghi lý do và cho ứng viên đi tiếp hay không. Chênh lệch tỷ số duyệt theo vùng **0,66** ở Day 07 là lý do để đưa cả hồ sơ từ nhóm có tỷ lệ duyệt thấp vào kịch bản nghiệm thu. [Số liệu Day 07](https://github.com/thbao4545/K5-L3-Track5-Day07-TuHuyBao-2A202604021-AIGovernance/blob/491b94d72d05a39462168219f67443089631269f/ket-qua/so-lieu-datasheet.md) · [Mốc áp dụng theo Quy định 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng/pdf#page=35)

## Câu hỏi nhóm mang sang Ngày 9

Ai trong CaseCo có quyền ký duyệt đưa hệ thống rủi ro cao vào sử dụng? Với Robotaxi, nhóm đề xuất Giám đốc Vận hành chịu trách nhiệm quyết định dựa trên kết quả kiểm thử an toàn và ý kiến Pháp chế. Điểm cần chốt trong Charter là ai có quyền yêu cầu hoãn chạy khi thử nghiệm dừng xe khẩn cấp chưa đạt.

## Đối chiếu của TV3

- **Danh mục cho TV2.** Giữ mã A01–A11 của bản mẫu nhóm và bổ sung A12–A16 từ bài Day 07 của TV3. Các mã AI để xếp loại là **A01, A03, A05, A06, A08, A10, A11, A12, A13, A14, A15, A16**. A12–A15 là bốn công cụ shadow AI; A16 là chatbot hỗ trợ tài xế, khác A06 về đối tượng và mục đích. Đề xuất dùng phạm vi Việt Nam cho năm mục thêm cho đến khi nhóm xác nhận thị trường khác. A02 là quy tắc giá cao điểm Day 07; U07 là tình huống định giá bằng học máy, nên không đổi A02 thành AI. [Danh mục nhóm](../capstone/khung-ai/danh-muc-ai.csv) · [Danh mục Day 07 của TV3](https://github.com/thbao4545/K5-L3-Track5-Day07-TuHuyBao-2A202604021-AIGovernance/blob/491b94d72d05a39462168219f67443089631269f/capstone/khung-ai/danh-muc-ai.csv)
- **Điểm cần xác minh khi ghép.** U07 giả định màn hình giá nói rõ giá được tính tự động. U08 chưa có hạn mức trong đề. Mức `CAO` được ghi theo giả định hệ thống tự quyết và xử lý khoản cấp tín dụng từ 50 triệu đồng trở lên. Ngân hàng cần xác minh hạn mức, bước phê duyệt và điều kiện cho vay điện tử trước khi bật tự động. U09 cần xác nhận hồ sơ cho phép thí điểm và kết quả đánh giá sự phù hợp của nhà cung cấp trước khi chở khách. [QĐ 33/2026, mục IV.2 và VI.1](https://vanban.chinhphu.vn/?docid=218658&pageid=27160) · [TT 53/2026/TT-NHNN, Điều 4 và Điều 5](https://vanban.chinhphu.vn/?docid=219813&pageid=27160)
- **Nguồn dùng cho NIST.** N1 và N5 thuộc `GOVERN`, N2 và N6 thuộc `MAP`, N3 và N7 thuộc `MEASURE`, N4 và N8 thuộc `MANAGE`. [NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)
