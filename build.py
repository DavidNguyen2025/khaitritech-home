"""Sinh trang khaitritech.com (vi / en / zh-hant) từ một nguồn nội dung duy nhất.

Chạy:  python build.py            -> ghi ra thư mục dist/
Chỉ dùng thư viện chuẩn của Python. Sửa CONFIG và T bên dưới rồi chạy lại.
"""
from __future__ import annotations

import shutil
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "src"
DIST = HERE / "dist"

# --------------------------------------------------------------------------
# THÔNG TIN CÔNG TY — để trống thì trang hiện nhãn vàng "cần bổ sung".
# Không điền thông tin giả: khách sẽ liên hệ theo đúng các dòng này.
# --------------------------------------------------------------------------
CONFIG = {
    "site_url": "https://khaitritech.com",
    "legal_name": "",   # tên pháp nhân đầy đủ, ví dụ "Công ty TNHH ..."
    "tax_code": "",     # mã số thuế
    "address": "",      # địa chỉ trụ sở
    "email": "",        # email nhận liên hệ / đăng ký demo
    "phone": "",        # số điện thoại, ví dụ "+84 ..."
    "duhoc_url": "https://duhoc.khaitritech.com",
    "audit_login_url": "https://audit.khaitritech.com/",
    "year": "2026",
}

LANGS = {
    "vi": {"prefix": "", "html_lang": "vi", "label": "VI", "duhoc_path": "/"},
    "en": {"prefix": "en/", "html_lang": "en", "label": "EN", "duhoc_path": "/en/"},
    "zh-hant": {"prefix": "zh-hant/", "html_lang": "zh-Hant", "label": "中文", "duhoc_path": "/zh-hant/"},
}

PAGES = ("index.html", "vnauditpro.html")

T = {
    # ====================================================================== VI
    "vi": {
        "skip": "Bỏ qua, tới nội dung chính",
        "nav_products": "Sản phẩm",
        "nav_about": "Về chúng tôi",
        "nav_contact": "Liên hệ",
        "home_title": "Khai Trí Tech – Du học Đài Loan và phần mềm kiểm toán VNAuditPro",
        "home_desc": "Khai Trí Tech phát triển hai sản phẩm: cổng thông tin du học Đài Loan Du Học Khai Trí và phần mềm lập giấy làm việc kiểm toán VNAuditPro.",
        "hero_eyebrow": "Khai Trí Tech",
        "hero_h1": "Sản phẩm số cho giáo dục và kiểm toán",
        "hero_lead": "Chúng tôi xây dựng và vận hành hai sản phẩm: cổng thông tin du học Đài Loan cho học sinh và phụ huynh, và phần mềm lập giấy làm việc cho các nhóm kiểm toán.",
        "hero_btn_duhoc": "Du học Đài Loan",
        "hero_btn_audit": "Phần mềm VNAuditPro",
        "products_h2": "Hai sản phẩm, hai nhóm người dùng",
        "products_lead": "Mỗi sản phẩm có trang riêng và được vận hành tách biệt. Chọn phần phù hợp với bạn.",
        "duhoc_tag": "Giáo dục",
        "duhoc_name": "Du Học Khai Trí",
        "duhoc_desc": "Cổng thông tin du học Đài Loan bằng tiếng Việt, tiếng Anh và tiếng Trung, giúp học sinh và phụ huynh tự tìm hiểu trước khi quyết định.",
        "duhoc_points": [
            "So sánh các hệ du học và gợi ý hệ phù hợp",
            "Công cụ ước tính chi phí học tập và sinh hoạt",
            "Thông tin học bổng, trường đại học và hồ sơ visa",
            "Học 214 bộ thủ chữ Hán bằng liên tưởng",
        ],
        "duhoc_btn": "Vào trang du học",
        "audit_tag": "Phần mềm kiểm toán",
        "audit_status": "Đang thử nghiệm · nhận đăng ký demo",
        "audit_name": "VNAuditPro",
        "audit_desc": "Phần mềm lập giấy làm việc kiểm toán trên nền web, giao diện bảng tính quen thuộc như Excel, cả nhóm cùng làm trên một bộ hồ sơ.",
        "audit_points": [
            "Hơn 100 hàm Excel, tham chiếu chéo giữa các sheet",
            "Nhập và xuất file Excel, giữ công thức và định dạng",
            "Ký duyệt ba cấp và ghi chú soát xét gắn vào từng ô",
            "Phân quyền theo dự án, lưu lịch sử sửa đổi",
        ],
        "audit_btn": "Tìm hiểu VNAuditPro",
        "audit_login": "Đăng nhập",
        "about_h2": "Về Khai Trí Tech",
        "about_lead": "Khai Trí Tech là đơn vị phát triển và vận hành trực tiếp cả hai sản phẩm trên.",
        "values": [
            ("Thông tin rõ ràng", "Nội dung du học ghi rõ nguồn và ngày cập nhật. Phần mềm ghi rõ tính năng nào đã có, tính năng nào còn đang hoàn thiện."),
            ("Dữ liệu thuộc về khách hàng", "Hồ sơ kiểm toán được truyền qua kết nối mã hóa HTTPS, sao lưu hằng ngày và xuất lại được ra file Excel."),
            ("Làm việc trực tiếp", "Người dùng trao đổi thẳng với đội phát triển sản phẩm, không qua trung gian."),
        ],
        "contact_h2": "Liên hệ",
        "contact_lead": "Cần tư vấn du học hoặc muốn xem demo VNAuditPro, hãy liên hệ theo thông tin dưới đây.",
        "c_company": "Đơn vị",
        "c_tax": "Mã số thuế",
        "c_address": "Địa chỉ",
        "c_email": "Email",
        "c_phone": "Điện thoại",
        "todo": "cần bổ sung",
        "footer_rights": "Khai Trí Tech.",
        "footer_duhoc": "Du Học Khai Trí",
        "footer_audit": "VNAuditPro",
        # ---- trang VNAuditPro
        "ap_title": "VNAuditPro – Phần mềm lập giấy làm việc kiểm toán | Khai Trí Tech",
        "ap_desc": "VNAuditPro: lập giấy làm việc kiểm toán trên giao diện bảng tính giống Excel, nhập xuất Excel, ký duyệt ba cấp, làm việc nhóm và phân quyền theo dự án.",
        "ap_eyebrow": "Phần mềm kiểm toán",
        "ap_h1": "Giấy làm việc kiểm toán, cả nhóm cùng làm trên một hệ thống",
        "ap_lead": "VNAuditPro giữ cách làm việc bằng bảng tính mà kiểm toán viên đã quen, và bổ sung những thứ Excel rời rạc không có: ký duyệt, soát xét, phân quyền và lịch sử sửa đổi.",
        "ap_btn_demo": "Đăng ký demo",
        "ap_back": "← Trang chủ Khai Trí Tech",
        "ap_feat_h2": "Tính năng chính",
        "ap_feat_lead": "Danh sách dưới đây là các tính năng đã có trong phiên bản 1.9.",
        "ap_feats": [
            ("Bảng tính giống Excel", [
                "Hơn 100 hàm: SUM, SUMIFS, VLOOKUP, INDEX/MATCH, IFS, TEXT…",
                "Tham chiếu chéo sheet và chéo nhóm giấy làm việc",
                "Gộp ô, cố định dòng cột, lọc, sắp xếp, tìm và thay thế",
                "Tên định nghĩa cho ô, vùng và công thức",
            ]),
            ("Nhập và xuất dữ liệu", [
                "Nhập .xlsx, .xlsm, .xls, .csv, .zip hoặc cả thư mục",
                "Giữ công thức, định dạng, ghi chú, ảnh và file đính kèm",
                "Nhập bảng cân đối thử và sổ nhật ký chung, có xem trước và kiểm tra trùng",
                "Xuất Excel theo phần hành hoặc toàn bộ dự án",
            ]),
            ("Bằng chứng và soát xét", [
                "Ghi chú soát xét gắn vào từng ô, tổng hợp theo phần hành",
                "Đính kèm PDF, Word, Excel, ảnh vào ô và xem ngay trên trang",
                "Ký duyệt: Người thực hiện → Soát xét 1 → Soát xét 2",
                "Sửa sau khi ký thì chữ ký bị đánh dấu; khóa hồ sơ sau phát hành",
            ]),
            ("Làm việc nhóm", [
                "Tự động lưu từng ô và đồng bộ thay đổi của người khác",
                "Hiện ai đang xem, ai đang sửa; xin quyền sửa kèm lời nhắn",
                "Phân công công việc theo dự án, phần hành, giấy làm việc",
                "Lịch sử sửa từng ô: ai sửa, lúc nào, giá trị cũ và mới",
            ]),
            ("Quản trị và bảo mật", [
                "Bốn vai trò Admin, Manager, Auditor, Reviewer theo từng dự án",
                "Mật khẩu băm PBKDF2, cookie phiên HttpOnly, chống CSRF",
                "Khóa tạm khi đăng nhập sai nhiều lần",
                "Sao lưu tự động hằng ngày, có mã hóa",
            ]),
            ("Mẫu giấy làm việc", [
                "Bộ giấy làm việc mẫu theo Thông tư 200",
                "Bộ mẫu theo Thông tư 133 và Thông tư 99 đang hoàn thiện",
                "Đổ số liệu vào mẫu báo cáo Excel, giữ định dạng mẫu",
                "Trợ giúp theo ngữ cảnh bằng phím F1",
            ]),
        ],
        "ap_status_h2": "Tình trạng sản phẩm",
        "ap_status_p": [
            "VNAuditPro đang ở giai đoạn thử nghiệm trước khi phát hành chính thức. Chúng tôi nhận đăng ký demo và dùng thử có hướng dẫn.",
            "Trong giai đoạn thử nghiệm, vui lòng chỉ dùng dữ liệu mẫu, chưa đưa hồ sơ khách hàng thật lên hệ thống.",
        ],
        "ap_who_h2": "Phù hợp với ai",
        "ap_who": [
            ("Công ty kiểm toán vừa và nhỏ", "Đang lập giấy làm việc bằng nhiều file Excel rời và cần kiểm soát việc ký duyệt, soát xét."),
            ("Nhóm kiểm toán nhiều thành viên", "Cần biết ai đang làm phần nào, ai đã sửa gì và tiến độ từng phần hành."),
            ("Đơn vị muốn giữ dữ liệu trong tay", "Dữ liệu xuất lại được ra Excel bất cứ lúc nào; phương án triển khai được trao đổi khi demo."),
        ],
        "ap_cta_h2": "Xem demo VNAuditPro",
        "ap_cta_p": "Liên hệ để hẹn buổi demo và nhận tài khoản dùng thử.",
    },
    # ====================================================================== EN
    "en": {
        "skip": "Skip to main content",
        "nav_products": "Products",
        "nav_about": "About",
        "nav_contact": "Contact",
        "home_title": "Khai Tri Tech – Study in Taiwan guide and VNAuditPro audit software",
        "home_desc": "Khai Tri Tech builds two products: Du Hoc Khai Tri, a guide to studying in Taiwan, and VNAuditPro, web-based audit working paper software.",
        "hero_eyebrow": "Khai Tri Tech",
        "hero_h1": "Digital products for education and audit",
        "hero_lead": "We build and run two products: a study-in-Taiwan information portal for students and parents, and working paper software for audit teams.",
        "hero_btn_duhoc": "Study in Taiwan",
        "hero_btn_audit": "VNAuditPro software",
        "products_h2": "Two products, two audiences",
        "products_lead": "Each product has its own site and runs separately. Pick the one that fits you.",
        "duhoc_tag": "Education",
        "duhoc_name": "Du Hoc Khai Tri",
        "duhoc_desc": "A study-in-Taiwan information portal in Vietnamese, English and Chinese that helps students and parents research before they decide.",
        "duhoc_points": [
            "Compare study programs and find the one that fits",
            "Estimate tuition and living costs",
            "Scholarships, universities and visa paperwork",
            "Learn the 214 Chinese radicals by association",
        ],
        "duhoc_btn": "Visit the study portal",
        "audit_tag": "Audit software",
        "audit_status": "In pilot · demo requests open",
        "audit_name": "VNAuditPro",
        "audit_desc": "Web-based audit working paper software with a familiar spreadsheet interface, where the whole team works on one engagement file.",
        "audit_points": [
            "More than 100 Excel functions, cross-sheet references",
            "Excel import and export that keeps formulas and formatting",
            "Three-level sign-off and review notes attached to cells",
            "Per-engagement roles and a full edit history",
        ],
        "audit_btn": "Learn about VNAuditPro",
        "audit_login": "Sign in",
        "about_h2": "About Khai Tri Tech",
        "about_lead": "Khai Tri Tech develops and operates both products directly.",
        "values": [
            ("Clear information", "Study-abroad content states its sources and update dates. The software states which features exist and which are still in progress."),
            ("Your data stays yours", "Audit files travel over encrypted HTTPS, are backed up daily, and can be exported back to Excel."),
            ("Direct contact", "Users talk straight to the product team, with no intermediary."),
        ],
        "contact_h2": "Contact",
        "contact_lead": "For study-abroad questions or a VNAuditPro demo, reach us using the details below.",
        "c_company": "Company",
        "c_tax": "Tax code",
        "c_address": "Address",
        "c_email": "Email",
        "c_phone": "Phone",
        "todo": "to be added",
        "footer_rights": "Khai Tri Tech.",
        "footer_duhoc": "Du Hoc Khai Tri",
        "footer_audit": "VNAuditPro",
        "ap_title": "VNAuditPro – Audit working paper software | Khai Tri Tech",
        "ap_desc": "VNAuditPro: audit working papers in an Excel-like spreadsheet, with Excel import/export, three-level sign-off, team collaboration and per-engagement roles.",
        "ap_eyebrow": "Audit software",
        "ap_h1": "Audit working papers, one system for the whole team",
        "ap_lead": "VNAuditPro keeps the spreadsheet workflow auditors already know and adds what scattered Excel files lack: sign-off, review, access control and edit history.",
        "ap_btn_demo": "Request a demo",
        "ap_back": "← Khai Tri Tech home",
        "ap_feat_h2": "Key features",
        "ap_feat_lead": "Everything listed below is available in version 1.9.",
        "ap_feats": [
            ("Excel-like spreadsheet", [
                "100+ functions: SUM, SUMIFS, VLOOKUP, INDEX/MATCH, IFS, TEXT…",
                "References across sheets and across working paper groups",
                "Merged cells, frozen panes, filter, sort, find and replace",
                "Defined names for cells, ranges and formulas",
            ]),
            ("Import and export", [
                "Import .xlsx, .xlsm, .xls, .csv, .zip or a whole folder",
                "Keeps formulas, formatting, notes, images and attachments",
                "Import trial balances and general journals with preview and duplicate checks",
                "Export to Excel by audit area or for the whole engagement",
            ]),
            ("Evidence and review", [
                "Review notes attached to cells, summarised by audit area",
                "Attach PDF, Word, Excel and images to cells and view them in the page",
                "Sign-off: Preparer → Reviewer 1 → Reviewer 2",
                "Edits after sign-off are flagged; files lock after issuance",
            ]),
            ("Teamwork", [
                "Per-cell autosave and sync of other people's changes",
                "See who is viewing and editing; request edit access with a message",
                "Assign work by engagement, audit area or working paper",
                "Cell history: who changed what, when, old and new values",
            ]),
            ("Administration and security", [
                "Four roles (Admin, Manager, Auditor, Reviewer) per engagement",
                "PBKDF2 password hashing, HttpOnly session cookies, CSRF protection",
                "Temporary lockout after repeated failed sign-ins",
                "Automatic encrypted daily backups",
            ]),
            ("Working paper templates", [
                "Template set for Vietnam's Circular 200 accounting regime",
                "Circular 133 and Circular 99 template sets in progress",
                "Fill Excel report templates while keeping their formatting",
                "Context help on F1",
            ]),
        ],
        "ap_status_h2": "Product status",
        "ap_status_p": [
            "VNAuditPro is in a pilot phase ahead of general release. We accept requests for demos and guided trials.",
            "During the pilot, please use sample data only and do not upload real client files.",
        ],
        "ap_who_h2": "Who it is for",
        "ap_who": [
            ("Small and mid-sized audit firms", "Preparing working papers in many separate Excel files and needing control over sign-off and review."),
            ("Audit teams with several members", "Needing to know who is working on what, who changed what, and how each area is progressing."),
            ("Firms that want to keep their data", "Data can be exported back to Excel at any time; deployment options are discussed during the demo."),
        ],
        "ap_cta_h2": "See VNAuditPro in action",
        "ap_cta_p": "Contact us to book a demo and get a trial account.",
    },
    # ================================================================= ZH-HANT
    "zh-hant": {
        "skip": "跳至主要內容",
        "nav_products": "產品",
        "nav_about": "關於我們",
        "nav_contact": "聯絡我們",
        "home_title": "Khai Tri Tech – 台灣留學資訊與 VNAuditPro 審計軟體",
        "home_desc": "Khai Tri Tech 開發兩項產品：台灣留學資訊平台 Du Hoc Khai Tri，以及審計工作底稿軟體 VNAuditPro。",
        "hero_eyebrow": "Khai Tri Tech",
        "hero_h1": "教育與審計的數位產品",
        "hero_lead": "我們開發並營運兩項產品：為學生與家長提供的台灣留學資訊平台，以及為審計團隊設計的工作底稿軟體。",
        "hero_btn_duhoc": "台灣留學",
        "hero_btn_audit": "VNAuditPro 軟體",
        "products_h2": "兩項產品，兩種使用者",
        "products_lead": "每項產品都有獨立網站並分開營運，請選擇適合您的項目。",
        "duhoc_tag": "教育",
        "duhoc_name": "Du Hoc Khai Tri",
        "duhoc_desc": "提供越南文、英文與中文的台灣留學資訊平台，協助學生與家長在做決定前自行了解。",
        "duhoc_points": [
            "比較各種留學學制並找出適合的方案",
            "估算學費與生活費",
            "獎學金、大學與簽證文件資訊",
            "以聯想方式學習 214 個漢字部首",
        ],
        "duhoc_btn": "前往留學網站",
        "audit_tag": "審計軟體",
        "audit_status": "試用階段 · 開放預約示範",
        "audit_name": "VNAuditPro",
        "audit_desc": "網頁版審計工作底稿軟體，採用熟悉的試算表介面，整個團隊在同一份檔案上協作。",
        "audit_points": [
            "超過 100 個 Excel 函數，支援跨工作表參照",
            "匯入與匯出 Excel，保留公式與格式",
            "三級簽核，覆核註記可附加在儲存格上",
            "依專案設定權限，保留完整修改紀錄",
        ],
        "audit_btn": "了解 VNAuditPro",
        "audit_login": "登入",
        "about_h2": "關於 Khai Tri Tech",
        "about_lead": "Khai Tri Tech 直接開發並營運上述兩項產品。",
        "values": [
            ("資訊清楚", "留學內容標明來源與更新日期；軟體清楚說明哪些功能已完成、哪些仍在開發中。"),
            ("資料屬於客戶", "審計檔案透過 HTTPS 加密傳輸，每日備份，並可隨時匯出為 Excel。"),
            ("直接溝通", "使用者直接與產品開發團隊聯繫，不經中間人。"),
        ],
        "contact_h2": "聯絡我們",
        "contact_lead": "如需留學諮詢或想觀看 VNAuditPro 示範，請透過以下資訊與我們聯絡。",
        "c_company": "公司",
        "c_tax": "稅務編號",
        "c_address": "地址",
        "c_email": "電子郵件",
        "c_phone": "電話",
        "todo": "待補充",
        "footer_rights": "Khai Tri Tech.",
        "footer_duhoc": "Du Hoc Khai Tri",
        "footer_audit": "VNAuditPro",
        "ap_title": "VNAuditPro – 審計工作底稿軟體 | Khai Tri Tech",
        "ap_desc": "VNAuditPro：在類似 Excel 的試算表上編製審計工作底稿，支援 Excel 匯入匯出、三級簽核、團隊協作與專案權限。",
        "ap_eyebrow": "審計軟體",
        "ap_h1": "審計工作底稿，整個團隊共用一套系統",
        "ap_lead": "VNAuditPro 保留審計人員熟悉的試算表作業方式，並補上分散的 Excel 檔案所缺少的功能：簽核、覆核、權限控管與修改紀錄。",
        "ap_btn_demo": "預約示範",
        "ap_back": "← Khai Tri Tech 首頁",
        "ap_feat_h2": "主要功能",
        "ap_feat_lead": "以下功能皆已包含在 1.9 版中。",
        "ap_feats": [
            ("類似 Excel 的試算表", [
                "超過 100 個函數：SUM、SUMIFS、VLOOKUP、INDEX/MATCH、IFS、TEXT…",
                "跨工作表與跨底稿群組參照",
                "合併儲存格、凍結窗格、篩選、排序、尋找與取代",
                "可為儲存格、範圍與公式定義名稱",
            ]),
            ("匯入與匯出", [
                "匯入 .xlsx、.xlsm、.xls、.csv、.zip 或整個資料夾",
                "保留公式、格式、註解、圖片與附件",
                "匯入試算表與日記帳，可預覽並檢查重複",
                "依查核項目或整個專案匯出 Excel",
            ]),
            ("證據與覆核", [
                "覆核註記附加在儲存格上，並依查核項目彙總",
                "可在儲存格附加 PDF、Word、Excel 與圖片，並直接在頁面檢視",
                "簽核流程：編製人 → 覆核人 1 → 覆核人 2",
                "簽核後修改會被標示；報告發出後檔案鎖定",
            ]),
            ("團隊協作", [
                "逐格自動儲存，並同步其他人的修改",
                "顯示誰正在檢視、誰正在編輯；可附訊息申請編輯權",
                "依專案、查核項目或底稿分派工作",
                "儲存格紀錄：誰修改、何時修改、修改前後的值",
            ]),
            ("管理與安全", [
                "依專案指派四種角色：Admin、Manager、Auditor、Reviewer",
                "PBKDF2 密碼雜湊、HttpOnly 工作階段 Cookie、CSRF 防護",
                "多次登入失敗後暫時鎖定",
                "每日自動加密備份",
            ]),
            ("工作底稿範本", [
                "依越南第 200 號通告會計制度編製的範本",
                "第 133 號與第 99 號通告範本開發中",
                "將數字填入 Excel 報告範本並保留原格式",
                "按 F1 顯示情境說明",
            ]),
        ],
        "ap_status_h2": "產品狀態",
        "ap_status_p": [
            "VNAuditPro 目前處於正式發行前的試用階段，我們開放預約示範與有指導的試用。",
            "試用期間請僅使用範例資料，請勿上傳真實客戶檔案。",
        ],
        "ap_who_h2": "適用對象",
        "ap_who": [
            ("中小型會計師事務所", "目前以多個分散的 Excel 檔案編製底稿，需要控管簽核與覆核。"),
            ("多人審計團隊", "需要知道誰負責哪一部分、誰修改了什麼，以及各查核項目的進度。"),
            ("希望掌握自身資料的單位", "資料可隨時匯出為 Excel；部署方式可在示範時討論。"),
        ],
        "ap_cta_h2": "觀看 VNAuditPro 示範",
        "ap_cta_p": "請與我們聯絡，預約示範並取得試用帳號。",
    },
}


# --------------------------------------------------------------------------
def e(s: str) -> str:
    return escape(s, quote=True)


def root_of(lang: str) -> str:
    """Đường dẫn tương đối từ trang của ngôn ngữ này về gốc site."""
    return "../" if LANGS[lang]["prefix"] else ""


def abs_url(lang: str, page: str) -> str:
    tail = "" if page == "index.html" else page
    return f'{CONFIG["site_url"]}/{LANGS[lang]["prefix"]}{tail}'


def head(lang: str, page: str, title: str, desc: str) -> str:
    r = root_of(lang)
    alts = "\n".join(
        f'<link rel="alternate" hreflang="{LANGS[l]["html_lang"]}" href="{abs_url(l, page)}">'
        for l in LANGS
    )
    return f"""<!DOCTYPE html>
<html lang="{LANGS[lang]["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{abs_url(lang, page)}">
{alts}
<link rel="alternate" hreflang="x-default" href="{abs_url("vi", page)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{abs_url(lang, page)}">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}assets/css/style.css">
</head>
<body>
<a class="skip" href="#main">{e(T[lang]["skip"])}</a>
"""


def header(lang: str, page: str) -> str:
    t, r = T[lang], root_of(lang)
    home = "index.html"
    langs = "".join(
        f'<a href="{r}{LANGS[l]["prefix"]}{page}" lang="{LANGS[l]["html_lang"]}"'
        f'{" aria-current=\"true\"" if l == lang else ""}>{e(LANGS[l]["label"])}</a>'
        for l in LANGS
    )
    return f"""<header class="site-header"><div class="container">
<a class="brand" href="{home}"><img src="{r}assets/favicon.svg" alt="" width="36" height="36">Khai Tri Tech</a>
<nav class="nav" aria-label="{e(t["nav_products"])}">
<a href="{home}#products">{e(t["nav_products"])}</a>
<a href="{home}#about">{e(t["nav_about"])}</a>
<a href="#contact">{e(t["nav_contact"])}</a>
</nav>
<div class="lang">{langs}</div>
</div></header>
"""


def contact(lang: str, heading: str, lead: str) -> str:
    t = T[lang]
    todo = f'<span class="todo">{e(t["todo"])}</span>'

    def val(key: str) -> str:
        v = CONFIG[key].strip()
        if not v:
            return todo
        if key == "email":
            return f'<a href="mailto:{e(v)}">{e(v)}</a>'
        if key == "phone":
            tel = "".join(ch for ch in v if ch.isdigit() or ch == "+")
            return f'<a href="tel:{e(tel)}">{e(v)}</a>'
        return e(v)

    rows = [("c_company", "legal_name"), ("c_tax", "tax_code"), ("c_address", "address"),
            ("c_email", "email"), ("c_phone", "phone")]
    items = "".join(f'<li><span class="k">{e(t[k])}</span><span>{val(c)}</span></li>' for k, c in rows)
    return f"""<section class="section soft" id="contact"><div class="container">
<div class="section-head"><h2>{e(heading)}</h2><p>{e(lead)}</p></div>
<div class="card"><ul class="contact-list">{items}</ul></div>
</div></section>
"""


def footer(lang: str) -> str:
    t = T[lang]
    duhoc = CONFIG["duhoc_url"] + LANGS[lang]["duhoc_path"]
    return f"""<footer class="site-footer"><div class="container">
<div>© {CONFIG["year"]} {e(t["footer_rights"])}</div>
<nav aria-label="{e(t["nav_products"])}">
<a href="{duhoc}">{e(t["footer_duhoc"])}</a>
<a href="vnauditpro.html">{e(t["footer_audit"])}</a>
</nav>
</div></footer>
</body>
</html>
"""


def ul(items) -> str:
    return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


def page_home(lang: str) -> str:
    t = T[lang]
    duhoc = CONFIG["duhoc_url"] + LANGS[lang]["duhoc_path"]
    values = "".join(
        f'<div class="card value"><h3>{e(h)}</h3><p>{e(p)}</p></div>' for h, p in t["values"]
    )
    return (
        head(lang, "index.html", t["home_title"], t["home_desc"])
        + header(lang, "index.html")
        + f"""<main id="main">
<section class="hero"><div class="container">
<span class="eyebrow">{e(t["hero_eyebrow"])}</span>
<h1>{e(t["hero_h1"])}</h1>
<p class="lead">{e(t["hero_lead"])}</p>
<div class="btn-row">
<a class="btn btn-light" href="{duhoc}">{e(t["hero_btn_duhoc"])}</a>
<a class="btn btn-ghost" href="vnauditpro.html">{e(t["hero_btn_audit"])}</a>
</div>
</div></section>

<section class="section" id="products"><div class="container">
<div class="section-head"><h2>{e(t["products_h2"])}</h2><p>{e(t["products_lead"])}</p></div>
<div class="grid-2">
<article class="card product">
<div class="tag-row"><span class="tag">{e(t["duhoc_tag"])}</span></div>
<h3>{e(t["duhoc_name"])}</h3>
<p>{e(t["duhoc_desc"])}</p>
{ul(t["duhoc_points"])}
<div class="btn-row"><a class="btn btn-primary" href="{duhoc}">{e(t["duhoc_btn"])}</a></div>
</article>
<article class="card product audit">
<div class="tag-row"><span class="tag">{e(t["audit_tag"])}</span><span class="tag status">{e(t["audit_status"])}</span></div>
<h3>{e(t["audit_name"])}</h3>
<p>{e(t["audit_desc"])}</p>
{ul(t["audit_points"])}
<div class="btn-row">
<a class="btn btn-primary" href="vnauditpro.html">{e(t["audit_btn"])}</a>
<a class="text-link" href="{CONFIG["audit_login_url"]}" rel="nofollow">{e(t["audit_login"])}</a>
</div>
</article>
</div>
</div></section>

<section class="section soft" id="about"><div class="container">
<div class="section-head"><h2>{e(t["about_h2"])}</h2><p>{e(t["about_lead"])}</p></div>
<div class="grid-3">{values}</div>
</div></section>
</main>
"""
        + contact(lang, t["contact_h2"], t["contact_lead"]).replace('class="section soft"', 'class="section"')
        + footer(lang)
    )


def page_audit(lang: str) -> str:
    t = T[lang]
    feats = "".join(
        f'<div class="card"><h3>{e(h)}</h3>{ul(items)}</div>' for h, items in t["ap_feats"]
    )
    who = "".join(f'<div class="card value"><h3>{e(h)}</h3><p>{e(p)}</p></div>' for h, p in t["ap_who"])
    status = "".join(f"<p>{e(p)}</p>" for p in t["ap_status_p"])
    return (
        head(lang, "vnauditpro.html", t["ap_title"], t["ap_desc"])
        + header(lang, "vnauditpro.html")
        + f"""<main id="main">
<section class="hero"><div class="container">
<span class="eyebrow">{e(t["ap_eyebrow"])} · {e(t["audit_status"])}</span>
<h1>{e(t["ap_h1"])}</h1>
<p class="lead">{e(t["ap_lead"])}</p>
<div class="btn-row">
<a class="btn btn-light" href="#contact">{e(t["ap_btn_demo"])}</a>
<a class="btn btn-ghost" href="{CONFIG["audit_login_url"]}" rel="nofollow">{e(t["audit_login"])}</a>
</div>
</div></section>

<section class="section"><div class="container">
<div class="section-head"><h2>{e(t["ap_feat_h2"])}</h2><p>{e(t["ap_feat_lead"])}</p></div>
<div class="grid-3">{feats}</div>
</div></section>

<section class="section soft"><div class="container">
<div class="section-head"><h2>{e(t["ap_who_h2"])}</h2></div>
<div class="grid-3">{who}</div>
</div></section>

<section class="section"><div class="container">
<div class="section-head"><h2>{e(t["ap_status_h2"])}</h2></div>
<div class="notice">{status}</div>
<p class="back"><a href="index.html">{e(t["ap_back"])}</a></p>
</div></section>
</main>
"""
        + contact(lang, t["ap_cta_h2"], t["ap_cta_p"])
        + footer(lang)
    )


def main() -> int:
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(SRC / "assets", DIST / "assets")

    builders = {"index.html": page_home, "vnauditpro.html": page_audit}
    urls = []
    for lang, meta in LANGS.items():
        out = DIST / meta["prefix"]
        out.mkdir(parents=True, exist_ok=True)
        for page, fn in builders.items():
            (out / page).write_text(fn(lang), encoding="utf-8", newline="\n")
            urls.append(abs_url(lang, page))

    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap += "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    (DIST / "sitemap.xml").write_text(sitemap, encoding="utf-8", newline="\n")
    (DIST / "robots.txt").write_text(
        f'User-agent: *\nAllow: /\nSitemap: {CONFIG["site_url"]}/sitemap.xml\n', encoding="utf-8", newline="\n"
    )

    # Mọi ngôn ngữ phải có đúng cùng bộ khóa nội dung.
    keys = {l: set(T[l]) for l in T}
    for l in T:
        diff = keys["vi"] ^ keys[l]
        if diff:
            print(f"LỖI: nội dung '{l}' lệch khóa so với 'vi': {sorted(diff)}", file=sys.stderr)
            return 1

    missing = [k for k in ("legal_name", "tax_code", "address", "email", "phone") if not CONFIG[k].strip()]
    print(f"Đã ghi {len(urls)} trang vào {DIST}")
    if missing:
        print("CHƯA SẴN SÀNG ĐƯA LÊN MẠNG - CONFIG còn trống:", ", ".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
