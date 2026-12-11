# Kế hoạch: chuyển BRD-driven testing (Phase 1) sang kiến trúc orchestrator + subagent (plugin)

Cập nhật: 2026-12-10 · Claude Code 2.1.340

## 1. Quyết định đã chốt

| # | Quyết định |
|---|---|
| D1 | Chạy trên Claude Code. Orchestrator là một skill (luồng chính), subagent là agent của plugin. |
| D2 | LLM quyết định gọi ai, code quyết định có được qua bước hay không. Đánh ID, kiểm tra, coverage, cổng duyệt, số vòng rà soát do bộ công cụ Python `tgkit` thực hiện. |
| D3 | Code cũ đóng băng trong `legacy/`. Bộ mới viết riêng, **không import** code cũ (chép và chỉnh lại phần logic cần giữ). |
| D4 | Mỗi workflow là một **plugin** trong marketplace nội bộ `ASTEC-Agent-Workflows`. Dev mở session từ `ASTEC-Workspace/` là dùng được mọi workflow. |

## 2. Cấu trúc thư mục đích

```
ASTEC-Workspace/                                  ← dev mở session tại đây
├─ .claude/settings.json                          # chỉ khai báo marketplace + bật plugin (đường dẫn TƯƠNG ĐỐI)
├─ CLAUDE.md                                      # quy ước chung, ngắn
├─ ASTEC-Context/
└─ ASTEC-Agent-Workflows/
   ├─ .claude-plugin/marketplace.json             # tên marketplace: astec
   ├─ plugins/
   │  └─ testgen/
   │     ├─ .claude-plugin/plugin.json
   │     ├─ skills/brd-test-design/SKILL.md       # orchestrator  → /testgen:brd-test-design
   │     ├─ agents/                               # → testgen:requirement-analyst, testgen:test-designer, ...
   │     │  ├─ requirement-analyst.md
   │     │  ├─ test-designer.md
   │     │  ├─ test-reviewer.md
   │     │  ├─ coverage-analyst.md
   │     │  └─ spec-consolidator.md
   │     ├─ hooks/hooks.json                      # MỌI hook của workflow (xem kết quả thử nghiệm H1)
   │     ├─ hooks/guard.py                        # chỉ dùng stdlib: phân quyền đọc/ghi theo agent_type
   │     └─ references/test_design_rules.md       # chuyển từ .claude/rules/ (không nạp toàn cục nữa)
   └─ workflows/brd-driven-automated-testing-workflow/
      ├─ legacy/                                  # code cũ: src/ tests/ pyproject.toml config.yaml README.md
      └─ agentic/
         ├─ tgkit/                                # CLI tất định
         ├─ schemas/                              # JSON Schema sinh từ tgkit
         ├─ config.yaml  pyproject.toml  tests/  README.md
         └─ runs/                                 # (gitignore) mặc định của --out
```

`ASTEC-Workspace/.claude/settings.json` (commit vào git, **viết tay**, không dùng `claude plugin marketplace add` vì lệnh này ghi đè thành đường dẫn tuyệt đối):

```json
{
  "extraKnownMarketplaces": {
    "astec": { "source": { "source": "directory", "path": "./ASTEC-Agent-Workflows" } }
  },
  "enabledPlugins": { "testgen@astec": true }
}
```

## 3. Kết quả thử nghiệm (2026-12-10)

Thử với plugin `spike` trong một bản giả lập cấu trúc workspace, chạy `claude -p` từ thư mục gốc.

| # | Điểm kiểm tra | Kết quả | Hệ quả cho thiết kế |
|---|---|---|---|
| P1 | Chỉ có `settings.json` thì plugin có tự cài không | **Không** với `claude -p`. Phải cài một lần: `claude plugin install testgen@astec --scope project` (ở chế độ tương tác, Claude Code đề nghị cài khi trust thư mục) | Thêm bước cài vào hướng dẫn onboarding |
| P2 | `marketplace add` ghi gì vào settings | Ghi **đường dẫn tuyệt đối** | Settings được commit phải viết tay, dùng `./ASTEC-Agent-Workflows`. Đã thử: đường dẫn tương đối hoạt động |
| P3 | Plugin có bị chép vào cache không | Có bản chép trong `~/.claude/plugins/cache/...`, nhưng **`CLAUDE_PLUGIN_ROOT` trỏ về thư mục nguồn**, và sửa SKILL.md có tác dụng ngay, **không cần tăng version** | Người bảo trì sửa trực tiếp trong repo; `git pull` là dev nhận bản mới. Vẫn tăng `version` khi phát hành để ghi lịch sử |
| P4 | Tên khi gọi | Skill: `/spike:spike-orch`; subagent: `spike:writer` | Không cần tiền tố thủ công: `testgen:test-designer` |
| P5 | `tools:` trong frontmatter của agent plugin | **Được tôn trọng**: subagent chỉ có Read/Write, không có Bash | Giới hạn tool bằng frontmatter |
| H1 | `hooks:` trong frontmatter của agent plugin | **Bị bỏ qua** (hook không chạy) | Mọi hook đặt trong `plugins/testgen/hooks/hooks.json` |
| H2 | Hook của plugin có biết đang ở subagent nào không | Có: input có `agent_type` (`spike:writer`) và `agent_id` | `guard.py` phân quyền theo `agent_type`, bỏ qua mọi agent không có tiền tố `testgen:`, nên không ảnh hưởng workflow khác |
| H3 | Hook chặn được thao tác không | Có: `exit 2` chặn Write vào `forbidden.txt`, subagent nhận được thông báo lỗi | Dùng để ép đường dẫn đọc/ghi |
| H4 | Input của `SubagentStop` | Có `agent_type`, `last_assistant_message`, `agent_transcript_path` | Hook `SubagentStop` gọi `tgkit accept` cho đúng task |
| H5 | Hook trên Windows | Lệnh `python "${CLAUDE_PLUGIN_ROOT}/hooks/x.py"` chạy được; cwd là thư mục project | Hook chỉ dùng stdlib. Dev cần `python` trong PATH |

**Thử nghiệm bổ sung (2026-12-10, plugin `probe` nạp bằng `--plugin-dir`, phiên chính dùng sonnet):**

| # | Điểm kiểm tra | Kết quả | Hệ quả cho thiết kế |
|---|---|---|---|
| Q1 | Giao song song N subagent trong một lượt | **Có.** 4 subagent khởi động trong 1,5 giây, chạy chồng thời gian; mỗi subagent chạy nền, orchestrator nhận thông báo và chờ đủ 4 rồi mới kết thúc (tổng 18 giây) | Orchestrator gọi mọi task của một lượt trong cùng một phản hồi. `max_parallel` do `tgkit next` giới hạn qua số task mỗi lượt |
| Q2 | `model:` trong frontmatter | **Được dùng.** `model: haiku` chạy `claude-haiku-5-5`; `model: inherit` chạy model của phiên chính (`claude-sonnet-5-5`). Kiểm qua transcript của subagent | Chọn model theo từng subagent trong frontmatter (thay mục `effort`/`model` của `config.yaml` legacy). `effort:` trong frontmatter chưa kiểm |
| Q3 | Subagent đọc ảnh wireframe bằng `Read` | **Được.** Mô tả đúng bố cục, màu và vị trí từng khối | `requirement-analyst` nhận ảnh trực tiếp; không cần backend `api` như legacy |
| Q4 | `${CLAUDE_PLUGIN_ROOT}` trong phần thân agent | **Được thay** bằng đường dẫn thật của plugin | Tài liệu tham chiếu của plugin dùng `${CLAUDE_PLUGIN_ROOT}/references/...` |
| Q5 | Đường dẫn tương đối trong task | **Rủi ro:** một subagent ghép `runs/t2.json` vào thư mục plugin (vì phần thân agent có nêu plugin root), ghi ra ngoài project và bị hệ thống quyền chặn; task đó không có output | `tgkit next` chỉ trả đường dẫn **tuyệt đối**; agent dùng nguyên văn, không tự ghép; `tgkit accept` báo thiếu output; `guard.py` chặn ghi ngoài thư mục run |

Giai đoạn 0 đã kiểm tra xong mọi điểm về nền tảng.

## 4. Kiến trúc vận hành

```
/testgen:brd-test-design <spec... | project.yaml> --out <run>
  Orchestrator (skill) lặp:
    1. tgkit next <run>           → {action: dispatch|run|await_approval|error, tasks[], max_parallel}
    2. dispatch: gọi testgen:<agent> cho từng task (song song ≤ max_parallel)
       run: chạy lệnh tgkit được chỉ định
    3. tgkit accept <run> <task>  → kiểm schema + đánh ID + ghi manifest; lỗi → giao lại (≤ 2 lần)
    4. quay lại 1; dừng ở await_approval (đã export Excel)
```

- **Trạng thái nằm ở `tgkit next`.** Orchestrator không tự chọn bước, không tự đếm vòng, không sửa JSON, không chạy `approve`.
- **Subagent trao đổi qua file:**
  - đọc: `context/shared.md`, `spec_tagged.md`, `work/in/<task>.json`;
  - ghi: duy nhất `work/out/<task>.json`.
- **`guard.py` (PreToolUse, Read|Write|Edit|Bash):**
  - với `agent_type` dạng `testgen:*`: chỉ cho đọc/ghi các đường dẫn của task đang giao;
  - cấm ghi `approved/`, `bundle.json`, `manifest.json`;
  - với orchestrator: chỉ cho chạy Bash dạng `tgkit ...`.

## 5. Các giai đoạn

### Giai đoạn 0: Chuẩn bị (phần thử nghiệm plugin đã xong)
1. ✅ (2026-12-10) `git mv` code cũ vào `workflows/brd-.../legacy/`. Đã sửa đường dẫn trong `legacy/config.yaml`, giá trị mặc định ở `config.py` và README; cài lại venv editable. `pytest`: 29 passed, giống trước khi chuyển.
2. ✅ (2026-12-10) Baseline legacy trên `project_sample` (gồm login và booking), lưu ở `agentic/tests/baseline/project_sample/`: 30 requirement, 243 test case, 126/126 BR/AC được phủ, 25 gap (11 major), 50 lời gọi, 1,22 USD, 19 phút.
3. ✅ (2026-12-10) Khung marketplace `astec`, plugin `testgen` (skill orchestrator + 5 subagent ở trạng thái khung, `hooks.json` rỗng) và `ASTEC-Workspace/.claude/settings.json`. `claude plugin validate` đạt; `/testgen:brd-test-design` gọi được từ `ASTEC-Workspace/`.
   - Ghi chú cài đặt: máy mới phải chạy `claude plugin marketplace add ./ASTEC-Agent-Workflows --scope project` một lần (lệnh này ghi đường dẫn tuyệt đối vào settings: **không commit thay đổi đó**, khôi phục `./ASTEC-Agent-Workflows`), rồi `claude plugin install testgen@astec --scope project`.
   - Chi phí luôn có mặt trong mọi phiên của plugin (khung): khoảng 600 token.
4. ✅ (2026-12-10) Thử nốt các điểm còn lại (Q1–Q5 ở mục 3). Đã áp dụng vào khung: agent dùng `${CLAUDE_PLUGIN_ROOT}` cho tài liệu tham chiếu và chỉ dùng đường dẫn tuyệt đối; orchestrator giao mọi task của một lượt trong cùng một phản hồi.
5. ✅ (2026-12-10) Chuyển `.claude/rules/test_design_rules.md` vào `plugins/testgen/references/` (`git mv`), cập nhật `rules_dir` của legacy; pytest legacy 29 passed. Các skill rỗng trong `ASTEC-Agent-Workflows/.claude/skills/` sẽ chuyển dần thành plugin sau.

**Nghiệm thu:** test legacy pass, có baseline, plugin rỗng nạp được từ `ASTEC-Workspace/`.

### Giai đoạn 1: `tgkit` (bộ công cụ tất định)
| Lệnh | Việc | Logic chép từ |
|---|---|---|
| `tgkit schemas` | sinh `schemas/*.json` dạng strict | `schemas.py`, `llm.strict_schema` |
| `tgkit prepare` | `spec_tagged.md`, `context/shared.md`, khởi tạo manifest, chép ảnh vào `inputs/` | `preprocess.py`, `llm.build_shared_system` |
| `tgkit next` | máy trạng thái `prepared → analysis → design → review(r) ⇄ redesign(r) → coverage_calc → coverage_llm → bundle → awaiting_approval`; hash đầu vào gồm cả file `.md` của agent | `pipeline.py`, `manifest.py` |
| `tgkit pack` | input pack theo đúng phạm vi được phép thấy | `designer._payload`, `reviewer._payload`, `coverage._payload` |
| `tgkit accept` | kiểm schema, đánh ID BR/AC/TC, gắn mã spec, gộp kết quả | `analyzer.normalize`, `designer._fix_tc_ids` |
| `tgkit check`, `coverage`, `bundle` | kiểm tra tất định, coverage, bundle | `checks.py` |

Môi trường: một venv dùng chung tại `ASTEC-Agent-Workflows/.venv`, cài `tgkit` dạng editable. Orchestrator gọi `tgkit` theo đường dẫn tuyệt đối dựng từ `$CLAUDE_PROJECT_DIR`.

**Nghiệm thu:** pytest offline chạy trọn một spec bằng JSON giả, đi đến `awaiting_approval`.

**✅ Kết quả (2026-12-10):** `agentic/tgkit` có các lệnh `prepare`, `next`, `accept`, `schemas`; 16 test offline pass. Xem [agentic/README.md](../../workflows/brd-driven-automated-testing-workflow/agentic/README.md). Điểm khác so với thiết kế ở trên:
- Không có lệnh `check`, `coverage`, `bundle`, `pack` riêng: `tgkit next` tự chạy mọi bước code rồi mới trả việc cho subagent. Orchestrator chỉ còn `dispatch` → `accept`, không có action `run`.
- Không có hash riêng cho từng bước: input pack chứa mọi đầu vào (kể cả hash context/spec/ví dụ mẫu); hash task = hash(pack, file chỉ dẫn agent).
- Số lần task bị từ chối do code đếm (`max_task_failures`); `next` tự giao lại task kèm lỗi.
- `test_design_rules.md` được gộp vào `context/shared.md` (cùng quy ước, thuật ngữ); subagent không đọc file quy tắc riêng.
- Model theo từng subagent đặt trong frontmatter, `config.yaml` của tgkit không còn `model`/`effort`.
- Venv dùng chung: `ASTEC-Agent-Workflows/.venv` (đã thêm `ASTEC-Agent-Workflows/.gitignore`).

### Giai đoạn 2: Năm subagent (`plugins/testgen/agents/`)
Khung chung của mỗi file: frontmatter (`name`, `description` ghi rõ "chỉ dùng khi orchestrator testgen giao task", `tools: Read, Write`, `model`); sau đó các mục **Vai trò**, **Nhiệm vụ** (nội dung INSTRUCTIONS cũ), **Hợp đồng** (đọc gì, ghi duy nhất file nào, theo schema nào), **Cấm**, **Tự kiểm trước khi kết thúc**.

| Subagent | Đơn vị mỗi lần gọi | Nguồn chỉ dẫn |
|---|---|---|
| `requirement-analyst` | 1 spec (kể cả ảnh) | `analyzer.py` |
| `test-designer` | 1 requirement (và chế độ làm lại) | `designer.py` + `templates/testcases/` |
| `test-reviewer` | 1 module, context mới | `reviewer.py` |
| `coverage-analyst` | 1 spec | `coverage.py` |
| `spec-consolidator` | 1 project | `consolidator.py` |

**Nghiệm thu:** từng subagent chạy trên `login_spec.md` và qua `tgkit accept` sau tối đa một lần sửa.

**✅ Kết quả (2026-12-10):** 4 subagent của luồng một spec đã có chỉ dẫn đầy đủ (Nhiệm vụ lấy nguyên từ INSTRUCTIONS legacy) và chạy thật trên `login_spec.md`; `spec-consolidator` có chỉ dẫn, chạy thật ở Giai đoạn 4. Model: `haiku` cho cả 5 (giống legacy, để so sánh công bằng).

- 13 task (analysis, 8 design r0, review r0, design r1, review r1, coverage) **đều qua `accept` ngay lần đầu**; đi đến `await_approval`.
- Tuân thủ hợp đồng (kiểm qua transcript): chỉ dùng Read/Write; 30/30 lần ghi nằm trong `work/out/`; không đọc file của task khác; mọi lời gọi chạy `claude-haiku-5-5`.
- Vòng rà soát hoạt động như legacy: reviewer bắt 2 lỗi major thật (dữ liệu BVA ghi sai độ dài chuỗi), chỉ REQ-AUTH-002 được thiết kế lại; case bị bỏ khi làm lại đều có finding `duplicate` đề nghị.
- Thời gian khoảng 11 phút (orchestrator tạm bằng script, 4 task song song).

| LOGIN | Legacy (baseline) | Bộ mới |
|---|---|---|
| Requirement | 16 | 8 |
| Test case | 137 | 81 |
| BR/AC được phủ | 59/59 | 36/36 |
| Finding cuối (major) | 16 (2) | 23 (0) |
| Gap (major) | 10 (4) | 11 (5) |
| Token output / cache write / cache read | 336k / 508k / 60k | 240k / 550k / 967k (chỉ subagent, chưa tính orchestrator) |

**Việc chuyển sang các giai đoạn sau:**
- Requirement được tách thô hơn legacy (8 so với 16) dù chỉ dẫn giống nhau. Giả thuyết: legacy chạy analyzer với `effort: high`, subagent chưa đặt effort. Kiểm `effort:` trong frontmatter và so lại ở Giai đoạn 6.
- LLM đếm sai độ dài chuỗi trong dữ liệu BVA. Có thể thêm kiểm tra tất định vào `tgkit` (so độ dài thực của chuỗi với số ký tự ghi kèm) để bắt trước reviewer.
- Vòng rà soát sau rà lại cả module, nên số finding minor có thể tăng (15 → 23); giống legacy.

### Giai đoạn 3: Orchestrator và hook
1. `skills/brd-test-design/SKILL.md`:
   - vòng lặp `next → dispatch/run → accept`;
   - quy tắc giao lại;
   - báo tiến độ;
   - dừng ở cổng duyệt;
   - danh sách việc bị cấm.
2. `hooks/hooks.json`:
   - `PreToolUse` gọi `guard.py`;
   - `SubagentStop` với `testgen:*` gọi `tgkit accept`, nếu lỗi thì trả lỗi để subagent sửa.

**Nghiệm thu:**
- `/testgen:brd-test-design evaluation/samples/login_spec.md` ra `testcases.xlsx`;
- chạy lại thì bỏ qua mọi bước;
- sửa `test_design_rules.md` thì chỉ chạy lại các bước bị ảnh hưởng;
- subagent ghi sai chỗ thì bị chặn.

**✅ Kết quả (2026-12-10):**
- `hooks/guard.py` (chỉ dùng stdlib):
  - PreToolUse: subagent bị gắn với task khi đọc input pack đầu tiên; sau đó chỉ được đọc các file trong `read`/`schema`/output của mình và chỉ được ghi output của mình. Phiên chính không được Write/Edit trong thư mục run. Agent không có tiền tố `testgen:` không bị ảnh hưởng.
  - SubagentStop: tự chạy `tgkit accept`; bị từ chối và còn lượt thì chặn kết thúc, gửi lỗi để subagent sửa ngay.
  - 8 test offline (tổng 24 test pass).
- `bin/tgkit`: Claude Code tự đưa `bin/` của plugin vào PATH, orchestrator gọi thẳng `tgkit`. (`$CLAUDE_PLUGIN_ROOT`, `$CLAUDE_PROJECT_DIR` không có trong môi trường của Bash tool.)
- Orchestrator chỉ còn vòng `tgkit next` → giao task (song song) → chờ → `tgkit next`; không tự gọi `accept` (hook làm).
- **Nghiệm thu thật** `/testgen:brd-test-design login_spec.md` (orchestrator sonnet, subagent haiku):
  - 17 task, đều được chấp nhận ngay lần đầu; 2 vòng thiết kế lại; khoảng 16 phút cho phần còn lại sau analysis (16:32:51 → 16:49:20).
  - Kết quả: 9 requirement, 91 test case, 38/38 BR/AC được phủ, 17 finding (0 major), 12 gap (2 major), 10 câu hỏi mở.
  - Orchestrator chỉ gọi `tgkit` và Agent, không đọc/sửa file run. Hook: 0 lần chặn nhầm; 34/34 lần ghi nằm trong `work/out/`.
  - Chạy lại: `await_approval` ngay. Sửa `test_design_rules.md`: từ `analysis` chạy lại; khôi phục quy tắc: lại `await_approval` (hash tất định).
- **Bài học:**
  - `allowed-tools` của skill chỉ có hiệu lực trong lượt đầu; sau khi subagent chạy nền xong, lượt mới không còn quyền đó. Cần quy tắc `"permissions": {"allow": ["Bash(tgkit:*)"]}` trong `ASTEC-Workspace/.claude/settings.json` (đã thêm).
  - Quy tắc quyền trong settings của project chỉ có hiệu lực khi workspace đã được trust (mở Claude Code tương tác một lần và chấp nhận). Với `claude -p` trên workspace chưa trust, dùng `--allowedTools "Bash(tgkit:*)"`.
  - Lệnh gộp (`R=...; tgkit ...; tgkit ...`) luôn bị đòi duyệt: skill yêu cầu mỗi lần gọi `tgkit` là một lệnh đơn.

### Giai đoạn 4: Project (nhiều spec)
1. `tgkit next` đọc `project.yaml`; mỗi spec có thư mục `specs/<ID>/`.
2. Spec lỗi thì project ở trạng thái `partial`.
3. Sau khi các spec xong: `tgkit merge-project` → `testgen:spec-consolidator` → `bundle`.
4. Tổng số subagent đồng thời không vượt `max_parallel_calls`.

**Nghiệm thu:** `project_sample.yaml` chạy xong, ID không trùng, có `consolidation.json`.

**✅ Kết quả (2026-12-10):**
- `tgkit/project.py`:
  - `Project.load` (kiểm tra yaml) và `prepare_project`: mỗi spec có run con ở `specs/<ID>/`, ID mang tiền tố `<spec_id>.`.
  - `merge` gộp các spec (gồm `merge_roles` → GAP-ROLE).
  - `consolidation_data` / `normalize_consolidation`: đánh GAP-X###, bỏ link cùng spec và link trùng.
  - `apply_consolidation` → `bundle`.
- `state.project_next` gom task của mọi spec rồi cắt theo `max_parallel`. Khi một spec lỗi, project ở trạng thái `partial` và trả error kèm gợi ý `tgkit reset`. Consolidation chỉ chạy khi có ≥2 spec.
- `tgkit prepare project.yaml` tự nhận ra project; `tgkit reset` xóa bộ đếm lỗi ở cả project và các spec con.
- 6 test project offline (tổng 30 test pass).
- **Nghiệm thu thật** `/testgen:brd-test-design project_sample.yaml` (orchestrator sonnet, subagent haiku), 16:57 → 17:33 (khoảng 36 phút):
  - 48 task (LOGIN 23, BOOKING 24, consolidation 1), đều được chấp nhận ngay lần đầu. Hai spec chạy song song.
  - Hook: 0 lần chặn nhầm; mọi lần ghi nằm trong `work/out/` của run. Chạy lại: `await_approval` ngay.
  - `bundle.json` có 375 ID, không trùng; có `consolidation.json`.

| | Agentic (LOGIN + BOOKING) | Legacy baseline |
|---|---|---|
| Requirement | 25 (12 + 13) | 30 |
| Test case | 202 (108 + 94) | 243 |
| BR/AC được phủ | 63/63 | 126/126 |
| Finding (major) | 43 (7) | 47 (5) |
| Gap (major) | 20 (10), gồm 4 gap liên spec | 25 (11) |
| Liên kết chéo | 6 | 7 |
| Thời gian | ~36 phút | ~19 phút |

- **Lưu ý (xử lý ở Giai đoạn 6):**
  - Số BR/AC khác baseline (63 so với 126) do requirement được tách khác nhau, nên tỉ lệ phủ không so trực tiếp được. Ở Giai đoạn 6 cần so theo đoạn spec.
  - Còn 7 finding major sau vòng cuối, vì đã chạm `max_review_rounds=2`. Bundle giữ lại các finding này để QA xem.
  - Chạy chậm gần gấp đôi legacy: các bước tuần tự trong từng spec (analysis → design → review) và độ trễ khởi động subagent. Có thể tăng `max_parallel` hoặc gom design theo module.
  - Requirement vẫn được tách thô hơn: giả thuyết về `effort` ở Giai đoạn 2 vẫn còn mở.

### Giai đoạn 5: Human Approval
Chép `exporter.py` và `review.py` sang `tgkit export/import/approve`, giữ nguyên các cột Excel và 6 điều kiện duyệt. Chép phần test tương ứng.

**Nghiệm thu:** chạy được vòng export → sửa Excel → import → `approve --check` → `approve` → `approved_spec_v1.json`.

**✅ Kết quả (2026-12-11):**
- `tgkit/exporter.py`, `tgkit/review.py` chép từ legacy. Giữ nguyên tên sheet/cột, cách đọc lại, 6 điều kiện duyệt, quy tắc version (không ghi đè, nội dung không đổi thì không tạo version mới) và `bundle.json` không bị sửa. Các model `ReviewState`, `ApprovedSpec`... được chép vào `tgkit/schemas.py`. Thêm dependency `openpyxl`.
- Lệnh mới: `tgkit export`, `tgkit import [--xlsx]`, `tgkit approve --check | --by <tên>`; mọi lệnh in JSON, đường dẫn tuyệt đối.
- `tgkit next` ở cổng duyệt tự xuất `testcases.xlsx` + `checklist.md` khi chưa có hoặc khi `bundle.json` đổi. Nếu QA đã sửa Excel thì file được sao lưu trước. Kết quả kèm `review` (blockers, bản đã duyệt). Bản duyệt mới nhất còn khớp `bundle.json` thì trả `action: "approved"`.
- Skill:
  - nhận thêm đầu vào là thư mục run có sẵn;
  - mục 3 báo Excel, điều kiện chưa đạt và hướng dẫn QA;
  - mục 4 chỉ chạy import/check/export khi người dùng nhờ, và chỉ chạy `approve --by` khi người dùng yêu cầu duyệt rõ ràng và nêu tên người duyệt.
- Sửa một lỗi có từ legacy: `format_steps` gộp khoảng trắng bên trong bước, làm đổi dữ liệu test (ví dụ `'   '`). Trên p4, import nguyên trạng báo 2 case "đã sửa"; sau khi sửa thì 0.
- 9 test duyệt offline (chép từ legacy test_review.py, thêm xuất tự động, sao lưu, CLI, project). Tổng 39 test pass.
- **Nghiệm thu thật:**
  - Trên bản sao p4-project_sample (dữ liệu LLM thật), đóng vai QA: duyệt 202 case, sửa 266 ô `[CẦN XÁC NHẬN]`, trả lời 22 câu hỏi, quyết định 10 gap major → `import` (0 lỗi, blockers rỗng) → `approve --by` → `approved_spec_v1.json/.xlsx/_checklist.md`.
  - Orchestrator (`claude -p`, 3 lượt liên tiếp trên p3-login):
    - Lượt 1 `/testgen:brd-test-design <run>`: báo bảng, đường dẫn Excel và hướng dẫn QA.
    - Lượt 2 "import giúp tôi": chạy `tgkit import` và báo đúng các blockers.
    - Lượt 3 "duyệt đi" (không nêu tên): từ chối, hỏi tên người duyệt, không sửa Excel thay QA.
- **Lưu ý:**
  - Khi QA chưa duyệt case nào, điều kiện 6 liệt kê mọi BR/AC là gap major, vì coverage được tính lại trên tập case đã duyệt (hành vi legacy). Ví dụ p3-login báo 40 so với 2 lúc chạy AI. Orchestrator đã tự giải thích, nhưng có thể cân nhắc chỉ hiện điều kiện này sau khi không còn case chưa duyệt.
  - Input pack lưu đường dẫn tuyệt đối, nên chép thư mục run sang chỗ khác làm `next` chạy lại từ đầu. Các lệnh duyệt không bị ảnh hưởng.

### Giai đoạn 6: So sánh và nghiệm thu Phase 1
1. `tgkit eval` trên samples và golden set: so với baseline legacy về số requirement, tỷ lệ BR/AC được phủ, gap major, finding, token, chi phí, thời gian.
2. Có thể dùng `claude plugin eval` để chạy bộ case cho plugin.
3. Tiêu chí đạt: chất lượng không thấp hơn legacy, chi phí trong mức chấp nhận được.

**Kết quả lần 1 (2026-12-11), chưa kết luận:**
- Công cụ:
  - `tgkit compare` (chỉ số tất định, gồm chỉ số theo đoạn spec để so được khi hai bên tách requirement khác nhau);
  - `tgkit eval` + subagent `testgen:eval-judge` + skill `/testgen:eval`: chấm độ phủ chéo hai chiều so với run legacy, hoặc recall so với golden set. Hook kiểm judge trả đủ case, không bịa ID; tỉ lệ do code tính.
  - 6 test mới (tổng 45 pass).
  - Golden set (`evaluation/golden/`) vẫn trống, nên tham chiếu là baseline legacy.
- `effort:` trong frontmatter của agent đặt theo `legacy/config.yaml`. Chỉ dẫn analyst của hai bên giống nhau, nên khác biệt còn lại nằm ở cách ra output: legacy dùng structured output một lời gọi, subagent tự ghi JSON bằng Write.

| project_sample | p4 (chưa đặt effort) | p6b (effort như legacy) | Legacy |
|---|---|---|---|
| Requirement / BR/AC (mỗi req) | 25 / 63 (2,5) | 25 / 65 (2,6) | 30 / 126 (4,2) |
| Test case | 202 | 259 | 243 |
| Đoạn spec được test case trích dẫn | 93% | 93% | 93% |
| Finding major còn lại / gap major | 7 / 10 | 5 / 11 | 5 / 11 |
| Liên kết chéo | 6 | 7 | 7 |
| **Recall**: case legacy được phủ | 183/243 (75%) | 186/243 (76%) | |
| **Reverse**: case mới có trong legacy | 164/202 (81%) | 216/259 (83%) | |
| Chi phí | không đo | 3,42 USD (orchestrator sonnet 1,49 + subagent haiku 1,93) | 1,22 USD |
| Thời gian | ~36 phút | ~41 phút | ~19 phút |
| Chi phí một lần eval (13–15 task judge) | 0,76 USD | 0,97 USD | |

- Effort làm tăng số case (202 → 259) và số finding major giảm về bằng legacy, nhưng recall gần như không đổi (75% → 76%). Các case bị sót phần lớn là biến thể chi tiết của cùng một BR (cả hai trường trống, email nhiều @, cùng biên nhưng theo từng vai trò), khớp với việc trích ít BR/AC hơn.
- **Chưa kết luận được về chất lượng:** chưa biết hai lần chạy legacy khớp nhau bao nhiêu. Nếu recall giữa hai lần chạy legacy cũng khoảng 75%, bản mới ngang legacy; nếu cao hơn hẳn, bản mới thấp hơn.
- **Chi phí** gấp 2,8 lần legacy; riêng orchestrator chiếm 44% (đọc lại 7,7 triệu token cache qua các lượt). Thời gian gấp 2,2 lần.
- Việc tiếp theo:
  1. **Hiệu chuẩn:** chạy legacy lần 2, eval legacy 2 so với legacy 1 (~1,2 + ~1 USD).
  2. Nếu bản mới thấp hơn: thử analyst ghi BR/AC theo từng mục spec, hoặc tách analysis thành 2 bước (requirement rồi BR/AC theo module).
  3. **Chi phí:** thử orchestrator `haiku`; gom design theo module để giảm số lượt.

### Giai đoạn 7: Tài liệu và onboarding
`agentic/README.md`, và hướng dẫn cho dev:

```
git pull
python -m venv ASTEC-Agent-Workflows/.venv && pip install -e ASTEC-Agent-Workflows/workflows/brd-driven-automated-testing-workflow/agentic
cd ASTEC-Workspace && claude          # trust thư mục, chấp nhận cài plugin (hoặc: claude plugin install testgen@astec --scope project)
/testgen:brd-test-design <spec> --out <run>
```

**✅ Kết quả (2026-12-11):**
- Hướng dẫn cho dev và QA: [docs/guides/testgen.md](../guides/testgen.md). Gồm cài đặt lần đầu (Windows và macOS/Linux), sinh test case (một spec / project, thời gian và chi phí tham khảo), duyệt trên Excel và 6 điều kiện, bảng xử lý sự cố, phần dành cho người bảo trì.
- `tgkit doctor`: kiểm venv, thư viện, `python` cho hook, file agent, quy tắc, context, plugin, settings (marketplace, plugin, quyền `Bash(tgkit:*)`), trust; mục chưa đạt kèm `fix`. 2 test (tổng 47 pass).
- Phát hiện khi viết doctor: trust trong `~/.claude.json` lưu theo key phân biệt hoa thường. VS Code ghi `d:/ASTEC-Workspace`, còn `claude` từ terminal tra `D:/ASTEC-Workspace`, nên quyền trong settings bị bỏ qua ở terminal (đây là lý do các lần `claude -p` báo "workspace has not been trusted"). Doctor báo đúng trường hợp này; hướng dẫn có cách xử lý.
- README của repo, workflow, plugin và agentic trỏ tới hướng dẫn. Plugin lên `0.2.0`.
- Đã thử cài `tgkit` vào venv mới tinh theo hướng dẫn: thành công. Phải cài kiểu editable (`-e`), vì `config.yaml` được tìm cạnh package.

Thứ tự thực hiện: 0 → 1 → 2 → 3. Giai đoạn 4 và 5 làm song song sau khi Giai đoạn 3 chạy được với một spec, rồi đến 6 và 7.

## 6. Rủi ro

| Rủi ro | Cách xử lý |
|---|---|
| Orchestrator bỏ bước hoặc tự sửa kết quả | Trạng thái do `tgkit next` quyết; `guard.py`; giới hạn số lần giao lại |
| Subagent trả JSON sai | `tgkit accept` + hook `SubagentStop` |
| Chi phí tăng vì mất prompt caching dùng chung | Đo ở Giai đoạn 6; pack rút gọn spec theo `source_refs`; model nhẹ cho Designer |
| Hook của testgen ảnh hưởng workflow khác | `guard.py` chỉ xử lý khi `agent_type` bắt đầu bằng `testgen:` |
| Dev chưa cài plugin hoặc thiếu python, venv | Hướng dẫn ở Giai đoạn 7; `tgkit` kiểm tra môi trường và báo lỗi rõ |
| Golden set đang trống | Tạm dùng baseline legacy; cần QA lead bổ sung 2–3 bộ đã duyệt |
