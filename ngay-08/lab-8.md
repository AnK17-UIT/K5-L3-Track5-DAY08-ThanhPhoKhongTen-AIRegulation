# Lab 8 · Ghi chép của nhóm Thành Phố Không Tên

**Thành viên có mặt** — Nguyễn Hoàng Gia An, Trần Gia Bảo, Từ Huy Bảo, Nguyễn Quang Dũng

## 1. Hệ thống nào hai luật xếp khác nhau nhiều nhất? Vì sao?

Trong các dòng đã hoàn thành, nhóm chọn **U01 · DriverFast**. Ở EU, hệ thống đề xuất duyệt hoặc từ chối hồ sơ tài xế cho hãng taxi ở Berlin. Đề xuất này ảnh hưởng trực tiếp đến cơ hội được tuyển, nên DriverFast thuộc bậc cao theo Phụ lục III, điểm 4(a), kể cả khi người tuyển dụng ký quyết định cuối cùng.

Ở Việt Nam, nhóm xếp cùng hệ thống ở mức thấp. Theo tài liệu của lab, danh mục tại QĐ 33/2026 không bao gồm tuyển dụng. Dù CaseCo kinh doanh vận tải, DriverFast được dùng để xét hồ sơ ứng viên. Thẻ U01 cũng không mô tả việc ứng viên tương tác với AI mà dễ nhầm là người thật. Chính mục đích xét tuyển dẫn đến kết quả **EU cao, Việt Nam thấp**.

## 2. CaseCo đóng vai gì với FaceCheck và Robotaxi? Vai đó dẫn đến nghĩa vụ nào?

CaseCo là **bên triển khai** trong cả hai ca. Công ty mua FaceCheck để xác minh tài xế trước ca và mua phần mềm lái để vận hành Robotaxi tại Hà Nội. Cùng vai trò, nhưng nhóm vận hành cần xử lý hai rủi ro khác nhau.

- **U04 · FaceCheck.** Mỗi lần kiểm tra chỉ so ảnh của tài xế với ảnh hồ sơ của chính người đó. Xác minh 1:1 được loại khỏi mục nhận dạng sinh trắc từ xa ở Phụ lục III, điểm 1(a). CaseCo vẫn phải bảo vệ dữ liệu sinh trắc trong quá trình sử dụng. Nếu đối chiếu thất bại, nhóm đề xuất cho người phụ trách xác minh lại trước khi từ chối ca làm.
- **U09 · Robotaxi.** Xe chỉ thí điểm tại Hà Nội nên EU AI Act nằm ngoài phạm vi của thẻ. Theo danh mục Việt Nam trong lab, lái tự động mức cao thuộc lĩnh vực giao thông vận tải. Trước chuyến đầu tiên, CaseCo cần kiểm tra bằng chứng đánh giá sự phù hợp từ nhà cung cấp. Khi vận hành, CaseCo phải bố trí người có quyền can thiệp hoặc dừng xe (VN-HO), đồng thời tổ chức xử lý và báo cáo sự cố (VN-SC).

## 3. Nếu chỉ làm một nghĩa vụ trước 2/12/2027 cho DriverFast, nhóm chọn gì?

Nhóm ưu tiên **thiết kế cơ chế giám sát của con người (EU-HO, Điều 14)**. CaseCo vừa dùng DriverFast vừa cung cấp phần mềm cho hãng taxi ở Berlin, nên thiết kế này bảo vệ ứng viên ở cả hai nơi. Với một hồ sơ bị đề xuất từ chối, người tuyển dụng cần xem được căn cứ của đề xuất, kiểm tra hồ sơ gốc và có quyền đảo quyết định trước khi gửi kết quả. Để nghiệm thu, nhóm sẽ dùng một hồ sơ thử bị mô hình đánh giá sai và kiểm tra xem người tuyển dụng có sửa được kết quả, ghi lý do và cho ứng viên đi tiếp hay không.

## Câu hỏi nhóm mang sang Ngày 9

Ai trong CaseCo có quyền ký duyệt đưa hệ thống rủi ro cao vào sử dụng? Với Robotaxi, nhóm đề xuất Giám đốc Vận hành chịu trách nhiệm quyết định dựa trên kết quả kiểm thử an toàn và ý kiến Pháp chế. Điểm cần chốt trong Charter là ai có quyền yêu cầu hoãn chạy khi thử nghiệm dừng xe khẩn cấp chưa đạt.
