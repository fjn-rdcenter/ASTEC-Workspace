---
type: reference
owner: quan-nm2
updated: 2026-12-15
sources: [doc:SW-TRACE]
authority: customer-old-design
---
# SW-TRACE — ソフトウェアドキュメント_トレース (software document set and traceability concept)

Old design (Pulstec / ASTEC customer document), information only: the delivered TL4 software wins. Differences with the software are listed in [design-vs-software](../design-vs-software.md).
> DS61002 (MD14 / SD830 architecture, not TL4) was removed from the knowledge base on 2026-11-03 at the user's request. Mentions below are context only.
- Sources (2 files, Excel exports, Japanese, A4 landscape, no doc no. / revision / company printed):
  - `docs/ソフトウェアドキュメント_トレース (ドキュメント).pdf` — 1 page · created 2026-07-09 (PDF metadata) → ref `(SW-TRACE-D p.1)`
  - `docs/ソフトウェアドキュメント_トレース.pdf` — 3 pages · created 2026-08-18 (PDF metadata) → ref `(SW-TRACE p.N)`
  - PDF metadata author of both: "Momii". Received with DS61002 from `…\20260818_アーキテクチャ設計書\` (notes.md).
- Product: no product name in either file. Inference: written for the joint AST(FJS) + PLS software documentation of TL4 (FJS/PLS split matches the TL4 vendor setup); not stated.

## Scope
- **(ドキュメント)**: which company produces each document of the medical-device software document set (統合 AST / AST(FJS) / PLS), related AST documents, and a flow diagram of document-level trace.
- **トレース**: example トレーサビリティマトリックス (ID linking rules, 13 example rows) + diagrams of allowed (OK) and グレーゾーン ID relations.
- Difference: the (ドキュメント) file is the document-responsibility view (no IDs); the トレース file is the ID-level view (no ownership table). They do not overlap.

## Section map
| File / page | Content |
|---|---|
| SW-TRACE-D p.1 (top) | Table "ドキュメント": 19 documents × columns 統合 (AST) / AST(FJS) / PLS; box 関連ドキュメント（基本的にはAST） |
| SW-TRACE-D p.1 (bottom) | Flow: システム要求仕様書 / SWリスクマネジメント表 / セキュリティ(RM実施記録) → SW要求仕様書 FJS & PLS → アーキテクチャ設計書 → 詳細設計書; SW要求 → テスト計画書 (FJS one = 「FJS/PLS統合」) |
| SW-TRACE p.1 | トレーサビリティマトリックス (header note 「IDの紐付クラスCのみ」) + legend SYS001–006, ST001–003, ※1–3, PLS test note |
| SW-TRACE p.2 | 基本系 chains SYS→SOF→ARC→DET, SOF→TSOF; ST(rsk)→SOF…; 1:n / n:1 rules for SYS↔SOF, risk-control↔SOF |
| SW-TRACE p.3 | 1:n / n:1 rules for SOF↔ARC, ARC↔DET; SOF↔TSOF 1:1 |

## Document ownership (SW-TRACE-D p.1, compact)
| Pattern (統合 AST / AST(FJS) / PLS) | Documents |
|---|---|
| - / AST(FJS) / PLS | ソフトウェア設計開発計画書, アクティビティ/タスク計画, ソフトウェア要求仕様書, アーキテクチャ設計書（B/C/S）, ソフトウェア詳細設計書（B/C/S）, ソフトウェアテスト計画書（B/C/S）, ソースコード, リリースバージョン履歴, ソフトウェア作成手順書(B/C), アクティビティタスク実施表(B/C/S), トレーサビリティマトリックス |
| AST / AST(FJS) / PLS | ソフトウェアドキュメント一式 |
| AST / → / → | SWリスクマネジメント表(B/C) R01 |
| AST / → / 要相談 | セキュリティ脆弱性分析表（S） |
| AST / - / - | セキュリティコンテキスト（S） |
| AST / - / 作成依頼 | 構成管理アイテムリスト, 成果物検証記録 |
| AST / - / PLS | ソフトウェアテスト結果報告書(B/C/S), 残留異常リスト |
- 関連ドキュメント（基本的にはAST）: 特質抽出シート, リスクマネジメント実施記録, 工程要求書, 附属文書要求仕様書 (SW-TRACE-D p.1).
- Inference: "→" = same owner as the column to its left (AST covers it); "(B/C/S)" = safety class B / C and Security variants. Not explained in the file.

## Trace structure (SW-TRACE p.1–3)
- Matrix columns: システム要求仕様書 (共通) | ソフトウェアリスクマネジメント表 (共通) | RM実施記録（セキュリティ）(共通) | ソフトウェア要求仕様書 FJS / PLS | アーキテクチャ設計書 FJS / PLS | ソフトウェア詳細設計書 FJS / PLS | ソフトウェアテスト計画書 FJS / PLS (SW-TRACE p.1).
- ID schemes (all placeholders): `SYS###` system requirement; `ST###` risk control from SWリスクマネジメント表; `T###` risk control from security RM record (※1 「STとTはリスクコントロールID」); `SOFA/SOFP###` SW requirement; `ARCA/ARCP###` architecture; `DETA/DETP###` detailed design; `TSOFA/TSOFP###` SW test. Column placement: `…A` under FJS, `…P` under PLS (SW-TRACE p.1).
- Example rows: SYS001 FJS only → SOFA001…TSOFA001; SYS002 PLS only → SOFP001…TSOFP001; SYS003 both → SOFA002 + SOFP002 …; SYS004 FJS, 2 SW reqs (SOFA003, SOFA004); SYS005 both, FJS 1 + PLS 2 (SOFA005 / SOFP003, SOFP004); SYS006 both, 2 + 2 (SOFA006–007 / SOFP005–006); ST001 FJS → SOFA011; ST002 PLS → SOFP011; ST003 both → SOFA012 + SOFP012; T001 → SOFA021 + SOFP021 (SW-TRACE p.1).
- Rules: 1 SYS → n SOF = OK, n SYS → 1 SOF = グレーゾーン; same for risk-control→SOF, SOF→ARC, ARC→DET; SOF → TSOF must be 1:1 (OK) (SW-TRACE p.2–3).
- 「ソフトウェアテスト計画書のPLSは共通する部分は省き、FJS側に統合試験として載せる」 (SW-TRACE p.1). Cells TSOFP002, 003, 005, 006, 012, 021 are grey-shaded (rows where both FJS and PLS have IDs). Inference: grey = PLS test merged into the FJS integration test.
- ※2: 「セキュリティについてはトレーサビリティの考え方が共通のため省略」 (SW-TRACE p.1).

## Coverage summary
- Documents traced by ID: system req., SW risk table, security RM record → SW req. → architecture → detailed design → SW test plan.
- No real requirement IDs; 13 illustrative rows only.

## Open points
- ⚠️ 「IDの紐付クラスCのみ」: meaning unclear (ID linking required only for class C items? or the sample is class C only?). DS61002 is class B (DS61002 - 8); TL4 class not stated.
- ⚠️ p.2 bottom-right diagram titled 「リスクコントロールIDが複数…(グレーゾーン)」 shows SYS ID nodes instead of ST(rsk) — likely copy error (SW-TRACE p.2).
- ⚠️ Meaning of A / P suffix, "→", "作成依頼", "要相談", and the grey cells is not defined in the files.
- ⚠️ No product, revision, or approval data; status (draft vs agreed) unknown.

## Conflicts listed in design-vs-software

Differences recorded in [design-vs-software.md](../design-vs-software.md) that involve this document and are not discussed above:

- C-88: Trace document meaning
