# Handout 20 · Chu trình và Lab 8 từng bước

Mọi bài hôm nay là sửa một file trong `ngay-08/` rồi chạy một script. Mã viết hoa phải chép đúng. Nhiều giá trị trong một ô thì nối bằng `;`.
Đọc trước: `du-lieu/eu-ai-act-tom-tat.md` và `du-lieu/luat-ai-vn-tom-tat.md`.

## Mã dùng chung

| Cột | Giá trị |
|---|---|
| `bac_eu` | `CAM` (Điều 5) · `CAO` (Điều 6, Phụ lục I, III) · `MINH_BACH` (Điều 50) · `TOI_THIEU` · `NGOAI_PHAM_VI` (không dùng ở EU) |
| `muc_vn` | `CAO` (thuộc danh mục QĐ 33/2026) · `TRUNG_BINH` (dễ gây nhầm lẫn vì không biết là AI) · `THAP` · `CAM` (Điều 7) |
| `vai`, `vai_caseco` | `NHA_CUNG_CAP` · `BEN_TRIEN_KHAI` · `CA_HAI` |
| `nghia_vu_eu`, `nghia_vu_vn` | mã trong `du-lieu/nghia-vu.csv`, ví dụ `EU-RM;EU-HO` |
| `quyet_dinh` | `TIEP_TUC` · `TIEP_TUC_CO_DIEU_KIEN` · `DUNG` |

## Bốn câu hỏi để xếp một hệ thống

1. **Có dùng ở EU không?** Nếu không đưa ra thị trường EU và đầu ra không dùng ở EU: `NGOAI_PHAM_VI`.
2. **Có thuộc hành vi bị cấm không?** Điều 5 (EU), Điều 7 (Việt Nam).
3. **Mục đích có nằm trong Phụ lục III (EU) hay danh mục QĐ 33/2026 (Việt Nam) không?** Đọc đúng điểm, đúng lĩnh vực.
4. **Người dùng có thể không biết đang tương tác với AI hay nội dung do AI tạo không?** EU: Điều 50. Việt Nam: mức trung bình.

## Chu trình 1 · EU AI Act (7 phút)
Mở `ngay-08/bac-eu.csv`. Mỗi tình huống E1–E6 trong `du-lieu/tinh-huong-eu.csv`: chọn bậc, ghi căn cứ (ví dụ `Phụ lục III điểm 4(a)`).

```bash
python3 scripts/kiem_bac_eu.py
```

## Chu trình 2 · Luật Trí tuệ nhân tạo Việt Nam (7 phút)
Mở `ngay-08/so-sanh.csv`. Giả sử S1–S3 được triển khai ở cả Việt Nam và EU, và tổ chức tự xây, tự dùng (`CA_HAI`).
Với mỗi hệ thống: bậc EU, mức Việt Nam, căn cứ, và ba mã nghĩa vụ quan trọng nhất mỗi luật.

```bash
python3 scripts/kiem_so_sanh.py
```

## Chu trình 3 · NIST AI RMF (7 phút)
Mở `ngay-08/nist.csv`. Xếp N1–N8 vào `GOVERN` (chính sách, vai trò, văn hóa), `MAP` (bối cảnh, người bị ảnh hưởng),
`MEASURE` (đo, kiểm thử), `MANAGE` (ưu tiên, xử lý, ứng phó).

```bash
python3 scripts/kiem_nist.py
```

## Lab 8 · Ma trận nghĩa vụ (50 phút)

**Bước 1 · Vai (8′).** Đọc 10 thẻ trong `du-lieu/the-tinh-huong.csv`: cột `ai_xay_dung`, `ai_dung`, `thi_truong`. CaseCo là nhà cung cấp khi
xây và đưa hệ thống vào sử dụng dưới tên mình; là bên triển khai khi dùng hệ thống của người khác. Có thể là cả hai.

**Bước 2 · Bậc EU (10′).** Câu 1 đến 4 ở trên. Ghi căn cứ cụ thể.

**Bước 3 · Mức Việt Nam (10′).** Mức cao chỉ khi thuộc danh mục QĐ 33/2026: ghi lĩnh vực. Mức trung bình khi người dùng có thể nhầm.

**Bước 4 · Nghĩa vụ (10′).** Chọn mã theo bậc và vai trong `du-lieu/nghia-vu.csv` (cột `ap_dung`, `vai`). Quyết định tiếp tục hay dừng; nếu có điều kiện, ghi điều kiện.

```bash
python3 scripts/kiem_ma_tran.py
```

Đọc `ket-qua/ma-tran-nghia-vu.md`, nhất là mục **Hai luật xếp rất khác nhau**.

**Bước 5 · Hai ca biên (8′).** `ngay-08/tranh-luan.md`: SafeScore (U02) và phát hiện gian lận (U06). Viết lập luận mạnh nhất cho cả hai phía,
rồi kết luận và câu hỏi cho Pháp chế.

**Bước 6 · Ghi chép và tự kiểm (4′).** `ngay-08/lab-8.md`, rồi `python3 -m labkit`.
