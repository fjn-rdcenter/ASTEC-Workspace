---
type: reference
owner: AIIC
updated: 2026-12-17
sources: [doc:VI-ASTEC-ApplicationDevelopementReport#slides-2-8, doc:20251027_Report#slides-44-61]
---
# Release history as reported to ASTEC

From two AIIC (FUJINET R&D Center) reports: the application development report of 2026-03-12 (AD-R, 9 slides) and the application part of the report of 2025-10-27 (R61, slides 44–61). The delivered software is later than every release listed here (1.0.80 / 1.0.82). Where they differ, the delivered software wins.

## Image Intelligence releases (AD-R)

| Version | Date | Change |
|---|---|---|
| 1.0.39 | 2025-11-13 | Annotation export to Excel in two modes: clinic and research |
| 1.0.40 | 2025-11-17 | Fix: no 1PN / 2PN verdict when analysing TL3 / TL4 time-lapse near real time |
| 1.0.42 | 2026-01-08 | New pipeline integrated for all FJS AI models |
| 1.0.43 | 2026-01-15 | AI pipeline version selectable in the Engine. Engine analyses TL4 data (Pod dish, 15 wells) |
| 1.0.46 | 2026-01-29 | No FJS AI analysis or display when a frame does not have 11 slices. Fix: the Engine did not restart after a pipeline change. More detailed Engine error log |
| 1.0.47 | 2026-02-05 | Engine language change without restart |
| 1.0.48 | 2026-02-11 | The Viewer checks only `1Cell-Slice` ≠ 11 before showing AI results. Engine writes results in the order the Viewer reads (the Pod dish type was wrong) |
| 1.0.50 | 2026-02-27 | Click on a DC1 / DC2 result jumps to that frame. CPU / RAM log in the Engine. TL3 shooting period 9 → 14 days |

Releases 1.0.51 to 1.0.79 are not in the reports.

## Work in 2025 (R61)

| Work | Period | Man-months | Status in the report |
|---|---|---|---|
| LifeWhisperer model integration redone on Python 3.7, because the inference results on Python 3.10 deviated from the LifeWhisperer web version (results then match the web version) | 2025-03-17 – 03-31 | 1 | done |
| Oocyte model integration | 2025-04-01 – 04-28 | 2 | done |
| Feedback function (Image Intelligence, demo app, Transfer) | 2025-05-05 – 07-16 | 10 | done |
| AI result display and polygon labelling | 2025-07-01 – 08-18 | 6 | in progress |
| Separate oocyte application | 2025-07-01 – 12-31 | 12 | in progress |
| Prepaid tax in the LifeWhisperer web app | 2025-03-20 – 04-18 (or 04-23) | 2 | done |

- Feedback: key-point feedback on AI results; Transfer uploads images and feedback to AWS after treatment; the demo app loads faster by turning one embryo's images into 11 videos, one per slice; the purpose is better AI accuracy.
- Polygon labelling: polygon drawing for AI display and annotation in Image Intelligence and the demo app; polygon labelling in Label Studio; a new AI02 model that shows the MicroPN position.

## Other applications

These are not classified as project items yet (PL-BrSE, 2026-11-18). Facts only.

- **Astec Oocyte Intelligence** 1.0.0 (2025-12-31): licence (online only), login, patient management (also from a memory card), oocyte analysis, results, export, an API to share patient data with Image Intelligence. 1.0.1 (2026-02-11): account management, new licence module (online and offline, checks the oocyte right), several images per patient, Excel export; images are added manually only: reading patient data from a memory card in TL3 / TL4 structure was removed because it needed too much dummy data in `dishinfo.ini` (AD-R - slide 6).
- **LifeWhisperer web app** 3.0.13 (2025-12-18): prepaid information and purchase flow for clinics, tax at payment, test and staging environments. Not in production yet (JP, SG, CA, EU), waiting for ASTEC acceptance.
- **Labelling tool**: polygon and ellipse labels.

## Plans (AD-R, slide 8)

| Line | Planned |
|---|---|
| Image Intelligence | New FJS AI models, maintenance, changes on ASTEC request |
| Oocyte Intelligence | Patient sync with Image Intelligence, licence information in the settings |
| LifeWhisperer web app | Prepaid in production, multiple languages for the admin and distributor pages |
| Astec Toolbox (proposal) | Standard structure and versioning of packages and installers; one tool that installs and updates all Astec applications |

## Conflicts

- The report places the oocyte model on Python 3.7. The delivered software runs the oocyte part on the Engine's Python 3.10 and only the blastocyst part on Python 3.7.
- The report places the "slices ≠ 11" handling in 1.0.46 (2026-01-29). Change markers in the Viewer are dated January 2025.
