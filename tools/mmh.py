#!/usr/bin/env python3
"""Công cụ đọc dữ liệu thầu cho Claude và anh Thắng.

Lệnh:
  nguon <file .md danh mục>       Lấy mã file → ID từ file danh mục, ghi private/nguon.local.json (không commit).
  kqtt [lọc] [--thi-phan] [--csv]  Tra kết quả trúng thầu công khai (public-data/, xuất 28/10/2026).
  sheet2csv <json> <csv> --tieu-de N
                                   Đổi kết quả get_values (Google Sheets connector) đã lưu thành CSV,
                                   dò dòng tiêu đề, đặt tên cột trùng thành "Tên", "Tên #2".

Chạy: python3 -I tools/mmh.py <lệnh> --help
Hàm dùng lại: norm_tbmt, parse_vnd, parse_date, fy_of, quy_of, sl_nam, quy_ve_cai, chuan_hang, header_index.
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public-data" / "muasamcong-2026-10-28"
PRIVATE = ROOT / "private"
NGAY_XUAT_F = "28/10/2026"

# ---------------------------------------------------------------- chuẩn hoá


def norm_tbmt(s: str) -> str:
    """'IB2600110532 -01' ⇒ 'IB2600110532'. Bỏ khoảng trắng, viết hoa, bỏ đuôi -00/-01…"""
    s = re.sub(r"\s+", "", str(s or "")).upper()
    return re.sub(r"-\d{1,3}$", "", s)


def parse_vnd(s) -> float | None:
    """'8.000.000' / '8,000,000' / '248000' / '45,226' ⇒ số. Rỗng / không đọc được ⇒ None."""
    if s is None:
        return None
    t = str(s).strip().replace("\u00a0", "").replace(" ", "")
    t = re.sub(r"(VND|VNĐ|đ|USD)$", "", t, flags=re.I)
    if not t:
        return None
    if re.fullmatch(r"-?\d{1,3}([.,]\d{3})+", t):  # dấu ngăn nghìn
        t = re.sub(r"[.,]", "", t)
    elif re.fullmatch(r"-?\d+,\d+", t):  # phẩy thập phân kiểu VN
        t = t.replace(",", ".")
    else:
        t = t.replace(",", "")
    try:
        return float(t)
    except ValueError:
        return None


def parse_date(s, thang_doi_chieu: str | None = None) -> dt.date | None:
    """Đọc dd/mm/yyyy, yyyy-mm-dd, yyyymmdd. Có thang_doi_chieu ('202309' hoặc '09/2023')
    thì sửa ngày bị đảo ngày/tháng cho khớp tháng đó."""
    t = str(s or "").strip()
    if not t:
        return None
    d = None
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2}).*", t)
    if m:
        y, mo, da = map(int, m.groups())
    else:
        m = re.fullmatch(r"(\d{1,2})[/.-](\d{1,2})[/.-](\d{4}).*", t)
        if m:
            da, mo, y = map(int, m.groups())
        else:
            m = re.fullmatch(r"(\d{4})(\d{2})(\d{2})", t)
            if not m:
                return None
            y, mo, da = map(int, m.groups())
    if thang_doi_chieu:
        mm = re.fullmatch(r"(\d{4})(\d{2})", thang_doi_chieu.strip()) or None
        ref = int(mm.group(2)) if mm else None
        if ref is None:
            mm = re.fullmatch(r"(\d{1,2})/(\d{4})", thang_doi_chieu.strip())
            ref = int(mm.group(1)) if mm else None
        if ref and mo != ref and da == ref:
            da, mo = mo, da
    if mo > 12 and da <= 12:
        da, mo = mo, da
    try:
        d = dt.date(y, mo, da)
    except ValueError:
        return None
    return d


def fy_of(d: dt.date) -> int:
    """FY từ T9 đến hết T8. 09/2026 ⇒ 68."""
    return (d.year + (1 if d.month >= 9 else 0)) - 1959


def quy_of(d: dt.date) -> str:
    """Q1 T9–T11 · Q2 T12–T2 · Q3 T3–T5 · Q4 T6–T8."""
    return "Q" + str(((d.month - 9) % 12) // 3 + 1)


def sl_nam(sl: float, thang: float | None) -> float:
    """SL / năm = SL × 12 ÷ thời gian HĐ; HĐ ≤ 12 tháng hoặc chưa rõ ⇒ giữ nguyên (không nhân lên)."""
    if not thang or thang <= 12:
        return sl
    return sl * 12 / thang


QUY_CACH = {"MK-DAO": 6, "MK-CHI": 12}  # giả định khi hồ sơ không ghi quy cách


def quy_ve_cai(sl: float, dvt: str, nhom: str) -> tuple[float, str]:
    """Trả (SL theo cái / sợi, ghi chú quy đổi)."""
    u = bo_dau(dvt).strip()
    if "hop" in u.split("/")[0] and nhom in QUY_CACH:
        n = QUY_CACH[nhom]
        return sl * n, f"hộp × {n} (giả định)"
    return sl, ""


def bo_dau(s: str) -> str:
    s = unicodedata.normalize("NFD", str(s or "").lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").replace("đ", "d")


HANG = [  # (tên chuẩn, mẫu tìm trong Hãng sản xuất / Nhãn hiệu, không dấu)
    ("MANI", r"\bmani\b"),
    ("Alcon", r"alcon"),
    ("Surgistar", r"surgistar"),
    ("Aurolab", r"aurolab"),
    ("CPT", r"\bcpt\b"),
    ("SMI", r"\bsmi\b"),
    ("Oasis", r"oasis"),
    ("Iscon", r"iscon"),
    ("Rumex", r"rumex"),
    ("USM Healthcare", r"usm"),
    ("Kai", r"\bkai\b"),
    ("Feather", r"feather"),
    ("Orion", r"orion"),
    ("Ethicon (J&J)", r"ethicon|johnson"),
    ("B. Braun", r"braun"),
    ("Ophtechnics", r"ophtechnics"),
    ("Integra", r"integra"),
    ("Huaian Angel", r"huaian angel"),
    ("Huaian Helen", r"huaian helen"),
    ("Heil Pharma", r"heil"),
    ("Devine Meditech", r"devine"),
    ("Dogsan", r"dogsan"),
    ("Trillium", r"trillium"),
    ("Shandong Haidike", r"haidike"),
    ("Beaver-Visitec (BVI)", r"beaver|visitec|\bbvi\b"),
    ("Sharpoint", r"sharpoint|surgical specialties"),
    ("Madhu", r"madhu"),
    ("Accutome", r"accutome"),
    ("Diamatrix", r"diamatrix"),
    ("D.O.R.C.", r"d\.?o\.?r\.?c|dutch ophthalmic"),
    ("Bausch & Lomb", r"bausch"),
    ("Kollsut", r"kollsut"),
    ("FCI", r"\bfci\b"),
    ("Meril", r"meril"),
]


def chuan_hang(hang_sx: str, nhan_hieu: str = "", hang_mani: str = "", ten_hang: str = "") -> str:
    """Hãng chuẩn hoá: cột hang_mani ⇒ Hãng sản xuất ⇒ Nhãn hiệu ⇒ tên thương mại trong tên hàng."""
    if str(hang_mani).strip().lower() == "có":
        return "MANI"
    for txt in (hang_sx, nhan_hieu, ten_hang):
        t = bo_dau(txt)
        for ten, mau in HANG:
            if re.search(mau, t):
                return ten
    raw = (hang_sx or "").strip()
    return raw if raw and bo_dau(raw) not in ("viet nam", "") else "(không ghi hãng)"


def header_index(row: list[str]) -> dict[str, int]:
    """Tên cột → vị trí. Tên trùng: lần 2 thành 'Tên #2' (A1/A2: Product/Quantity/Price/Unit #2 = trúng thầu)."""
    out, seen = {}, collections.Counter()
    for i, h in enumerate(row):
        k = re.sub(r"\s+", " ", str(h or "")).strip()
        if not k:
            continue
        seen[k] += 1
        out[k if seen[k] == 1 else f"{k} #{seen[k]}"] = i
    return out


# ---------------------------------------------------------------- lệnh nguon

LINK = re.compile(r"\|\s*([A-F]\d)\s*\|\s*\*\*(.+?)\*\*(.*?)\|.*?\]\((https://[^)]+)\)")


def cmd_nguon(a):
    md = Path(a.file).read_text(encoding="utf-8")
    out = {}
    for line in md.splitlines():
        m = LINK.search(line)
        if not m:
            continue
        ma, ten, them, url = m.groups()
        sid = re.search(r"/d/([\w-]+)", url) or re.search(r"/folders/([\w-]+)", url)
        out[ma] = {
            "ten": (ten + them).strip(" ,"),
            "loai": "sheet" if "spreadsheets" in url else ("folder" if "folders" in url else "web"),
            "id": sid.group(1) if sid else "",
            "url": url,
        }
    PRIVATE.mkdir(exist_ok=True)
    p = PRIVATE / "nguon.local.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Đã ghi {len(out)} nguồn vào {p.relative_to(ROOT)} (không commit):")
    for k, v in out.items():
        print(f"  {k:3} {v['loai']:6} {v['ten'][:60]}")


# ---------------------------------------------------------------- lệnh kqtt

FILES = {"nhan": "KQTT_Nhan_khoa.csv", "manipler": "KQTT_Ngoai_khoa_Manipler.csv"}


def doc_kqtt(nguon: str):
    rows = []
    for key in (FILES if nguon == "tat-ca" else [nguon]):
        with open(PUBLIC / FILES[key], encoding="utf-8-sig", newline="") as f:
            rows += list(csv.DictReader(f))
    for r in rows:
        r["_hang"] = chuan_hang(r.get("Hãng sản xuất", ""), r.get("Nhãn hiệu", ""), r.get("hang_mani", ""),
                               r.get("Tên thiết bị, vật tư y tế", ""))
        r["_ngay"] = parse_date(r.get("Ngày đăng tải KQLCNT") or r.get("Ngày ban hành quyết định"))
        sl = parse_vnd(r.get("Khối lượng")) or 0
        r["_sl"], r["_quydoi"] = quy_ve_cai(sl, r.get("Đơn vị tính", ""), r.get("nhom_sp_mmh", ""))
        gia = parse_vnd(r.get("Đơn giá trúng thầu"))
        r["_gia_cai"] = (gia * sl / r["_sl"]) if (gia and r["_sl"]) else gia
        r["_gt"] = (gia or 0) * sl
        r["_tbmt"] = norm_tbmt(r.get("Mã TBMT", ""))
    return rows


def khop(gt: str, mau: str | None) -> bool:
    if not mau:
        return True
    g = str(gt or "").lower()
    m = mau.lower()
    return m in g or bo_dau(m) == m and m in bo_dau(g)  # có dấu so có dấu; gõ không dấu mới so không dấu


def cmd_kqtt(a):
    rows = doc_kqtt(a.nguon)
    tu = parse_date(a.tu) if a.tu else None
    den = parse_date(a.den) if a.den else None
    kq = [
        r for r in rows
        if khop(r.get("Tên CĐT"), a.cdt)
        and khop(r.get("Địa điểm"), a.tinh)
        and khop(r["_hang"], a.hang)
        and (not a.nhom or r.get("nhom_sp_mmh", "").upper() == a.nhom.upper())
        and khop(r.get("Tên thiết bị, vật tư y tế"), a.ten)
        and (not a.tbmt or r["_tbmt"] == norm_tbmt(a.tbmt))
        and (not a.ma_cdt or r.get("Mã định danh CĐT", "").strip() == a.ma_cdt)
        and (not tu or (r["_ngay"] and r["_ngay"] >= tu))
        and (not den or (r["_ngay"] and r["_ngay"] <= den))
    ]
    kq.sort(key=lambda r: r["_ngay"] or dt.date.min, reverse=True)
    print(f"Nguồn: kết quả trúng thầu công khai muasamcong, xuất {NGAY_XUAT_F} · {len(kq)} / {len(rows)} dòng khớp")
    if a.thi_phan:
        sl, gt, goi = collections.Counter(), collections.Counter(), collections.defaultdict(set)
        for r in kq:
            sl[r["_hang"]] += r["_sl"]
            gt[r["_hang"]] += r["_gt"]
            goi[r["_hang"]].add(r["_tbmt"])
        tong_sl, tong_gt = sum(sl.values()) or 1, sum(gt.values()) or 1
        print(f"{'Hãng':28} {'SL (cái·sợi)':>13} {'%SL':>6} {'Giá trị (tr đ)':>15} {'%GT':>6} {'Số gói':>7}")
        for h, v in sl.most_common(a.top):
            print(f"{h[:28]:28} {v:13,.0f} {v / tong_sl:6.1%} {gt[h] / 1e6:15,.1f} {gt[h] / tong_gt:6.1%} {len(goi[h]):7}")
        print("SL gồm hợp đồng nhiều năm, chưa quy về 1 năm (CSV không có thời gian thực hiện).")
        return
    cot = ["_ngay", "Tên CĐT", "Địa điểm", "nhom_sp_mmh", "Tên thiết bị, vật tư y tế", "Kỹ mã hiệu", "_hang",
           "_sl", "Đơn vị tính", "_gia_cai", "_quydoi", "Tên NT trúng thầu", "Mã TBMT", "Mã định danh CĐT"]
    ten = ["Ngày", "Chủ đầu tư", "Địa điểm", "Nhóm", "Mặt hàng", "Mã", "Hãng", "SL (cái·sợi)", "ĐVT gốc",
           "Đơn giá / cái (VND)", "Quy đổi", "Nhà thầu trúng", "Số TBMT", "Mã CĐT"]
    if a.csv:
        out = open(a.csv, "w", encoding="utf-8-sig", newline="")
        w = csv.writer(out)
        w.writerow(ten)
        for r in kq:
            w.writerow([r[c].strftime("%d/%m/%Y") if c == "_ngay" and r[c] else r.get(c, "") for c in cot])
        out.close()
        print(f"Đã ghi {a.csv}")
        return
    for r in kq[: a.top]:
        ngay = r["_ngay"].strftime("%d/%m/%Y") if r["_ngay"] else "?"
        gia = f"{r['_gia_cai']:,.0f}" if r["_gia_cai"] else "?"
        print(f"{ngay} | {r.get('Tên CĐT', '')[:40]} | {r.get('Tên thiết bị, vật tư y tế', '')[:45]} | {r.get('Kỹ mã hiệu', '')[:18]} | "
              f"{r['_hang']} | {r['_sl']:,.0f} | {gia} đ | {r.get('Tên NT trúng thầu', '')[:30]} | {r.get('Mã TBMT', '')}")
    if len(kq) > a.top:
        print(f"… còn {len(kq) - a.top} dòng (--top N hoặc --csv)")


# ---------------------------------------------------------------- lệnh sheet2csv


def cmd_sheet2csv(a):
    data = json.loads(Path(a.json).read_text(encoding="utf-8"))
    values = data.get("values") or data.get("content", {}).get("values") or data
    hdr_i = a.tieu_de - a.dong_dau
    idx = header_index(values[hdr_i])
    names = sorted(idx, key=idx.get)
    with open(a.csv, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(names)
        n = 0
        for row in values[hdr_i + 1:]:
            if not any(str(c).strip() for c in row):
                continue
            w.writerow([row[idx[k]] if idx[k] < len(row) else "" for k in names])
            n += 1
    print(f"{n} dòng, {len(names)} cột ⇒ {a.csv}")


# ---------------------------------------------------------------- main


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="lenh", required=True)

    n = sp.add_parser("nguon", help="đọc file danh mục .md ⇒ private/nguon.local.json")
    n.add_argument("file")
    n.set_defaults(fn=cmd_nguon)

    k = sp.add_parser("kqtt", help="tra kết quả trúng thầu công khai")
    k.add_argument("--nguon", choices=["nhan", "manipler", "tat-ca"], default="nhan")
    k.add_argument("--cdt", help="tên chủ đầu tư chứa chữ này")
    k.add_argument("--ma-cdt", help="mã định danh chủ đầu tư vn…")
    k.add_argument("--tinh", help="địa điểm chứa chữ này")
    k.add_argument("--hang", help="hãng (chuẩn hoá) chứa chữ này, vd. MANI, Alcon")
    k.add_argument("--nhom", help="MK-DAO, MK-CHI, MK-KEP, MK-MOC-BE, MK-TROCAR, NG-MANIPLER")
    k.add_argument("--ten", help="tên mặt hàng chứa chữ này")
    k.add_argument("--tbmt")
    k.add_argument("--tu", help="từ ngày dd/mm/yyyy")
    k.add_argument("--den", help="đến ngày dd/mm/yyyy")
    k.add_argument("--thi-phan", action="store_true", help="thị phần theo hãng")
    k.add_argument("--top", type=int, default=30)
    k.add_argument("--csv", help="ghi kết quả ra file CSV (để trong private/)")
    k.set_defaults(fn=cmd_kqtt)

    s = sp.add_parser("sheet2csv", help="kết quả get_values (JSON) ⇒ CSV")
    s.add_argument("json")
    s.add_argument("csv")
    s.add_argument("--tieu-de", type=int, required=True, help="số dòng tiêu đề trong Sheet (A1: 7, A2: 9, B3: 2, C1: 3, còn lại 1)")
    s.add_argument("--dong-dau", type=int, default=1, help="dòng Sheet ứng với phần tử đầu của values (vd. đọc từ A6 ⇒ 6)")
    s.set_defaults(fn=cmd_sheet2csv)

    a = p.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
