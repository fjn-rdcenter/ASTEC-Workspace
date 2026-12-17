---
type: reference
owner: quan-nm2
updated: 2026-12-17
sources: [doc:embryo-explorer-1.1.1, doc:EE-source-export-20261112]
---
# Content model of Embryo Explorer 1.1.1

The data model of the content inlined in the built app 1.1.1 (one content object of 455,179 characters). Field lists come from reading every record (2.4_Research_H, 2026-11-12, T-20261112-04). The base language of all text fields is Vietnamese.

On the authoring side each group is one content file in the Embryo workspace, validated against a schema at build time; `sources` is generated from the source register SOURCES ([content-pipeline](content-pipeline.md)). IDs and names of every record: [content-catalogue](content-catalogue.md).

## Groups

| Group | Records | Role |
|---|---|---|
| `stages` | 10 | Development stages shown on stage pages |
| `milestones` | 37 | Morphokinetic events, observation times, derived indexes |
| `parts` | 47 | Structures tagged in figures (tooltip text) |
| `phenomena` | 42 | Things to recognise on time-lapse |
| `gardner` | 21 | Gardner expansion / ICM / TE grades and ranking rules |
| `glossary` | 75 | Terms EN / VI / JA |
| `sources` | 558 | Source registry ([sources registry](../../shared/knowledge/domain/embryology/sources-registry.md)) |
| `carnegie` | 23 | Carnegie stages CS1–CS23 |
| `scenarios` | 13 | Keyframe timelines for the player |
| `images` | 0 | Real photos (none in this build) |
| `afterD7` | 6 | Implantation steps |
| `cryo` | 8 | Cryopreservation steps |
| `ask` | 26 | Observation → candidate phenomena |
| `free` | 7 | Look-alikes that are not phenomena |
| `abbreviations` | 61 | Abbreviation dictionary |

## Common fields of sourced records

| Field | Meaning |
|---|---|
| `id` | Key inside the group (kebab-case; Vietnamese without diacritics for many phenomena, e.g. `noan-khong-lo`) |
| `kind` | `stage`, `milestone`, `part`, `phenomenon`, `expansion` / `icm` / `te` / `rule`, `carnegie`, `scenario`, `implantation-step`, `cryo-step` |
| `docRef` | `embryo-development/<file>.md#<anchor>` — the place in the embedded documents the record was derived from; opens `/docs/<file>?a=<anchor>` |
| `cite[]` | `{src, loc?{kind, ref}, docRef?}`; `loc.kind` in the data: table, section, appendix, methods (the UI also has labels for figure, page, supplement; the app also reads an optional `loc.label`, `url`, `pdfPage`, unused in v1.1.1). The source type also allows `read`, `url`, `pdfPage` on a cite and `p25`, `p75` in `num`. The authored records carry `researchRef` and `updated`, which the build strips |
| `evidence` | `verified`, `needs-check`, `conflict` (the app also knows `contradicted`) |
| `explain` | `{plain, tl4}` — plain-language explanation and the "TL4 relevance" note (labelling / detection hint) |

## Sourced value object

Used by `milestones.icsi / ivf / istanbul2011 / threshold`, `phenomena.rate / prognosis / timing`, `parts.size`, `cryo.kpi`, `carnegie.ageDays`, `afterD7.day`:

```
{ evidence,
  values: [ { num: { median?, p3?, p97?, min?, max?, mean?, sd?, text?, derived?{rule, from} },
              unit, population?, label?, cite[] } ],
  display?: { primary, template, text? },
  note? }
```

- `unit`: `hpi`, `h`, `um`, `percent`, `day`, `ratio`, `none` (the formatter also knows `h-post-tpnf`, `um2`, `count`).
- `display.template`: `text`, `threshold`, `median`, `min-max`, `range-of-values` (the formatter also handles `approx-median`, `median-range`). `display.primary` = index of the value shown in explain mode; deep mode lists all values with their labels.
- Several values with `evidence: conflict` = sources disagree; the citation popover lists each source's value.

## Group-specific fields

| Group | Fields (besides the common ones) |
|---|---|
| `stages` | `order`, `day`, `route`, `name`, `svg`, `parts[]`, `observe[]`, `phenomena[]`, `carnegie?` |
| `milestones` | `mkind` (event 19 / observation 8 / index 10), `symbol`, `name`, `stage`, `definition?{eshre2020, rule, ciray2014?}`, `icsi?`, `ivf?`, `istanbul2011?`, `onStagePct?{icsi, ivf, cite}`, `formula?`, `threshold?`, `hardToDetect?` |
| `parts` | `term`, `layer` (visible 33 / marker 9 / molecular 5), `stages[]`, `look`, `tooltip{short, long}`, `visibility` (hmc 42 / stain-only 4 / polscope-only 1), `size?` |
| `phenomena` | `name`, `abbr?`, `group` (oocyte 6, zygote 7, cleavage 16, morula 3, blastocyst 9, post-warm 1), `severity` (atypical 21, adverse 13, normal 5, technical 2, positive 1), `when{basis: stage / milestone / measured, from?, to?, cite?, docRef?, note?}`, `definition{text, variants?[{label, text, cite}]}`, `onTimelapse[{frame, text, svgFrame?}]`, `confusedWith[{target, decisiveSign, framesNeeded, docRef}]`, `detectDifficulty` (int), `detectNotes?`, `svg`, `svgIsStage?`, `label?{tl4}`, `rate?`, `prognosis?`, `timing?`, `deep?{text}`, `scenario?` |
| `gardner` | `kind`, `grade?`, `text`, `svg?` (expansion) / `svgGroup?` (ICM / TE variant), `order?` and `context?` (rules: both / frozen-d5-d6) |
| `glossary` | `en`, `vi`, `ja?`, `abbr?`, `jaNote` (ok / unverified / en-kept / changed), `jaAlt?[]`, `locked`, `extra`, `explain{plain, tl4?, seeAlso?[]}`, `docRef` |
| `sources` | see the [sources registry](../../shared/knowledge/domain/embryology/sources-registry.md) |
| `carnegie` | `cs`, `ageDays` (sourced value), `features` |
| `scenarios` | `name`, `method` (icsi 12 / ivf 1), `postWarm`, `morph` (linear 8 / step 5), `keyframes[{t (hpi), svg, cellCount?, label?, durationMin?, morphParam?{boundary}, diameterRel?, note?}]` — 217 keyframes in total |
| `afterD7` | `order`, `name`, `day` (sourced value), `carnegie` |
| `cryo` | `order`, `name`, `detail`, `postWarmFlag`, `kpi?` |
| `ask` | `stage` (noan, hop-tu, phan-cat, phoi-dau, phoi-nang, sau-ra-dong), `observation`, `candidates[{target, decisiveSign, framesNeeded?}]`, `docRef` |
| `free` | `name`, `explain{plain, tl4}`, `docRef` |
| `abbreviations` | `abbr`, `full`, `en`, `kind` (term 37, org 10, index 4, unit 3, milestone 3, score 2, day 1, product 1), `docRef?`, `link?`, `match?` (regular expression) |

`phenomena.when.from / to` is either a number of hours, or `{milestone, q}` with `q` = `p3` / `median` / `p97`, or `{axis: "end"}`; the timeline turns it into the window in which a phenomenon "can occur" for the chosen method.

## Cross-references

| From | To |
|---|---|
| `stages.parts[]`, figure `terms[]` | `parts.id` |
| `stages.phenomena[]` | `phenomena.id` |
| `stages.carnegie`, `afterD7.carnegie` | `carnegie.id` |
| `milestones.stage` | `stages.id` |
| `phenomena.scenario` | `scenarios.id` |
| `*.svg`, `onTimelapse.svgFrame`, `keyframes.svg` | figure file, optional `#fN` frame ([figures](figures.md)) |
| `confusedWith.target`, `candidates.target` | `phenomena:<id>`, `free:<id>`, `parts:<id>` |
| `glossary.explain.seeAlso[]`, `abbreviations.link` | `<group>:<id>` |
| `cite.src` | `sources.id` (alias → canonical) |
| `sources.usedIn[]` | `<group>:<id>` back-links, generated at build |

Integrity checks on v1.1.1: all 41 cited source IDs exist; all 43 figure files referenced by content exist; all 47 figure terms exist in `parts`.

## Derived at run time (not stored)

- Lookup maps per group, search index, abbreviation matcher, phenomenon time windows, content hash.
- Translated text: on a language change the EN / JA strings are written over the Vietnamese fields of this same content object ([translation](translation.md)).

Generated at build, not at run time: `sources[].usedIn`, the docs manifest, the figure data ([content-pipeline](content-pipeline.md)).
