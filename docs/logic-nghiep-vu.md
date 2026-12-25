# Logic nghiệp vụ dữ liệu thầu

Tài liệu này mô tả CÁCH ĐỌC và CÁCH TÍNH. Không chứa số liệu nội bộ, không chứa link file.

## 1. Câu hỏi nào ⇒ đọc nguồn nào

| Câu hỏi | Nguồn chính | Đối chiếu |
|---|---|---|
| Bệnh viện nào sắp hết hợp đồng, hãng nào đang giữ, nhu cầu / năm, mức ưu tiên | B1 · `Bệnh viện × sản phẩm` | B1 · `Mặt hàng` |
| Gói MANI trúng, NPP của MMH dự, hãng khác trúng cùng nhóm (từ 01/09/2026) | B2 (4 tab) | B1 |
| Gói NPP miền Bắc / miền Nam tự ghi: Pending / Win / Fail, mã MANI chào, giá chào | A1 `Tender FY66` / A2 `Tender FY65-67` | B2, B1 · `Đối chiếu NPP` |
| Lịch sử dao nhãn khoa mọi hãng từ 01/2023 | B3 `Data xử lý` | F |
| Kế hoạch LCNT, mời thầu, kết quả của chủ đầu tư | B4 | B1 cột `Kế hoạch LCNT / TBMT mới` |
| Thông số dao, chỉ MANI theo IFU / catalogue | C1, C2 | |
| Người liên hệ, đơn hàng, dự báo theo bệnh viện × mã | D1 (`2. CBC`, `3. SALE ORDER`, `Follow up by Account`) | |
| Hồ sơ đăng ký Bộ Y tế của hãng / nhà thầu | E4 | |
| Thông số đối thủ, tiêu chí đáp ứng | E2 (cần anh gửi link, xem CLAUDE.md mục 3) | |
| Thị phần nhanh, lịch sử dài, không cần dữ liệu nội bộ | F (`public-data/`) | |

Khi file NPP (A1/A2) lệch kết quả muasamcong ⇒ **tin muasamcong** (B1, B2, B3, F).
B1 lấy số lượng CHỈ từ kết quả trúng thầu; file NPP chỉ dùng khi gói chưa có kết quả; Follow up by Account của Sales KHÔNG dùng cho số liệu thị trường.

## 2. Khoá nối

| Nối | Khoá |
|---|---|
| Gói thầu giữa mọi file | Số TBMT: bỏ khoảng trắng, viết hoa, bỏ đuôi `-00`, `-01`… (`norm_tbmt`) |
| Bệnh viện giữa các nguồn thầu | Mã định danh chủ đầu tư `vn` + mã số thuế. Không có ⇒ tab `Mã bệnh viện` của B1 (mọi cách viết tên) |
| Bệnh viện thầu ↔ khách CRM | Cột mã khách CRM ở tab `Mã bệnh viện` của B1 |
| Sản phẩm MANI | Mã: MST, MSL, MCU, MVR, MRS, MGL, MDP… = dao · mã số (vd. 1406) = chỉ khâu |
| Hãng đối thủ | `Hãng (chuẩn hoá)` (B1 · Mặt hàng) ↔ cột Hãng (E2) |
| Các tab của E2 | cặp **Hãng + Nhóm** |

Không nối bệnh viện chỉ bằng tên: nhiều bệnh viện đổi tên sau sáp nhập tỉnh 07/2025, "Bệnh viện Mắt" là tên của nhiều nơi.

## 3. Năm tài chính

FY từ tháng 9 đến hết tháng 8. FY68 = 09/2026 – 08/2027. Q1 = T9–T11, Q2 = T12–T2, Q3 = T3–T5, Q4 = T6–T8.
Công thức: năm kết thúc FY = năm + 1 nếu tháng ≥ 9, ngược lại = năm; `FY = năm kết thúc − 1959` (09/2026 ⇒ 2027 − 1959 = FY68). Dùng hàm `fy_of()`.

## 4. Cách tính (theo B1 · tab `Cách đọc`)

- **Quy về 1 năm**: SL / năm = SL trúng × 12 ÷ thời gian thực hiện HĐ (tháng). HĐ ≤ 12 tháng hoặc chưa rõ ⇒ tính 1 năm, **không nhân lên**. Giá trị / năm cùng cách. Hàm `sl_nam()`.
- **Hiệu lực**: chỉ theo số thật (trang gói muasamcong, biên bản, file NPP, B3). Không có ⇒ để trống, không tính "còn bao nhiêu tháng".
  B2: hiệu lực là ƯỚC TÍNH = ngày phê duyệt kết quả + thời gian thực hiện.
- **Nhu cầu / cơ hội** tính bằng SỐ LƯỢNG (cái · sợi / năm). "Phần hãng khác đang giữ" = nhu cầu − phần MANI.
- **Doanh số MMH (USD)**: chỉ cho hàng MANI đang cung cấp và gói NPP của MMH đang dự. Nhãn / ngoại khoa = SL × giá MANI → NPP theo mã; tỷ giá cố định 26.000 VND / USD.
- **Cấu trúc gói**: mỗi phần 1 mặt hàng · có phần gồm nhiều mặt hàng (phải chào đủ cả phần) · cả gói 1 phần.

## 5. Nhóm khách hàng và mức ưu tiên (B1)

Nhóm: Đang cung cấp · Đang mời thầu – có sản phẩm này · NPP của MMH đang dự – chờ kết quả · Có kế hoạch LCNT / TBMT mới – chưa rõ danh mục ·
Đã ra thầu – NPP của MMH trượt · Đã ra thầu – NPP của MMH không dự · Chưa ra thầu (HĐ gói gần nhất đã hết).

Ưu tiên: 1 Rất cao (đang mời thầu / có KH LCNT mới / HĐ hết hoặc còn ≤ 3 tháng) · 2 Cao (3–6 tháng) · 3 Trung bình (6–12) · 4 Thấp (> 12) · 5 Chờ kết quả · 6 Cần xác minh hiệu lực.
Cùng mức ⇒ nhu cầu / năm lớn trước.

## 6. Mã nhóm sản phẩm Surgical và bước theo dõi thầu

`MK-DAO` dao nhãn khoa · `MK-CHI` chỉ khâu nhãn khoa · `MK-KEP` kìm vi phẫu · `MK-MOC-BE` móc mở vùng bè · `MK-TROCAR` trocar cắt dịch kính · `NG-MANIPLER` ghim da, kìm đính da.

Bước: 1 Chưa tiếp cận · 2 Đã giới thiệu tới chuyên môn · 3 Đang xây cấu hình · 4 Đã gửi báo giá · 5 Đang dự thầu · 6 Duy trì sau trúng thầu · 7 Đã trúng thầu · 8 Trượt thầu · 9 Tạm dừng · 10 Không tham dự.
Tư nhân: 11 Giới thiệu · 12 Demo · 13 Đề xuất từ chuyên môn · 14 Ký hợp đồng mua sắm · 15 Sử dụng hàng. Bước 5, 7, 8 hệ thống tự ghi.

D1 · `Follow up by Account` cột Nhóm: ① hợp đồng đang chạy · ② duy trì (gói kế tiếp) · ③ mở mới · Đang dự thầu · Tư nhân.

## 7. Lỗi dữ liệu hay gặp

1. Hợp đồng nhiều năm: gói 24 tháng không phải doanh số 1 năm.
2. Hộp và cái: dao thường 6 cái / hộp, chỉ khâu 12 sợi / hộp ⇒ quy về cái / sợi trước khi so giá (`quy_ve_cai`, ghi rõ là quy đổi giả định nếu hồ sơ không ghi quy cách).
3. Từ khoá rộng: "dao" gồm dao mổ thường, dao điện; "chỉ" gồm chỉ định, chỉ số ⇒ dùng nhóm đã phân loại (`nhom_sp_mmh`, `Nhóm sản phẩm`).
4. Bỏ dấu: "mắt", "mặt", "mật" ⇒ "mat". So chữ có dấu trước.
5. Nhà thầu trúng ≠ hàng MANI trúng ⇒ xem cột hãng từng mặt hàng.
6. Gói nhiều phần: trúng 1 phần ≠ trúng cả gói.
7. Kết quả đăng chậm: không thấy ⇒ ghi "chưa có", không ghi "trượt".
8. Ngày đảo ngày / tháng ở dòng cũ ⇒ đối chiếu cột Month (A1/A2) hoặc Month (B3).
9. Giá trúng thầu và giá NPP → bệnh viện đã gồm VAT; giá MANI → NPP chưa gồm VAT.
10. A1/A2 có dòng không phải hàng MANI (thủy tinh thể…) ⇒ lọc theo mã sản phẩm trước khi cộng.
11. A1: tiêu đề cột FY bị gõ nhầm thành ` l` (cột M). A1 có cột `Brand` ở phần kết quả, A2 không có ⇒ dò cột theo tên, đừng dùng vị trí.

## 8. Cập nhật của nguồn

- B1 dựng lại tự động 2 lần / ngày (sáng và trưa); giờ dựng ghi ở tab `Cách đọc`, dòng "Cập nhật".
- B2 tự cập nhật, giờ ở tab `Cách đọc sổ`.
- B3 cập nhật tay (dòng 1 ghi thời gian xuất), phần từ giữa 2026 có thể thiếu.
- F đứng ở 28/10/2026, không tự cập nhật.

## 9. Nếu sau này cần app hoặc chia sẻ cho người khác

Kho này chỉ chứa giao diện. Dữ liệu nội bộ đi qua Apps Script **chỉ đọc**, triển khai *Execute as: Me*, *Who has access: Anyone within MANI Medical Hanoi* (không chọn "Anyone"),
chỉ trả đúng cột cần, lưu đệm 10–30 phút. Kiểm bằng cửa sổ ẩn danh: còn thấy dữ liệu ⇒ đang lộ, tắt ngay. Trước khi làm app mới, xem các app MMH đã có (Tender Result, Tender Map, Theo dõi gói thầu, CRM).
