# Interfaces

Contracts between two scopes. This is the only place where one scope learns about another. Write at contract level only: the data exchanged, its format, who writes it, who reads it, and when.

| File | Sides | Read when |
|---|---|---|
| `tl4-to-image-intelligence.md` | TL4 → Engine and Viewer, through the NAS folders and `DishInfo.ini`. The Viewer also writes some dish files back | The task changes what TL4 writes to the NAS, or how the Engine or Viewer reads TL4 data |
| `image-intelligence-to-astec-ai.md` | Engine → AI pipelines (analysis versions 2.0 to 4.2) and the result files | The task touches the AI input images, a pipeline version or the result files |

Channels inside Image Intelligence (Engine ↔ Viewer, Viewer ↔ Transfer, Viewer ↔ EMR API) belong to the `image-intelligence` scope. The boundary between Image Intelligence and the LifeWhisperer module is not yet described.
