<p align="center">
  <img src="docs/assets/hero.svg" alt="Luật và chuẩn mực về AI · Track 5 · Ngày 8" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-3%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%208-667085?style=flat-square">
</p>

<h3 align="center">Luật nào áp dụng cho hệ thống AI này,<br><em>và nó đòi hỏi gì?</em></h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe), các hệ thống DriverFast, SafeScore, MoodCam, PayLater và mọi tình huống trong [`du-lieu/`](du-lieu/) là giả lập. Tóm tắt luật trong [`du-lieu/eu-ai-act-tom-tat.md`](du-lieu/eu-ai-act-tom-tat.md) và [`du-lieu/luat-ai-vn-tom-tat.md`](du-lieu/luat-ai-vn-tom-tat.md) là diễn giải để dạy học, **không phải văn bản pháp luật và không phải tư vấn pháp lý**.

Ngày 7 lập danh mục hệ thống AI của CaseCo và gọi tên rủi ro. Ngày 8 hỏi pháp luật nói gì về từng hệ thống: **EU AI Act** (đã sửa bởi Digital Omnibus, có hiệu lực 27/7/2026) và **Luật Trí tuệ nhân tạo 134/2025/QH15** của Việt Nam cùng Nghị định 142/2026 và danh mục rủi ro cao theo Quyết định 33/2026. Nhóm xếp bậc sáu tình huống theo luật EU, so ba hệ thống theo cả hai luật, xếp tám hoạt động vào NIST AI RMF, rồi lập **ma trận nghĩa vụ** cho mười hệ thống của CaseCo. Cuối buổi, nhóm xếp loại rủi ro cho cả danh mục AI của mình.

**Hình thức:** ba chu trình, Lab 8 và capstone làm theo nhóm. Mỗi chu trình có ba vai, **đổi sau mỗi chu trình**: Người gõ, Người đọc, Người chạy. Phiếu ra lớp làm một mình.

**Dành cho ai:** chỉ cần Python 3.9 trở lên, **không cần cài thư viện**. Mọi bài là sửa file CSV, Markdown rồi chạy script. Mở [`docs/lab/huong-dan-hoc-vien-ngay-8.html`](docs/lab/huong-dan-hoc-vien-ngay-8.html) bằng trình duyệt để xem việc từng phần. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- giải thích các bậc rủi ro của **EU AI Act** và các mức rủi ro của **Luật Trí tuệ nhân tạo Việt Nam**, cùng mốc thời gian áp dụng;
- xếp một hệ thống vào bậc, mức của **cả hai luật**, dẫn đúng điều luật hay dòng danh mục, và xác định CaseCo là **nhà cung cấp** hay **bên triển khai**;
- liệt kê **nghĩa vụ** theo bậc và vai, và nhận ra chỗ hai luật xếp khác nhau;
- đặt các việc quản trị vào **NIST AI RMF** (Govern, Map, Measure, Manage) và biết **ISO/IEC 42001** dùng để làm gì.

## Trước buổi học

1. Fork repo theo [hướng dẫn nộp bài](SUBMISSION.md), clone fork của nhóm về máy rồi chạy:

```bash
python3 check_setup.py
```

Khi thấy `Sẵn sàng`, máy đã chạy được cả năm script của lab.

2. Đọc hai bản tóm tắt luật trong `du-lieu/` (khoảng 15 phút). Mang theo bài cá nhân sau Ngày 7 (dự đoán mức rủi ro của một hệ thống).

Trên Windows, chạy trong PowerShell và bật UTF-8 để script in được tiếng Việt; nếu máy dùng lệnh `python`, thay `py` bằng `python`.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

## Lịch buổi học (3 giờ)

```mermaid
flowchart LR
    M["0:00 Mở đầu<br/>luật nào áp dụng?"] --> C1["0:10 Chu trình 1<br/>EU AI Act"]
    C1 --> C2["0:30 Chu trình 2<br/>Luật AI Việt Nam"]
    C2 --> C3["0:50 Chu trình 3<br/>khung NIST, ISO"]
    C3 --> L["1:20 Lab 8<br/>ma trận nghĩa vụ"]
    L --> K["2:10 Capstone<br/>xếp loại rủi ro"]
    K --> B["2:45 Bàn giao<br/>phiếu ra lớp"]
```

| Giờ | Phần | Nhóm làm ra |
|---|---|---|
| 0:00–0:10 | Mở đầu: CaseCo bán DriverFast cho một hãng taxi ở Berlin. Luật nào áp dụng, ai phải tuân thủ? Bình chọn | Câu trả lời để so lúc cuối giờ |
| 0:10–0:30 | Chu trình 1 · EU AI Act: sáu tình huống, cấm, cao, minh bạch hay tối thiểu | [`ngay-08/bac-eu.csv`](ngay-08/bac-eu.csv) |
| 0:30–0:50 | Chu trình 2 · Luật Trí tuệ nhân tạo Việt Nam: ba hệ thống theo hai luật, kèm nghĩa vụ | [`ngay-08/so-sanh.csv`](ngay-08/so-sanh.csv) |
| 0:50–1:10 | Chu trình 3 · Khung cho biết làm thế nào: tám hoạt động vào NIST AI RMF | [`ngay-08/nist.csv`](ngay-08/nist.csv) |
| 1:10–1:20 | Nghỉ | |
| 1:20–2:10 | **Lab 8 · Ma trận nghĩa vụ** cho mười hệ thống của CaseCo (sáu bước, bảng dưới) | [`ngay-08/ma-tran.csv`](ngay-08/ma-tran.csv), [`ngay-08/tranh-luan.md`](ngay-08/tranh-luan.md) |
| 2:10–2:45 | **Capstone**: xếp loại rủi ro cho danh mục AI; mục Ngày 8 của Charter | [`capstone/khung-ai/xep-loai-rui-ro.csv`](capstone/khung-ai/xep-loai-rui-ro.csv), [`capstone/van-hanh/charter-v0.md`](capstone/van-hanh/charter-v0.md) |
| 2:45–3:00 | Bàn giao: bình chọn lại, phiếu ra lớp | Phiếu giấy |

## Lab 8 · Ma trận nghĩa vụ (50 phút)

Mười thẻ trong [`du-lieu/the-tinh-huong.csv`](du-lieu/the-tinh-huong.csv), mã nghĩa vụ trong [`du-lieu/nghia-vu.csv`](du-lieu/nghia-vu.csv). Chạy `python3 scripts/kiem_ma_tran.py` sau mỗi bước; script ghi `ket-qua/ma-tran-nghia-vu.md`.

| Giờ | Bước | Cột trong `ngay-08/ma-tran.csv` |
|---|---|---|
| 0–8′ | 1 · Vai của CaseCo: ai xây, ai dùng, ở thị trường nào | `vai_caseco` |
| 8–18′ | 2 · Bậc theo EU AI Act, có căn cứ | `bac_eu`, `can_cu_eu` |
| 18–28′ | 3 · Mức theo Luật Trí tuệ nhân tạo Việt Nam, có căn cứ | `muc_vn`, `can_cu_vn` |
| 28–38′ | 4 · Nghĩa vụ theo bậc và vai; quyết định tiếp tục hay dừng | `nghia_vu_eu`, `nghia_vu_vn`, `quyet_dinh`, `dieu_kien` |
| 38–46′ | 5 · Hai ca biên: SafeScore và phát hiện gian lận | `ngay-08/tranh-luan.md` |
| 46–50′ | 6 · Ghi chép và tự kiểm | `ngay-08/lab-8.md`, `python3 -m labkit` |

Máy **kiểm hình thức và nhất quán**: bậc có căn cứ chưa, nghĩa vụ có đủ mức tối thiểu cho bậc và vai chưa, hệ thống bị cấm có bị cho chạy tiếp không. Xếp bậc nào là phán đoán của nhóm; giảng viên chấm như một bộ phận pháp chế đọc lập luận.

### Mở rộng (tùy chọn, không tính điểm): sự cố sau khi bán vào EU

Xong ma trận sớm? Bốn thẻ trong [`du-lieu/su-co.csv`](du-lieu/su-co.csv): với mỗi thẻ, đây có phải sự cố nghiêm trọng theo Điều 73 EU AI Act không, ai phải báo, hạn bao nhiêu ngày. Điền `ngay-08/su-co.csv`, chạy `python3 scripts/kiem_su_co.py`. Gợi ý: đọc Điều 3(49), 3(61) và Điều 73(2)–(4). Với K4, đọc thêm Điều 12 Luật 134/2025 và Điều 19 Nghị định 142/2026; thời hạn ở Việt Nam ghi vào `ghi_chu` (cột `han_ngay` chỉ dành cho Điều 73).

## Luật chơi

Xem thêm [quy định khi làm bài](RULES.md).

> [!IMPORTANT]
> - **Luật áp dụng theo nơi hệ thống được dùng**, không theo nơi công ty đặt trụ sở. Một công ty Việt Nam bán hệ thống vào EU là nhà cung cấp theo EU AI Act.
> - **Bậc đi theo mục đích sử dụng**, không theo công nghệ. Cùng một mô hình có thể tối thiểu ở việc này và rủi ro cao ở việc khác.
> - **Mỗi bậc phải có căn cứ**: điều, phụ lục, hay dòng danh mục. "Có vẻ rủi ro" không phải căn cứ.
> - **Vai quyết định nghĩa vụ.** Nhà cung cấp và bên triển khai có nghĩa vụ khác nhau.
> - Không sửa `du-lieu/`. Đây không phải tư vấn pháp lý: ca biên ghi câu hỏi cho Pháp chế.

## Chấm điểm

- **Lab 8 (nhóm, 100 điểm):** ba chu trình 30 · Vai 10 · Bậc EU 15 · Mức Việt Nam 15 · Nghĩa vụ 15 · Ca biên 10 · Ghi chép 5.
- **Capstone (nhóm):** xếp loại rủi ro và mục Ngày 8 của Charter; là phần của Khung quản trị AI ở Checkpoint 2 (Ngày 10).
- **Phiếu ra lớp (cá nhân, trên giấy):** một câu, 0/1/2.
- **Sau buổi (cá nhân, LMS):** [handout 21](docs/handouts/21-phieu-ra-lop-va-bai-ve-nha.md).

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**.

## Nộp bài

Nhóm làm trên **một fork chung** (tên theo mẫu `K5-L3-Track5-DAY08-TenNhom-AIRegulation`), đẩy lên nhánh `main`, mỗi thành viên nộp **link fork** trên LMS. Trước khi đẩy:

```bash
python3 -m labkit              # mốc cuối Lab 8
python3 -m labkit --capstone   # thêm bảng xếp loại rủi ro và mục Ngày 8 của Charter
```

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn  SUBMISSION.md      cách nộp và tự kiểm
TEAM.md              phân công, vai từng chu trình CHECKPOINTS.md     đầu ra từng chặng
RULES.md             quy định khi làm bài          check_setup.py     kiểm tra môi trường
docs/lab/            hướng dẫn học viên và đồng hồ Lab 8 (mở bằng trình duyệt)
docs/handouts/       hướng dẫn Lab 8, phiếu ra lớp và bài về nhà
du-lieu/             tóm tắt EU AI Act và Luật AI Việt Nam, tình huống, 10 thẻ, danh mục mã nghĩa vụ
ngay-08/             bac-eu.csv, so-sanh.csv, nist.csv, ma-tran.csv, tranh-luan.md, lab-8.md, su-co.csv (tùy chọn)
capstone/            khung-ai/danh-muc-ai.csv, xep-loai-rui-ro.csv · van-hanh/charter-v0.md (mục Ngày 8)
scripts/             kiem_bac_eu.py · kiem_so_sanh.py · kiem_nist.py · kiem_ma_tran.py · kiem_xep_loai.py · kiem_su_co.py (tùy chọn)
labkit/              python3 -m labkit [--capstone]
ket-qua/             ma trận nghĩa vụ do script ghi ra
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `python3: command not found` | Windows dùng `python` hoặc `py` | chạy `py check_setup.py` |
| Chữ Việt in ra lỗi trên Windows | console không dùng UTF-8 | `$env:PYTHONUTF8 = "1"` |
| `bac_eu phải là …` | gõ sai mã | chép đúng: `CAM`, `CAO`, `MINH_BACH`, `TOI_THIEU`, `NGOAI_PHAM_VI` |
| `căn cứ chưa nhắc điều luật` | căn cứ viết chung chung | ghi rõ, ví dụ `Phụ lục III điểm 4(a)`, `Điều 50(1)`, `QĐ 33/2026: ngân hàng` |
| `mã nghĩa vụ không có` | gõ sai mã | chép từ cột `ma` của `du-lieu/nghia-vu.csv`, cách nhau bằng `;` |
| `thiếu nghĩa vụ tối thiểu` | bậc cao mà ít nghĩa vụ | xem cột `ap_dung` và `vai` trong `nghia-vu.csv` |
| `thẻ chỉ dùng ở Việt Nam` | xếp bậc EU cho hệ thống không dùng ở EU | dùng `NGOAI_PHAM_VI` |

</details>

## Ghi công

EU AI Act: Quy định (EU) 2024/1689, sửa bởi Quy định (EU) 2026/1744. Luật Trí tuệ nhân tạo 134/2025/QH15; Nghị định 142/2026/NĐ-CP; Quyết định 33/2026/QĐ-TTg; Luật 91/2025/QH15. NIST AI 100-1 (AI RMF 1.0, 2023); ISO/IEC 42001:2023, ISO/IEC 23894:2023, ISO/IEC 42005:2025. Diễn giải ngắn, không chép nguyên văn; đây không phải tư vấn pháp lý. VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor), chọn **Track 5**, rồi **L3 · Day08**. Form không yêu cầu email, họ tên hoặc MSSV.
