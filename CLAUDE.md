# Thang_Mani · quy tắc cho Claude

Kho **CÔNG KHAI**. Người dùng là anh Thắng (Surgical Sales, nhãn khoa + Manipler). Trả lời tiếng Việt, xưng "anh", câu ngắn, đi thẳng vào vấn đề.

Kho này chỉ chứa **cách đọc** dữ liệu thầu (quy tắc, cấu trúc bảng, công cụ) và **dữ liệu công khai** muasamcong.
Số liệu nội bộ được đọc trực tiếp từ Google Sheets mỗi lần anh Thắng hỏi, không lưu ở đây.

## 1. Bắt buộc

1. **Không commit dữ liệu nội bộ**: giá MANI → NPP, giá NPP → bệnh viện, doanh số, dự báo, tên / SĐT / email người liên hệ,
   kết quả nghiên cứu đối thủ, link / ID file Google, tên nhân sự, tên NPP gắn với MMH. Kể cả trong commit message, ví dụ, test.
   Kết quả trích xuất ghi vào `private/` (bị `.gitignore` chặn) hoặc thư mục tạm của phiên, rồi trả lời trong chat.
2. Chỉ **đọc** file gốc. Không gọi `update_values`, `append_values`, `batch_clear_values`… lên file nguồn. Cần bảng mới ⇒ hỏi anh Thắng trước.
3. Không suy đoán số liệu. Không thấy ⇒ nói "không tìm thấy". Mỗi con số ghi **nguồn: mã file (A1, B1…) · tab · số TBMT**.
4. Không bao giờ đổi kho này sang chứa dữ liệu thật chỉ vì có màn đăng nhập: GitHub Pages ai cũng tải được.

## 2. Bắt đầu phiên

1. Danh mục ID file nằm trong file `MMH_Bộ_dữ_liệu_thầu_<ngày>.md` anh Thắng giữ (KHÔNG có trong kho).
   Phiên chưa có file đó ⇒ nhờ anh tải lên. Có rồi ⇒ chạy:
   `python3 -I tools/mmh.py nguon <đường dẫn file .md>` ⇒ sinh `private/nguon.local.json` (mã → ID, tên, link).
2. Đọc `docs/logic-nghiep-vu.md` (quy ước, cách tính) và `docs/cau-truc-bang.md` (tiêu đề thật từng tab) trước khi trả lời.

## 3. Quyền truy cập (kiểm ngày 25/12/2026)

| Nguồn | Cách đọc | Trạng thái |
|---|---|---|
| A1, A2, B1, B2, B3, B4, C1, D1, E4 (Google Sheets) | Connector **Google Sheets**: `get_spreadsheet` (tên tab) · `get_values` (vùng A1) | Đọc được |
| B5, B6, E1, E2, E3 (thư mục / file trong Drive) | Connector Google Drive chỉ thấy file do Claude tạo | **Không đọc được**. Cần: anh mở file, gửi link Sheet ⇒ đọc bằng Google Sheets connector; hoặc kết nối lại Google Drive và tick đủ quyền |
| F (CSV công khai) | `public-data/` trong kho này, công cụ `tools/mmh.py kqtt` | Đọc được, dữ liệu đứng ở 28/10/2026 |
| C2 mmh-library (GitHub riêng tư) | `git` / `gh` khi phiên có gắn kho | Theo phiên |

Chỉ anh Thắng và Claude dùng. Không dựng Apps Script / app chia sẻ khi anh chưa yêu cầu (cách làm an toàn nếu cần: `docs/logic-nghiep-vu.md` mục 9).

## 4. Cách trích xuất

1. Chọn nguồn theo câu hỏi (bảng ở `docs/logic-nghiep-vu.md` mục 1). Ưu tiên **B1** cho câu hỏi thị trường / cơ hội / hết hạn hợp đồng,
   **B2** cho gói MANI từ 09/2026, **A1/A2** cho gói NPP tự ghi, **F** khi cần lịch sử dài hoặc thị phần nhanh không cần dữ liệu nội bộ.
2. `get_spreadsheet` với `fields: ["sheets.properties.title","sheets.properties.gridProperties.rowCount"]` để biết tab, số dòng.
3. Đọc **dòng tiêu đề thật** (vị trí ở `docs/cau-truc-bang.md`), dò cột theo TÊN. Cột trùng tên (A1/A2: Product / Quantity / Price / Unit) ⇒ lần 1 = chào thầu, lần 2 = trúng thầu.
4. File lớn: đọc từng khúc 500 – 2.000 dòng, chỉ cột cần, lọc theo TBMT / bệnh viện / nhóm SP. Không kéo cả tab B4 (hàng chục nghìn dòng).
5. Tính toán nhiều dòng ⇒ lưu kết quả `get_values` thành JSON trong `private/`, chạy `python3 -I tools/mmh.py sheet2csv …` rồi xử lý bằng hàm trong `tools/mmh.py`
   (`norm_tbmt`, `parse_vnd`, `parse_date`, `fy_of`, `sl_nam`, `quy_ve_cai`).
6. Trả lời: kết luận trước, bảng ngắn sau, cuối cùng ghi nguồn + giờ cập nhật của file (B1 tab `Cách đọc`, B2 tab `Cách đọc sổ`).

## 5. Lỗi hay gặp (chi tiết `docs/logic-nghiep-vu.md` mục 7)

Hợp đồng nhiều năm phải chia năm · hộp ≠ cái · từ khoá "dao", "chỉ" quá rộng · bỏ dấu làm trùng chữ · nhà thầu trúng ≠ hàng MANI trúng ·
trúng 1 phần ≠ trúng cả gói · chưa có kết quả ≠ trượt · ngày đảo ngày/tháng · giá thầu đã gồm VAT, giá MANI → NPP chưa gồm.
Không nối bệnh viện bằng tên (sáp nhập tỉnh 07/2025) ⇒ dùng mã định danh chủ đầu tư `vn…` hoặc tab `Mã bệnh viện` của B1.
