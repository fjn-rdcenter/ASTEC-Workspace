# Knowledge (tl4)

| File or folder | Content | Read when |
|---|---|---|
| `system-overview.md` | Functions, ownership by function, source trust order, dependencies, versions | Before a task in this scope |
| `autosearch.md` | AutoSearch after dish-in: dish and anchor detection, per-well flow, retry, Manual Search | The task touches AutoSearch or well / embryo detection |
| `autofocus.md` | Anchor AF, embryo AF methods (Membrane new / old, Envelope), manual AF, focus measures | The task touches focus |
| `continuous-z-capture.md` | Time-lapse capture with continuous Z (takt mode): planning, timing, detection image | The task touches capture timing or takt mode |
| `focus-stacking-tone-curve.md` | Focus stacking (深度合成) and tone curve | The task touches the composite image |
| `xyz-stage-motor.md` | XYZ stage hardware, Modbus registers, speeds, Z evacuation, alarms, retry | The task touches the stage or the motor drivers |
| `errors-messages.md` | Message IDs, abnormality levels, motor alarms on the imaging paths | The task touches an error, alarm or notice |
| `settings-ini.md` | INI keys of the imaging and shooting flow, defaults and ranges | The task touches a setting |
| `image-scale-pixel-mm.md` | µm per pixel, image geometry, slice capture and stacking alignment | You convert pixels to µm or reason about image geometry |
| `aiic-basic-design.md` | AIIC basic design (BD) of the TL4 modules | You need the AIIC design view |
| `decisions.md` | Decisions of the PL-BrSE and checked facts, newest first | You need why something is as it is, or a reported result |
| `openproject-docs-qa.md` | Facts and decisions from the AST-TL4 Docs and QA tickets | You need what was agreed in a ticket |
| `design-vs-software.md` | Old design versus delivered software (C-01…C-171), with status | A design document and the software disagree |
| `open-questions.md` | Open items of design-vs-software, by who must answer | You plan questions to AIIC, Khối 3 or ASTEC |
| `external-docs/` | Summaries of 44 external documents with their authority | You need what a document specifies |
