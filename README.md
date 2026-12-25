# Thang_Mani · bộ công cụ tra cứu thầu dao, chỉ khâu nhãn khoa

Kho này dạy Claude **cách đọc** dữ liệu thầu (quy tắc, cấu trúc bảng, công cụ) và chứa **dữ liệu công khai** muasamcong.
Kho đang công khai, nên **không có số liệu nội bộ**: giá, doanh số, khách hàng, đối thủ đều được đọc trực tiếp từ Google Sheets mỗi lần anh hỏi, luôn là số mới nhất.

## Dùng thế nào

1. Mở phiên Claude Code có gắn kho này.
2. Tải lên file danh mục `MMH_Bộ_dữ_liệu_thầu_<ngày>.md` (anh giữ riêng, không đưa lên kho).
3. Hỏi bình thường. Ví dụ:
   - "Bệnh viện nào ở miền Bắc đang dùng dao hãng khác và hợp đồng còn dưới 6 tháng?"
   - "Liệt kê gói NPP miền Bắc đang Pending và tháng dự kiến có kết quả."
   - "Thị phần dao nhãn khoa theo hãng ở Hà Nội từ 2025."
   - "Lịch sử trúng thầu chỉ khâu của Bệnh viện Mắt Trung ương từ 2023."

Claude trả lời kèm nguồn: mã file, tab, số TBMT.

## Trong kho có gì

| Đường dẫn | Nội dung |
|---|---|
| `CLAUDE.md` | Quy tắc bắt buộc cho Claude: bảo mật, quyền truy cập, cách trích xuất |
| `docs/logic-nghiep-vu.md` | Câu hỏi nào đọc file nào, khoá nối, năm tài chính, cách quy năm, mức ưu tiên, lỗi dữ liệu |
| `docs/cau-truc-bang.md` | Tiêu đề thật từng tab (kiểm 25/12/2026) |
| `tools/mmh.py` | Công cụ: đọc danh mục nguồn, tra kết quả trúng thầu công khai, đổi dữ liệu Sheets sang CSV |
| `public-data/muasamcong-2026-10-28/` | Kết quả trúng thầu công khai: nhãn khoa 2.576 dòng, Manipler 106 dòng, quy tắc nhận nhóm |

Tra nhanh dữ liệu công khai, không cần dữ liệu nội bộ:

```bash
python3 -I tools/mmh.py kqtt --nhom MK-DAO --thi-phan
```

```bash
python3 -I tools/mmh.py kqtt --cdt "Mắt Trung ương" --nhom MK-CHI --tu 01/01/2023
```

## Quyền truy cập (kiểm 25/12/2026)

- Đọc được qua kết nối Google Sheets: file thầu 2 NPP, Thị trường thầu, Thông tin thầu MANI, KQTT dao toàn quốc, Tin thầu tổng, Cấu hình dao chỉ MANI, CRM Surgical, Danh mục đăng ký Bộ Y tế.
- **Chưa đọc được**: các thư mục Drive (hồ sơ thầu tự tải, KQTT theo từ khoá, Market Competition, Kho thông số đối thủ). Cần anh gửi link Sheet cụ thể, hoặc kết nối lại Google Drive và tick đủ quyền.
- Chỉ đọc. Claude không sửa file gốc.
- Chỉ anh và Claude dùng. Không có app hay máy chủ chia sẻ dữ liệu.

## Lưu ý

- Dữ liệu công khai đứng ở ngày 28/10/2026. Câu hỏi cần số mới ⇒ Claude đọc Thị trường thầu (cập nhật 2 lần / ngày).
- Cột hãng trong CSV công khai trống ở khoảng 1/4 số dòng dao ⇒ thị phần chính xác hơn khi dùng cột `Hãng (chuẩn hoá)` của Thị trường thầu.
- Thư mục `private/` chứa danh mục ID file, bị chặn commit. Mọi bảng trích xuất cũng để ở đây.
