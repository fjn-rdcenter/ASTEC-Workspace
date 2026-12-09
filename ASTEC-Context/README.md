# ASTEC-Context

Quản lý **Shared Context** và **Project Context** cho ASTEC.

- **Shared Context** (`shared/`): kiến thức chung của ASTEC, dùng được cho mọi project: tổng quan, domain nghiệp vụ, kiến trúc hệ thống, thuật ngữ, tiêu chuẩn chung, hướng dẫn làm việc với khách hàng.
- **Project Context** (`projects/`): context riêng của từng subteam hoặc project, bổ sung cho Shared Context.

## Cấu trúc

| Thư mục / file | Nội dung |
|---|---|
| `README.md` | Hướng dẫn sử dụng và đóng góp context (file này) |
| `CODEOWNERS` | Quy định ownership và reviewer cho từng phần |
| `shared/` | Context chung: `overview.md`, `business-domain.md`, `system-landscape.md`, `glossary.md`, `common-standards.md`, `customer-guidelines.md` |
| `projects/` | Context riêng từng subteam: `autofocus/`, `tl3-tl4/`, `ai/` |
| `templates/` | Template context dùng chung |
| `schemas/` | Metadata và context schema |
| `governance/` | Vòng đời knowledge, quy trình phê duyệt, quy tắc xử lý xung đột |
| `CHANGELOG.md` | Lịch sử thay đổi context |

## Phân biệt Shared và Project Context

- Thông tin đúng cho mọi project của ASTEC (quy ước, thuật ngữ, tiêu chuẩn) đặt trong `shared/`.
- Thông tin chỉ đúng với một subteam hoặc project (môi trường, build, test framework, nghiệp vụ riêng) đặt trong `projects/<ten-project>/`.
- Khi hai nguồn mâu thuẫn, xử lý theo quy tắc trong `governance/`.

## Đóng góp

1. Tạo hoặc sửa file theo template trong `templates/` và đúng schema trong `schemas/`.
2. Ghi nguồn và ngày cập nhật cho mỗi thông tin.
3. Thêm một dòng vào `CHANGELOG.md`.
4. Gửi thay đổi để reviewer theo `CODEOWNERS` duyệt, theo quy trình trong `governance/`.

## Sử dụng bởi ASTEC-Agent-Workflows

`ASTEC-Agent-Workflows` đọc context từ đây thông qua các adapter. Nếu bạn đổi tên hoặc chuyển thư mục trong `shared/` hoặc `projects/`, cần cập nhật đường dẫn trong workflow tương ứng.
