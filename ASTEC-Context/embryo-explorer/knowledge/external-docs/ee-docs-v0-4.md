---
type: reference
owner: quan-nm2
updated: 2026-12-17
sources: [doc:embryo-explorer-1.1.1, doc:EE-docs-v0.4]
authority: FJS
---
# EE-docs v0.4 — the 13 documents embedded in Embryo Explorer

Read from the built app 1.1.1 (build 2026-10-30, docs v0.4), from the data inlined in the app. English names are the app's own AI translation, not reviewed by an expert. Read by 2.4_Research_H on 2026-11-12 (T-20261112-04). Written by the Embryo project (FJS). They are the source of truth for the app content; their domain content is in the [embryology pages](../../../shared/knowledge/domain/embryology/README.md).

The app embeds 13 Vietnamese documents as pre-rendered HTML: docs version `v0.4`, docs hash `4f5cc4311eff`, all updated 2026-10-27, total gzip 109,963 B. They are the knowledge base the app content was derived from ("written for the TL4 project — Detect embryo, App test TL4") and call themselves a draft knowledge base (v0.4, 2026-10-27). The viewer shows them only in Vietnamese; the app does not translate them. Route in the app: `/docs/<slug>?a=<anchor>`.

| Slug | Document (Embryo docs folder) | Title (VI) | Bytes (md) | TOC entries | Anchors |
|---|---|---|---|---|---|
| 00-README | embryo-development/00-README.md | Bộ tài liệu: Quá trình phát triển phôi người (IVF / time-lapse) | 23530 | 5 | 5 |
| 01-truoc-thu-tinh | embryo-development/01-truoc-thu-tinh.md | 01 · Trước thụ tinh | 6535 | 6 | 6 |
| 02-thu-tinh-IVF-ICSI | embryo-development/02-thu-tinh-IVF-ICSI.md | 02 · Thụ tinh: IVF thường và ICSI | 8574 | 6 | 13 |
| 03-moc-thoi-gian-D0-D6 | embryo-development/03-moc-thoi-gian-D0-D6.md | 03 · Mốc thời gian D0–D7 và danh pháp morphokinetic | 16323 | 5 | 43 |
| 04-dac-diem-dac-trung | embryo-development/04-dac-diem-dac-trung.md | 04 · Catalog đặc điểm đặc trưng của phôi | 35366 | 34 | 99 |
| 04b-ma-tran-phan-biet | embryo-development/04b-ma-tran-phan-biet.md | 04b · Ma trận phân biệt – hiện tượng dễ nhầm | 11117 | 3 | 34 |
| 05-sau-D7 | embryo-development/05-sau-D7.md | 05 · Sau D7: làm tổ và phát triển phôi trong tử cung | 10000 | 6 | 32 |
| 06-tru-dong | embryo-development/06-tru-dong.md | 06 · Trữ đông (cryopreservation) | 9523 | 12 | 14 |
| 07-bien-thien | embryo-development/07-bien-thien.md | 07 · Khác biệt theo đặc điểm người bệnh và theo cơ sở y tế | 6953 | 4 | 11 |
| 08-so-sanh-quoc-te | embryo-development/08-so-sanh-quoc-te.md | 08 · So sánh quốc tế: Nhật Bản · châu Âu · Mỹ | 11232 | 6 | 13 |
| 09-nguon-va-ban-quyen | embryo-development/09-nguon-va-ban-quyen.md | 09 · Nguồn và bản quyền | 8925 | 3 | 3 |
| 10-thuat-ngu | embryo-development/10-thuat-ngu.md | 10 · Thuật ngữ Anh – Việt – Nhật | 16473 | 1 | 76 |
| SOURCES | research/SOURCES.md | Sổ nguồn hợp nhất (Phase 0) | 209302 | 7 | 558 |

## Section headings (level 2) per document

- **00-README**: Quy ước đánh dấu · Mục lục · Toàn cảnh quá trình (một trang) · Lịch sử sửa · Gợi ý cách đọc cho nhóm TL4
- **01-truoc-thu-tinh**: 1. Trứng (noãn) – các giai đoạn trưởng thành · 2. Kích thích buồng trứng và chọc hút · 3. Tinh trùng · 4. Chuẩn bị noãn trước ICSI · 5. Ý nghĩa cho TL4
- **02-thu-tinh-IVF-ICSI**: 1. Cơ chế thụ tinh (tóm tắt) · 2. So sánh IVF thường và ICSI · 3. Đánh giá kết quả thụ tinh (16–17 hpi) · 4. Ý nghĩa cho TL4
- **03-moc-thoi-gian-D0-D6**: 1. Giờ quan sát chuẩn (đánh giá tĩnh, không time-lapse) · 2. Danh pháp morphokinetic (time-lapse) · 3. Chỉ số dẫn xuất · 4. Chuẩn hóa thời gian · 5. Ý nghĩa cho TL4 (Detect embryo / annotation)
- **04-dac-diem-dac-trung**: Tóm tắt nhanh · N. Noãn (đánh giá hình thái) (thêm v0.3 27/10/2026) · A. Hợp tử (D1) · B. Giai đoạn phân cắt (D2–D3) · C. Kiểu phân cắt bất thường (phát hiện chủ yếu nhờ time-lapse) · D. Phôi dâu (D4) · E. Phôi nang (D5–D7) · F. Bảng nhãn đề xuất cho TL4 (bản nháp) · G. Ma trận phân biệt – hiện tượng dễ nhầm (đã chuyển sang 04b#ma-tran-phan-biet v0.4 27/10/2026)
- **04b-ma-tran-phan-biet**: G. Ma trận phân biệt – hiện tượng dễ nhầm (thêm v0.4 27/10/2026)
- **05-sau-D7**: 1. Cách tính tuổi · 2. Làm tổ (khoảng D6–D10 sau thụ tinh) · 3. Tuần 2–8 (giai đoạn phôi) · 4. Kết cục lâm sàng sau chuyển phôi · 5. Nuôi cấy phôi kéo dài trong phòng thí nghiệm · 6. Ý nghĩa cho TL4
- **06-tru-dong**: 1. Các trường hợp trữ đông · 2. Giai đoạn có thể trữ · 3. Kỹ thuật · 4. Phôi sau rã đông trên time-lapse · 5. Chuyển phôi trữ (FET) · 6. Quy định lưu trữ (tóm tắt – chi tiết ở 08) · 7. Ý nghĩa cho TL4
- **07-bien-thien**: 1. Đặc điểm người bệnh · 2. Cơ sở y tế / phòng lab · 3. Khung chất lượng · 4. Câu hỏi cần trả lời trong research chính thức
- **08-so-sanh-quoc-te**: 1. Bảng so sánh tổng quan · 2. Nhật Bản · 3. Châu Âu · 4. Mỹ · 5. Việt Nam (thêm v0.3 27/10/2026) · 6. Ý nghĩa cho TL4
- **09-nguon-va-ban-quyen**: 1. Nguồn đã đối chiếu (✔) · 2. Nguồn còn cần đọc nguyên văn (⚠) · 3. Phân loại bản quyền
- **10-thuat-ngu**: Bảng thuật ngữ
- **SOURCES**: JP · EU · US · INT · VN · DS · IMG

## Not embedded

Named in the text as not included: the README of the research notes and the research files R01–R07a behind the source register SOURCES. The Markdown originals of the 12 documents and of SOURCES, and the research notes (not summarised in the context), are in the source export ([ee-release-1-1-1](ee-release-1-1-1.md)). How the documents are rendered into the app: [content-pipeline](../content-pipeline.md#building-the-documents).
