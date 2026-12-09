# Ghi chú TV2

## so-sanh

Giả định: CaseCo tự xây và tự dùng cả ba hệ thống, dùng ở Việt Nam và EU, nên vai là CA_HAI. Đây là câu hỏi cho Pháp chế, không phải tư vấn pháp lý.

- **S1 (tín dụng):** Mô tả ghi "ngân hàng đối tác tự xây và dùng". Nếu CaseCo chỉ là bên cung cấp dữ liệu hay môi giới, CaseCo có còn là nhà cung cấp hoặc bên triển khai không? Nếu không, vai và nghĩa vụ đổi thế nào?
- **S1:** Tóm tắt nêu "quyết định cấp tín dụng tự động" ở Ngân hàng trong QĐ 33/2026. Mô hình duyệt hay từ chối khoản vay cho tài xế có khớp dòng danh mục này trong văn bản gốc không?
- **S1:** Điều 27 (FRIA) ghi cho "tín dụng"; bản tóm tắt chỉ gọi tên chung. Có áp dụng cho khoản vay tài xế của ngân hàng đối tác không? Tôi đã chọn EU-FRIA.
- **S2:** Chatbot trả lời về thưởng và khiếu nại. Nếu câu trả lời ảnh hưởng điều kiện làm việc của tài xế, có chạm Phụ lục III điểm 4(b) không? Tôi xếp MINH_BACH vì chỉ cung cấp thông tin.
- **S2:** Văn bản do mô hình ngôn ngữ tạo có phải đánh dấu máy đọc được theo Điều 50(2) không? Tôi chưa chọn EU-T50-2. VN-MB gồm cả gắn nhãn nội dung AI nhưng tôi đã chọn vì mức trung bình bắt buộc.
- **S2:** Mức VN trung bình dựa trên khả năng người dùng nhầm là người thật. Trong app tài xế có nhãn "trợ lý ảo" rõ ràng thì có còn là trung bình không, hay hạ xuống thấp?
- **S3:** Gợi ý tài xế di chuyển có thể là "phân công việc" (Phụ lục III điểm 4(b)). Vì chỉ theo ô bản đồ, không theo hành vi cá nhân, tôi xếp TOI_THIEU. Nếu gợi ý có dùng lịch sử cá nhân thì có thành rủi ro cao không?
- **S3:** Chưa có mã nghĩa vụ EU cho bậc tối thiểu, nên nghĩa_vu_eu để trống. Có cần ghi gì không?

## u04-u06

Giả định chung: CaseCo mua FaceCheck và dùng cho tài xế (bên triển khai). CaseCo tự xây MoodCam và mô hình phát hiện gian lận (CA_HAI). Tài xế được coi là người lao động theo nghĩa Phụ lục III điểm 4. Đây là câu hỏi cho Pháp chế, không phải tư vấn pháp lý.

### U04 FaceCheck (ca biên: xác minh 1:1)
- **Chọn:** EU TOI_THIEU, VN THAP, TIEP_TUC_CO_DIEU_KIEN, vai BEN_TRIEN_KHAI.
- **Lập luận không cao:** Phụ lục III điểm 1(a) không gồm xác minh sinh trắc chỉ để xác nhận một người đúng là người họ nói (đối chiếu 1:1). Hệ thống không suy ra thuộc tính nhạy cảm (Điều 5) và không đánh giá hiệu suất (điểm 4(b)). VN: không thuộc sáu lĩnh vực của QĐ 33/2026, nên xếp thấp theo Điều 9.
- **Lập luận có thể cao:** Dữ liệu sinh trắc là dữ liệu đặc biệt. Nếu kết quả không khớp dẫn tới chặn ca hoặc khóa tài khoản, hệ thống có thể bị coi là quyết định về phân công việc (điểm 4(b)). Luật 91/2025 Điều 30 vẫn áp dụng.
- **Câu hỏi cho Pháp chế (TV4 dùng trong tranh-luan.md):**
  1. Nếu không khớp khuôn mặt thì tài xế bị chặn nhận ca, có đủ để coi là "ra quyết định ảnh hưởng điều kiện làm việc, phân công việc" theo điểm 4(b) không?
  2. Có chắc ảnh hồ sơ chỉ dùng cho đối chiếu 1:1 và không bị dùng lại, hay lưu để nhận dạng 1:N, không? Nếu có thì ngoại lệ 1:1 mất hiệu lực?
  3. Khi FaceCheck Pte. Ltd. (Singapore) là nhà cung cấp, CaseCo là bên triển khai: CaseCo có phải phân loại hoặc thông báo theo Điều 10 Luật VN không?
  4. Cần căn cứ pháp lý nào để xử lý dữ liệu sinh trắc của tài xế theo Luật 91/2025 (Điều 30 chỉ là điểm tóm tắt)?

### U05 MoodCam (rõ cấm)
- **Chọn:** EU CAM, VN THAP, DUNG, vai CA_HAI. Không ghi nghĩa vụ EU vì hệ thống bị cấm.
- **Căn cứ:** Điều 5 cấm suy luận cảm xúc ở nơi làm việc, trừ lý do y tế hoặc an toàn. Mục đích ở đây là chấm điểm thái độ phục vụ, không phải y tế hay an toàn.
- **Mức VN:** Điều 7 Luật VN trong tóm tắt không nêu suy luận cảm xúc, và QĐ 33/2026 không có dòng này, nên chỉ ghi THAP. Thẻ chỉ có thị trường EU.
- **Câu hỏi cho Pháp chế:** Tài xế là người làm thuê hay đối tác độc lập theo luật Ba Lan? Nếu là đối tác độc lập thì Điều 5 có còn áp dụng ("nơi làm việc") không?

### U06 Phát hiện gian lận (ca biên)
- **Chọn:** EU CAO, VN THAP, TIEP_TUC_CO_DIEU_KIEN, vai CA_HAI.
- **Lập luận xếp cao:** Điểm dựa trên hành vi từng cuốc xe và tự động khóa tài khoản, tức tác động tới phân công việc và chấm dứt quan hệ (Phụ lục III điểm 4(b)). Đây là lập hồ sơ cá nhân, nên không viện dẫn được ngoại lệ Điều 6(3).
- **Lập luận không xếp cao:** Mục đích là chặn gian lận chứ không đánh giá hiệu suất. Ngoại lệ "phát hiện gian lận tài chính" ở điểm 5(b) cho thấy luật không muốn coi mọi hệ thống chống gian lận là rủi ro cao. Điểm thấp chỉ giữ tiền 7 ngày và có xem xét sau.
- **Vì sao chọn cao:** Ngoại lệ gian lận tài chính chỉ ghi cho chấm điểm tín dụng (5(b)), không mở rộng cho điểm 4(b). Khóa tài khoản tự động là rủi ro với sinh kế tài xế. Chọn cao là phương án thận trọng.
- **Câu hỏi cho Pháp chế (TV4 dùng trong tranh-luan.md):**
  1. Khóa tài khoản tài xế tự động có tương đương "chấm dứt quan hệ lao động" hoặc "phân công việc" ở điểm 4(b) không, nếu tài xế là đối tác độc lập?
  2. Ngoại lệ gian lận tài chính ở điểm 5(b) có mở rộng cho gian lận cuốc xe không, hay chỉ cho chấm điểm tín dụng?
  3. Điều 6(3): nếu có người xem xét trước khi khóa, hệ thống có còn bị coi là lập hồ sơ cá nhân (nên loại ngoại lệ) không?
  4. Giữ tiền cuốc 7 ngày có làm phát sinh dòng "giao dịch điện tử tự động" trong lĩnh vực Ngân hàng của QĐ 33/2026 không?
  5. Mốc áp dụng Phụ lục III là 2/12/2027: trong thời gian đó CaseCo cần làm gì cho bản thí điểm ở Ba Lan?

## xep-loai

Giả định: CaseCo tự xây và tự dùng các hệ thống A01–A11 và dùng chúng cả ở Việt Nam lẫn Ba Lan (nên không NGOAI_PHAM_VI). A12–A16 chỉ dùng ở Việt Nam theo đề xuất của TV3 trong `lab-8.md`, nên là NGOAI_PHAM_VI. Không hệ thống nào bị cấm, nên không có quyết định dừng. Han 2027-09 đặt trước mốc 2/12/2027 của Phụ lục III. Các câu dưới là câu hỏi cho Pháp chế, không phải tư vấn pháp lý.

- **A05, A08:** Tài xế là đối tác độc lập hay người lao động theo Phụ lục III điểm 4? Nếu không phải người lao động thì điểm 4(b) có còn áp dụng, và bậc EU có hạ xuống TOI_THIEU không? Tôi xếp CAO theo hướng thận trọng.
- **A05:** Ngoại lệ gian lận ở điểm 5(b) chỉ nói về chấm điểm tín dụng. Phát hiện gian lận kèm tạm giữ tiền cuốc có được dùng ngoại lệ tương tự không? Tôi giả định là không.
- **A05, A08, A10, A11:** Tuyển dụng và quản lý lao động không có trong Danh mục QĐ 33/2026 theo bản tóm tắt, nên tôi xếp VN THAP. Văn bản gốc có dòng nào khác (ví dụ quyết định tự động về thu nhập hay kỷ luật) khiến lên CAO không?
- **A10:** Mức VN THAP của hệ thống duyệt hồ sơ tự động có đủ không khi Bộ luật Lao động khoản 8 Điều 3 cấm phân biệt đối xử? Tập 977 hồ sơ có đại diện cho ứng viên ở Ba Lan không (Điều 10)?
- **A11:** Xác minh 1:1 trước ca làm có bị coi là nhận dạng sinh trắc từ xa theo điểm 1(a) khi dùng ở nơi làm việc không? Tôi xếp TOI_THIEU. Dữ liệu khuôn mặt cần cơ sở pháp lý nào theo luật bảo vệ dữ liệu?
- **A06:** Điều 50(1) đã áp dụng từ 2/8/2026 và VN-MB đã có hiệu lực. Nếu chatbot đang chạy mà chưa có nhãn rõ ràng thì đang vi phạm không? Han 2027-01 là trước khi mở Ba Lan, nhưng chưa rõ ngày mở.
- **A13:** Bản nháp quảng cáo do AI viết có phải gắn nhãn theo Điều 11 khi người xem là khách hàng đại chúng không? Việc đưa tên và số điện thoại khách vào công cụ miễn phí có là vi phạm Luật 91/2025 Điều 30 không?
- **A12, A14, A15:** Tôi xếp VN THAP vì không thuộc danh mục và không gây nhầm lẫn; rủi ro chính là lộ dữ liệu (chuỗi kết nối, hợp đồng, ghi âm nhân sự), thuộc luật bảo vệ dữ liệu. Chủ sở hữu A12 là Giám đốc An ninh thông tin, gần với IT; có cần đổi sang chức danh nghiệp vụ không?
- **A16:** Nếu mở cho tài xế Ba Lan thì chuyển từ NGOAI_PHAM_VI sang MINH_BACH (Điều 50(1)). Chatbot trả lời về thu nhập có chạm Phụ lục III điểm 4(b) không? (cùng câu với S2)
- **Chung:** Chưa có mã nghĩa vụ riêng cho bậc TOI_THIEU và THAP; tôi dùng VN-PL và VN-TC cho các hệ thống đó. VN-PL ghi áp dụng cho mọi mức, đúng không?
- **Chung:** CaseCo là nhà cung cấp hay chỉ là bên triển khai với A05, A08, A10? Tôi chọn bộ nghĩa vụ trộn (RM, DG, HO và nghĩa vụ bên triển khai) vì chưa rõ; bị giới hạn 5 mã nên chưa có EU-LOG, EU-TD, EU-CA, EU-REG, EU-QMS, EU-AR.
