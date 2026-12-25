# Cấu trúc bảng (tiêu đề thật, kiểm ngày 25/12/2026)

Chỉ ghi TÊN tab, VỊ TRÍ dòng tiêu đề và TÊN cột. Không có số liệu. Thứ tự cột có thể đổi ⇒ luôn dò theo tên.
Mã file (A1, B1…) theo file danh mục anh Thắng giữ; ID file lấy từ `private/nguon.local.json`.

## A1 · Thầu NPP miền Bắc

Tab: `Tender FY66` (chính, ~1.400 dòng) · `Tender FY65` · `Master Hospital name` · `FC_LOG`.
`Tender FY66`: dòng 6 = nhóm cột (Tender informations · Document from MMH · Result of Tender), **dòng 7 = tiêu đề**, dữ liệu từ dòng 8. Đọc từ cột B.

No. · Số thông báo mời thầu · Hospital name · City · Address · Ngày hiệu lực · Ngày hết hạn · Name of tender · Project name ·
The company authorized from distributor · Singed date yyyymmdd · ` l` (= FY, gõ nhầm) · Month · **Product code · Quantity · Price (VND) · Unit** (chào thầu) ·
Result of Tender · Brand · **Product · Quantity · Price (VND) · Unit** (trúng thầu) · Total Amount KVND · Ngày phê duyệt gói thầu ·
Thời gian thực hiện gói thầu (Tháng) · Note · Ten folder · Link document · Check.

## A2 · Thầu NPP miền Nam

Tab: `Tender FY65-67` (chính, ~3.000 dòng) · `Detail1-Win` · `CHECK FY68` · `Tender FY65` · `Master Hospital name` · `FC_LOG`.
`Tender FY65-67`: **dòng 9 = tiêu đề**, dữ liệu từ dòng 10. Giống A1 nhưng cột FY đúng tên `FY`, **không có** cột `Brand` và `Check`.

Kết quả (A1, A2): `Win` · `Fail` · `Cancel` · `Pending`. Một gói nhiều dòng; đuôi `-01`, `-02` vẫn là cùng gói.

## B1 · Thị trường thầu · MMH (tổng hợp tự động)

Tab: `Dashboard · Thị trường` · `Dashboard · Cơ hội` · `MANI đang cung cấp` · `Độ phủ doanh số FY` · `Doanh số FY theo cách chia` · `Hiệu lực hợp đồng` (~13.500 dòng) ·
`Cách đọc` · `Dòng loại khỏi kho` · `Đối chiếu NPP` · `Tổng quan thị trường` · `Mã bệnh viện` · `Mặt hàng` (~4.400) · `Top địa bàn` · `Doanh số theo tháng` · `Bệnh viện × sản phẩm` (~1.600).
Tab `_DashList*` là tab phụ, bỏ qua. Tiêu đề dòng 1.

**Bệnh viện × sản phẩm** (A → AS): Thứ tự · Mức độ ưu tiên · Lý do ưu tiên · Nhóm khách hàng · Bệnh viện · Tỉnh thành · PIC phụ trách · Chuyên khoa · Nhóm sản phẩm ·
Nhu cầu ước tính / năm (cái · sợi) · Cách tính nhu cầu · Phần hãng khác đang giữ / năm (cơ hội tăng thêm) · Hiệu lực đến (sớm nhất) · Còn (tháng) ·
Hãng đang giữ (gói gần nhất) · Nhà thầu trúng (gói gần nhất) · Hành động đề xuất · Sales đã cập nhật (bước · ngày · người) · Cần chú ý ·
Kế hoạch LCNT / TBMT mới (chưa rõ danh mục) · Doanh số MMH đang có (USD / năm) · Đối chiếu NPP · Loại chủ đầu tư · Miền · Mã bệnh viện · Ghi chú nhóm ·
Ngày gói gần nhất · Số TBMT gần nhất · SL gói gần nhất · SL các gói đang hiệu lực (cộng dồn) · Trong đó MANI · SL trúng 12 tháng qua · Thời gian thực hiện (tháng) ·
NPP MMH đã dự (lần) · Trúng · Trượt · Đang mời thầu · NPP đang dự (TBMT) · Số gói đã thấy · Cơ hội / năm theo giá MMH (USD) · Nhu cầu / năm theo giá MMH (USD) ·
Ghi chú (bạn điền) · Mã nhóm · Loại nhu cầu (mã) · Khoá dòng.
Lưu ý: cột `Nhóm sản phẩm` là tên tiếng Việt; mã nhóm ở cột `Mã nhóm` + `Khoá dòng` (vd. `…|NK-TRAM-TAY`). Số viết kiểu `45,226` (dấu phẩy hàng nghìn).

**Mặt hàng** (A → AK): Mã bệnh viện · Bệnh viện (tên mới nhất) · Tên trong nguồn · Tỉnh thành · Miền · PIC phụ trách · Chuyên khoa · Nhóm sản phẩm · Số TBMT ·
Ngày phê duyệt / quyết định · Thời gian thực hiện (tháng) · Nguồn thời gian · Hiệu lực đến · Còn (tháng) · Danh mục hàng hóa · Ký mã hiệu · Hãng · Hàng MANI? ·
Nhà thầu trúng · NPP của MMH · Đơn vị tính · Số lượng (cái / sợi) · Quy đổi · Đơn giá trúng (VND) · Doanh số MMH (USD, chỉ hàng MANI) · Nguồn số lượng ·
Cách nhận mã bệnh viện · Nhà thầu trúng (tên trên hồ sơ) · Đơn giá / cái · sợi (VND) · Hãng (chuẩn hoá) · Nguồn tên hãng · SL / năm (theo hiệu lực HĐ) ·
Giá trị / năm (USD) · Doanh số MMH / năm (USD) · Cách quy năm · Cấu trúc gói · Phần của mặt hàng.

## B2 · Thông tin thầu MANI (tổng hợp tự động, từ 01/09/2026)

Tab: `Cách đọc sổ` · `Trúng thầu MANI` · `NPP của MMH dự thầu` · `Hãng khác trúng (cùng nhóm SP)` · `Đang mời thầu · có hàng MANI`. Tiêu đề dòng 1.

**Trúng thầu MANI**: Chuyên khoa · Nhóm sản phẩm MMH · Miền · Tỉnh thành · PIC phụ trách · Chủ đầu tư · Tên gói thầu · Số TBMT · Hình thức LCNT · Nguồn vốn ·
Loại hợp đồng · Giá gói thầu (VND) · Ngày đăng TBMT · Ngày phê duyệt kết quả · Số quyết định · Mã phần/lô · Tên phần/lô · Danh mục hàng hóa · Ký mã hiệu · Nhãn hiệu ·
Hãng sản xuất · Xuất xứ · Đơn vị tính · Số lượng · Đơn giá trúng (VND) · Thành tiền (VND) · Nhà thầu trúng · NPP của MMH · Hàng MANI? · Thời gian thực hiện (tháng) ·
Hiệu lực HĐ từ (ước tính) · Hiệu lực HĐ đến (ước tính) · Còn hiệu lực? · Tài liệu.
Tab `Đang mời thầu · có hàng MANI`: cột nền vàng = người dùng chọn Dự / Không dự.

## B3 · KQTT dao toàn quốc

Tab chính `Data xử lý`. Dòng 1 = thời gian xuất dữ liệu, **dòng 2 = tiêu đề**, dữ liệu từ dòng 3.
No. · Product Name · Unit · Quantity · Country of Origin · HS Code · Product Code · Brand Label · Manufacturer · Model · Registration / Import License Number ·
Year of Manufacture · Technical Specification · Awarded Unit Price (VND) · KQTT Code (= số TBMT) · Buyer (Hospital / Health Facility) · Procurement Method ·
Award Publication Date · Decision Number · Decision Issue Date · Number of Bidders · Location · Year · Month · Manufacturer_Norm · Region · Price_Tier ·
Province_Clean · Region_by_Distributor · Knife Type (Slit / Stab / Cresent / MVR) · Contract Duration (Month) · Expiration date · check · count.

## B4 · Tin thầu tổng

Tab lớn: `Kết quả trúng thầu` (~35.000) · `Kế hoạch lựa chọn nhà thầu` (~43.000) · `Thông báo mời thầu` (~24.000) · `THEO DÕI · …` (nhiều tab, có tab ~93.000 dòng).
KHÔNG đọc cả tab. Đọc dòng 1 để lấy tiêu đề, rồi đọc từng khúc và lọc.

## C1 · Cấu hình dao, chỉ nhãn khoa MANI

Tab `Copy of Sheet1`, **dòng 3 = tiêu đề**: TT · Tên Thương Mại · Hãng chủ sở hữu · Hãng sản xuất · Nước Sản Xuất · Quy Cách Đóng Gói · ĐVT · Hạn sử dụng ·
Đặc tính kỹ thuật (trải 3 cột J–L) · Giá Kế Hoạch · Tài liệu dẫn chứng · Ảnh dẫn chứng.

## D1 · CRM Surgical

Tab cần: `1. CUSTOMER CODE` · `2. CBC` (người liên hệ) · `3. SALE ORDER` · `6. WEEKLY REPORT` · `Follow up by Account` · `BẢNG GIÁ NPP` · `BẢNG GIÁ NPP - BỆNH VIỆN` · `12. PRODUCT CODE` · `14. TENDER TRACK`.
Tab `_…` là nhật ký hệ thống, bỏ qua. Nhập liệu làm trên app CRM, không ghi thẳng vào Sheet.

**Follow up by Account** (tiêu đề dòng 1): ID dòng · Mã theo dõi (gói) · Kênh · Nhóm · PIC · NPP · Bệnh viện / cơ sở · Tỉnh / thành · Số TBMT (gói gần nhất) ·
Tình hình hiện tại · Loại sản phẩm · Nhóm SP · Mã SP · SL (cả gói) · Hiệu lực gói (tháng) · Bắt đầu (tháng) · Hết hiệu lực (tháng) · SL / tháng ·
Đơn giá NPP (VND / cái) · Doanh số / tháng (VND) · Số tháng trong FY · SL trong FY · Doanh số FY (VND) · Tính vào dự báo · Giai đoạn bán hàng ·
Tiến độ (phía BV) · Cấu hình · Hãng đề xuất · Tiêu chí ưu tiên · Cơ hội · Ghi chú · Ngày dự kiến (mốc tiếp).
Số viết kiểu `142.000` (dấu chấm hàng nghìn), tháng kiểu `04/2026` hoặc `4/2026`.

## E4 · Danh mục hàng đăng ký Bộ Y tế

Tab: `Top 20 nhãn khoa` · `Top 20 nha khoa` · `Danh mục hồ sơ` (~2.000) · `Theo hãng` · `Theo loại sản phẩm` · `Nhật ký cập nhật` · `Nguồn và lưu ý`.

## E2 · Kho thông số đối thủ (chưa đọc được bằng connector, cấu trúc theo file danh mục)

Tab: `HÃNG` · `CHỨNG NHẬN` · `THÔNG SỐ` · `MÃ` · `TÀI LIỆU` · `TIÊU CHÍ` · `ĐÁP ỨNG`. Nối bằng Hãng + Nhóm. Luôn dẫn cột Nguồn (URL) khi trích.

## F · CSV công khai (`public-data/muasamcong-2026-10-28/`)

`KQTT_Nhan_khoa.csv` (2.576 dòng: MK-DAO 1.435 · MK-CHI 1.067 · MK-KEP 54 · MK-TROCAR 18 · MK-MOC-BE 2) · `KQTT_Ngoai_khoa_Manipler.csv` (106) · `kqtt_rules.csv` (quy tắc nhận nhóm).
Cột: Tên thiết bị, vật tư y tế · Đơn vị tính · Khối lượng · Xuất xứ · Mã HS · Kỹ mã hiệu · Nhãn hiệu · Hãng sản xuất · Chủng loại (model) · Số lưu hành… ·
Năm sản xuất · Cấu hình, tính năng kỹ thuật cơ bản · Đơn giá trúng thầu · Mã định danh NT trúng thầu · Tên NT trúng thầu · Mã TBMT · Mã định danh CĐT · Tên CĐT ·
Hình thức LCNT · Ngày đăng tải KQLCNT · Số quyết định · Ngày ban hành quyết định · Số nhà thầu tham dự · Địa điểm · chuyen_khoa · nhom_sp_mmh · ten_nhom ·
nhom_khop_khac · hang_mani · tu_khoa_nguon · so_file_nguon · ban_sao_thu · khoa_dong.
Đơn giá kiểu `8.000.000`, ngày kiểu `dd/mm/yyyy`, file có BOM (`utf-8-sig`).
