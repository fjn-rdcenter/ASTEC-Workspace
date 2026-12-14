---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:ASTECLicenseServer_BasicDesign_20241220, doc:ASTECLicenseServer_DatabaseDesign_20240423, doc:ASTECLicenseServer_SoftwareUserGuide_20240423, doc:AstecLicenseServer_ユーザー管理機能のマニュアル_20251224, user:quan-nm2@2026-11-18]
authority: vendor
---
# Old ASTEC License Server

⚠️ Old design, reference only (PL-BrSE, 2026-11-18). Summary of four documents of the earlier licence server: basic design (BD, 2024-12-20, revisions 2024-03-22 and 04-09), database design (DB, 2024-04-23), user guide (UG, 2024-04-23), user-management manual (UM, 2025-12-24). Written by the vendor developer. Host names are masked; e-mails, names and the production URL are not copied.

## Architecture and workflow (BD)

- Two sides: a **web server** with admin pages, and **dialogs in the desktop application** (licence activation, messages).
- Online workflow: 1) the admin creates a licence code; 2) the admin can disable it; 3) the user activates it in the application with e-mail and licence key; 4) periodic licence check; 5) the licence is released when the application is uninstalled.
- Offline: the PC exports encrypted client information, the admin registers it on the web ("Client registration") and returns a client licence code, which is entered on the PC. At uninstall the encrypted client information is shown again.

## Screens

| Side | Screen | Content |
|---|---|---|
| Application | Licence activation dialog, message box | E-mail and licence code |
| Application (offline) | Client information export, client licence registration | As above |
| Web | Login | Admin login |
| Web | Licence list | Create (user name + e-mail), search (e-mail, code, date), status filter, paging. Columns: ID, user name, e-mail, licence code, creation date, status |
| Web | Licence detail / edit | Plus application version, PC name, OS UUID, activation time, last licence check |
| Web | Send e-mail, revoke, disable | Sends the code to the e-mail; confirmation dialogs |
| Web | Users (UM) | List, search, register, edit, lock |

Messages: 37 codes of the form `L001_<area>_<result>` for activation, verification, creation, update, revocation, disablement and e-mail sending.

## Licence model

| Aspect | Old documents |
|---|---|
| Unit | One licence code ↔ one e-mail. One e-mail may hold several licences. One activation (one PC) per licence |
| Status | 1 valid (有効), 2 in use (使用中), 4 blacklisted (ブラックリスト) |
| Lifecycle | valid → in use (activation); in use → valid (uninstall or "revoke"); valid or in use → blacklisted ("disable") |
| Expiry | One optional expiry date. No per-feature fields |
| Client identity | PC name, OS UUID, terminal ID, application version |
| Roles (UM) | Administrator: all functions including user management. General user: licence and clinic management, own password |
| Password rule (UM) | At least 8 characters, with a letter, a digit and a symbol |

## Compared with the delivered Viewer

| Topic | Old documents | Delivered Viewer |
|---|---|---|
| Activation | E-mail + licence code | Same, plus PC name, OS UUID, application version, through four web calls (activate, verify, revoke, sync) |
| Periodic check | Interval not stated | Every 720 min by default (10–720), 7 days of offline grace for online licences |
| Features | Not described | Three features (standard, viability, oocyte), each with expiry and an enabled flag, 30-day warning. Standard expired → the Viewer closes; viability / oocyte expired → those analyses are disabled |
| Offline | Client information → admin → client licence code | Request file → vendor returns a code or licence file; offline licences are never checked online |
| Uninstall | Releases the licence | Calls revoke; offline shows the client information and deletes the licence folder |
| Local file | Not described | An obfuscated local licence file |

## Open points

- The database design has one expiry field and no per-feature fields, while the Viewer expects standard / viability / oocyte values from the server. Which server version supplies them is unknown.
- The UM describes clinic management, but the database design (older) has no clinic table.
- The system diagram and workflow sheets are images only: API paths, check interval and offline code generation are not stated.
- Inference (medium): the web admin is Django-based (session table, staff flag).
