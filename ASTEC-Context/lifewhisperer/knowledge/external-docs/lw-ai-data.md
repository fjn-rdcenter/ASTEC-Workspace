---
type: reference
owner: quan-nm2
updated: 2026-12-10
sources: [doc:PDPROJ-1-WI-02, doc:PDPROJ-1-WI-03, doc:PDPROJ-1-WI-04, doc:PDPROJ-1-WI-05, doc:PDPROJ-1-WI-06, user:quan-nm2@2026-11-18]
authority: vendor
---
# LW-AI — Life Whisperer AI data selection, training, V&V and productionization

Old design of the third-party Life Whisperer product (TechTransfer documents of Life Whisperer Diagnostics), reference only: the PL-BrSE classed the set as "old LW design, for reference" on 2026-11-18. Where it differs from the software ASTEC uses, the delivered software wins. How ASTEC runs LifeWhisperer: [image-intelligence system overview](../../../image-intelligence/knowledge/system-overview.md). Credentials, hosts, cloud account and bucket names, clinic names, people and addresses are not copied.
## 1. Document list
| Doc code | Title | Rev | Purpose (one line) |
|---|---|---|---|
| PDPROJ-1-WI-02 | Data Selection Protocol | Rev.1 | Cleanse and sub-select the training data (UDC, ODDS) before model training (embryo). |
| PDPROJ-1-WI-02-LWO | Data Selection Protocol - Oocytes | Rev.0 | Same, for oocyte data held as Federated Datasets (LDC replaces UDC). |
| PDPROJ-1-WI-03 | AI Model Training | Rev.1 | How models are trained with ember / Model Monitor, incl. servers, decentralized and MLflow set-up. |
| PDPROJ-1-WI-03-LWO | Federated AI Model Training - Oocytes | Rev.0 | FedAI CLI workflow: federated datasets, train / test / ensemble jobs, result export. |
| PDPROJ-1-WI-04 | AI Model Verification and Validation Protocol | Rev.1 | Select constituents, build ensemble, report on test sets, software V&V (embryo). |
| PDPROJ-1-WI-04-LWO | AI Model Verification and Validation Protocol - Oocytes | Rev.0 | Same, for oocytes (Log Loss primary metric). |
| PDPROJ-1-WI-05 | Life Whisperer Software Program Model Use | Rev.2 | Steps in the application to run the model and collect results (embryo). |
| PDPROJ-1-WI-05-LWO | Life Whisperer Software Program Model Use - Oocytes | Rev.0 | Same, for oocytes. |
| PDPROJ-1-WI-06 | AI Model Productionization Protocol | Rev.1 | Freeze, copy, harmonise code / config, verify environment, copy to regions (embryo). |
| PDPROJ-1-WI-06-LWO | AI Model Productionization Protocol - Oocytes | Rev.0 | Same, for oocytes (FedAI / docker wording). |

Common: controlled records are in Greenlight Guru; code in the "ember" Bitbucket repository; scientific records in a company Dropbox release folder per release and month (path not copied). Rev numbers are from the file names.

## 2. Pipeline overview (inference from the cross-references, Suy luận cao:
| Step | Embryo (LW) | Oocyte (LWO) |
|---|---|---|
| 1 Data selection | WI-02: UDC → optional ODDS → testing selection | WI-02-LWO: LDC → optional ODDS → testing selection |
| 2 Training | WI-03: ember (PyTorch) via Model Monitor | WI-03-LWO: FedAI CLI, federated training |
| 3 Selection + V&V | WI-04 | WI-04-LWO |
| 4 Productionization | WI-06 (runs in parallel with V&V) | WI-06-LWO |
| 5 Model use test / post-production | WI-05 | WI-05-LWO |

## 3. Data selection (WI-02, WI-02-LWO)
- Preliminary: agree a raw dataset (with label noise), labels and classes; process runs **before** training. Embryo: used only from FEB 2020 on (WI-02 Records). Method relies on patents WO 2021/196588 A1 (UDC; WI-02 wording) and, for oocytes, LDC variant (WI-02-LWO §Preliminary).
- Test Sets are not used in cleansing (only training and validation sets); cleansing a Test Set means putting it into train / validation, which may bias models (WI-02 §Preliminary).
- Preliminary model selection: 3-6 contrasting architectures (e.g. ResNet-50, DenseNet-121) from the ember training library; pre-release job lists kept with it. k-fold cross-validation (example: 5 folds; at least 2 so each validation image trains in another run).
- **Segmentation Streams**: images segmented one way (Full, Zona Pellucida, Intrazonal Cavity "IZC") stay in separate training sets up to the ensembling in WI-04; alternative = Mixed Segmentation (all voting together).

| Stage | Content (WI-02) | Output |
|---|---|---|
| 1 Data Cleansing (UDC) | UDC models per fold run to convergence on the Primary Metric, then inferred on whole train + validation sets; models voting "incorrect" give an "aggressiveness" threshold (heuristic: >=1 model wrong, cumulative histogram, or fixed percentage); applicable overall or per class (class balancing; exact size by mean confidence) | Cleansed dataset(s) per segmentation; shared Local Test Set for streams (example 400 images, set class ratio) |
| 2 (optional) Multi-Optimization | Retrain on cleansed data; UDCx2 (iterative); Single-/Multi-ODDS: features from second-to-last layer, embedding (UMAP or t-SNE) with dimension reduction, diversity metric (e.g. cosine similarity), k-NN constraint against opposing class, density-based Prototype Selection (parameter eta); Multi-ODDS = histogram of model agreement | Datasets of several sizes per segmentation |
| 3 Testing Selection | Training runs only to compare dataset variants (not ML parameters); pick by Primary Metric on shared Validation Set (Local Test Set); optional combine sub-selections (e.g. per-chromosome genetic models), optional Translatability study | >=1 dataset (per segmentation) with Training, Shared Validation, Test |
| 4 Dovetail with V&V | Local Test Set becomes Validation Set; streams preserved | Input to WI-04 → final Ensemble |

Checklist: in Greenlight Guru.

### 3.1 LWO differences (WI-02-LWO)
- Data collected under an Oocyte Competency R&D protocol; datasets are **Federated Datasets**, never accessed directly; de-identified records exported via the FedAI CLI (see §4.2).
- No overall hold-back validation set (each node has its own); the Test Set is the hold-back. Sets: trainval, Cleansed Test Set, Blind Test Set, DBL (double-blind) Set; Blind / DBL not used in cleansing.
- **LDC** (Label-clustering Data Cleansing) replaces UDC: 1-5 voting models are enough (UDC needed ~15-25 via CV); label-noise threshold typically near 30 %; applied per class if wanted; histograms from an ember experiment script; cleansed dataset defined by excluding image IDs in a FedAI parameter file. Test percentage: 0 for the LDC run, 10-20 afterwards.
- Shared set for several LDCs / streams = **Intersection Test Set**. New loss functions in ember (e.g. GENLoss, hybrid with Teacher models). FedAI parameters vs ember parameters distinguished.
- Positive class example: oocyte reaching blastocyst of a given grade (3BB, Gardner scale) by Day 5 or 6; labels may differ between LDC and later models.

## 4. Training (WI-03, WI-03-LWO)
### 4.1 WI-03 (embryo, Rev.1) — large; skimmed (headings + key facts)
| Topic | Facts |
|---|---|
| Old process | Mapping CSV assigns images to TRN / VAL / TEST; job lists as text files; separate job runners for deep-learning and classical CV / ML jobs (descriptors e.g. GFTT; classifiers SVM / RF). Images on S3 (no local image storage; VeraCrypt no longer used). Advice: 10-20 seed randomisations of the same data to choose the best split, confirm with a contrasting model |
| Model sets | "LW General Model (GM1)" job lists (DL and CV); OCT 2019 and FEB 2020 models = ensembles on UDC-cleaned data (resnet50 / resnet101 / densenet variants, Full / Zona / ICM segments); runs logged under "OCT 2019 Model Runs" / "FEB 2020 Model Runs" |
| Technical comments | ResNet high single-set accuracy; DenseNet generalises better but converges to local minimum fast; custom losses / random rotation no clear gain; SVM / RF 10-20 % less accurate than best DL and poor probabilities, little gain in ensembles |
| Model Monitor | Web app (Django, PostgreSQL DB, encrypted DB folder) on AWS that launches training servers; start / restart / backup scripts in a "scripts" Bitbucket repo; host, IPs and login details present in source: not copied |
| Training servers | AWS deep-learning AMI based, GPU instances; new AMI copied to 5 regions (encrypted), AMI IDs stored in Model Monitor DB; latest AMI name is recorded in the doc |
| Architectures in ember | lenet; resnet18/34/50/101/152, resnext50_32x4d, resnext101_32x8d, wide_resnet50_2/101_2; inceptionresnetv2, inceptionv4; densenet121/169/201/161; efficientnetb0-b3; detector fasterrcnn_resnet50_fpn; segmenter UNet with ResNet50 encoder |
| Decentralized training (embryo) | Standard PyTorch distributed training (world size, rank, backend gloo / nccl / mpi); data partitioned per node or by per-node mapping files; master node saves checkpoint to S3; Model Monitor node config table (instance type, AMI, security group, subnet) |
| Level-weighting loss | Sample / image level (hard-sample scaling), class level, distributed node level; gains reported about 1-2 % (class or node weighting on unbalanced data), about 1 % (sample level on balanced classes) |
| MLflow | MLflow tracking server (SQLite store, artifacts on S3) behind NGINX with basic authentication; experiments / runs / metrics / params tables described |
| Distillation (decentralized) | Separate repo "DecentralizedTraining"; params JSON + CLI override; MLflow experiment ids |
| Logging protocol | ember / PyTorch to Model Monitor message protocol; logs to CloudWatch |

### 4.2 WI-03-LWO (oocyte, Rev.0) — FedAI
- **Architecture**: FedAI = cost-efficient federated learning (patent WO 2021/056043 A1) using the FedAI CLI and the Clinical Data Portal (CDP). Data stays in regional production "nodes" (India, USA, Singapore / SE Asia, EU, Japan); test environments: local, AU development, USA development, USA staging. CLI calls an API; login session times out after about 15 min; per-region access granted by an admin.
- **Federated Dataset** = notional collection across nodes (JSON parameter file with unique name, filters, test percentage, blind %). Commands: create / list / view / delete dataset; same for jobs; view job steps.
- **Single-environment job**: FedAI parameters: epoch count, epoch selection (BEST / LAST), metric type, instance type; ember parameters subset (loss e.g. GENGR3M2, record ratio, batch size, validation size, device cpu, normalisation, segmentation style); the ember revision and the Docker library versions are recorded in the parameter file.
- **Multiple-environment job** (>=2 nodes): (1) each node trains a first number of epochs (e.g. 20); (2) Single Teacher cycles: models passed around a ring, student retrained 3-5 epochs by distillation, in parallel; (3) Multiple Teacher cycles: all candidates sent to every node, trained in sequence with all as Teachers; final model chosen. Parameters: epoch and cycle counts for the single- and multiple-teacher stages, per-stage ember parameters (loss, distillation temperature and alpha). Errors in a region: full report e-mailed to the submitting user.
- **Results**: metrics on the test set (list shared by ember and FedAI; Primary + Secondary), per-record results per region; test percentage 0 reports on the whole trainval set.
- **Test jobs**: re-report a model (S3 location) on a new test set (new data / node, LDC models, extra hold-back, common test set for ensembles). **Ensemble jobs**: all models must share one dataset id; inference method ENSEMBLE_MEAN or ENSEMBLE_MEDIAN.
- **Export**: CSV of per-image results with filenames and any ID columns removed, de-identified IDs added, Target Class, AI Score (50-100), AI Predicted Class (per method for ensembles).
- References: two published papers on decentralized federated learning and label-clustering error detection (Sci. Rep. 2022, 2023).

## 5. Selection and V&V (WI-04, WI-04-LWO)
| Item | Embryo WI-04 Rev.1 | Oocyte WI-04-LWO Rev.0 |
|---|---|---|
| Inputs | Datasets from WI-02; models from WI-03 (patent WO 2021/195688 A1); same shared Validation and Test Set | FedAI Federated Datasets from WI-02-LWO; models from FedAI; same Cleansed / Intersection Test Set |
| Variety required | >=5 per type of model / architecture / pre-processing | >=5 variants (FedAI and ember parameters) |
| Primary Metric | **Tangent-Score** (binary only; patent WO 2021/195689 A1), per epoch on shared Validation Set | **Log Loss** (binary), on Cleansed / Intersection Test Set at end of each FedAI run |
| Secondary metrics | Mean class / total accuracy, Balanced Accuracy, F1, Sensitivity-to-Specificity ratio, Brier, Log Loss, Sigmoid Score, Recall, ROC AUC | Mean class / total accuracy, Balanced Accuracy, Balanced Log Loss, Sensitivity-to-Specificity ratio, Tangent-Score, Recall, ROC AUC |
| Epoch rule | minimum 20 epochs for a model to enter an ensemble | no epoch number in FedAI; node-level epochs and cycles instead |
| Candidates | top models, one epoch per model name; optional distillation round | approx. 15-30 models, with IDs recorded; distillation is built into FedAI |
| Voting strategies | maximum, mean, majority-mean, median, weighted mean confidence | MEAN or MEDIAN confidence |
| Reporting | final ensemble fixed, then reported on Test Set (Cleaned and Normal); score distribution; patient / clinic breakdown; back-validation on previous test sets; mean % score change on retrospective set | final ensemble fixed, reported on Blind Test Set (separate from Cleansed) and DBL Set; same breakdowns; Cleansed Test Set is the more accurate measure, Blind / DBL for clinical reporting |

- **Acceptance thresholds**: no numeric pass / fail threshold is given in these WIs; the checklists are in Greenlight Guru. Only numeric rules: min 20 epochs, >=5 variants, ~15-30 candidates.
- **Back-validation studies (method)**: metrics list (accuracy, balanced accuracy, sensitivity, specificity, PPV / NPV (embryo), confusion matrix, Tangent-Score, ROC-AUC, Log Loss, quartile analysis, score distribution per class), compared with previous release. Embryo Day 5 Viability adds: dataset variant with embryo size < 224 px removed; embryologist accuracy vs AI at 3BB threshold; Time-to-Pregnancy simulated cohort (ember `ranking-analysis`); focal-plane score shift (EmbryoScope); score difference vs previous release; flips / rotations stability; custom partner study replication; post-market data; PGTA+ analysis; Clinical Study Report. Embryo Day 5 Genetics: metric study, flips / rotations, post-market data, Clinical Study Report. Oocyte Day 5 or 6 Gr3: metric study on Blind Test Set (clinics listed per node in source, not copied) and DBL Set. Per-clinic lists in the source are not reproduced here.
- **Software V&V** (both): verify PyTorch library versions vs CBOM (compare with the CBOM shown in the application's About menu); development-environment test by running WI-05 and comparing with expected outputs in Greenlight Guru; production-environment verification before release; software design review against TD-01 to TD-04 (TD-04-LWO for oocytes) and DD; code inspection that the model is correctly integrated; testing after staging before production (SOP-03-01, WI-05); LWO adds: AI technical specifications (model construction, ensemble, constituent locations) go into the Engineering Change Order documents (TD-04-LWO). Checklist and **post-production validation** (after release, separate process) in Greenlight Guru.

## 6. Model use test (WI-05, WI-05-LWO)
- Steps: user login → create / select Patient → create / select Cycle → Assessment page: add Embryo (Embryo Day 5 tab, Viability and / or Genetics checkbox) or Oocyte (Oocyte tab) images by Drag-and-Drop or Select Images → collect results from the Results page → for a functionality test record per-image results in Greenlight Guru and compare with earlier standard results.
- Standard test datasets sit in S3 folders for Viability, Genetics (embryo, "standard-test-2", "standard-pgta-test-1") and Oocyte ("standard-oocyte-test-1"); account / bucket details not copied.
- Differences: WI-05 follows UR / UG sections 1-4; WI-05-LWO follows UR-LWO; oocyte has a single assessment type (no Viability / Genetics checkbox); both documents contain Drag-and-Drop and Select Images sections.

## 7. Productionization (WI-06, WI-06-LWO)
| Step | Procedure |
|---|---|
| Freezing | Strip stateful wrappers (epoch, batch) from the model (each constituent if ensemble); freeze to S3 with an ember tool (input = model file for one epoch, unique uuid with reproducible seed, target bucket). Export format = frozen raw model file (PyTorch checkpoints appear in WI-03; a separate "frozen format" is not named) |
| Legacy copy | Copy all models currently in production to a legacy (historical) bucket, never delete from the source bucket (production bucket per region; names not copied) |
| Code / config | Ensure the ember production server supports the new model and copy it into the production application repository; update the model configuration (model locations, count, voting strategy) per environment, with separate viability, genetics (embryo) and oocyte model configurations; old configurations kept; Pull Request approved by >=2 engineers (Jira for tracking) |
| Environment check | Embryo: compare training AMI libraries with the dockerised production versions. Oocyte: compare the ember Docker requirements at the revision recorded in the FedAI parameters. Mismatch affecting outputs → update the lagging side per TS-01 OTS Software Components. Production runs from a conda environment in a Docker image |
| Regions | Copy the model to all supported regions (list: TS §5.7) **before** removing legacy versions |
| Records | Productionization / Post-production checklists in Greenlight Guru; oocyte records in Dropbox release folder |

- **Model versioning**: no explicit version scheme in these WIs. Traceability is by release folder (month + year), model names / IDs (embryo: file / S3 names; oocyte: FedAI dataset and job IDs, ember revision in the parameter file), Docker image tag, legacy bucket.

## 8. Embryo (LW) vs Oocyte (LWO) summary
| Aspect | Embryo (LW) | Oocyte (LWO) |
|---|---|---|
| Assessments | Viability, Genetics (PGTA-based); Day 5 | Competence, Day 5 or 6 Gr3 |
| Data handling | Central data (S3), mapping CSV | Federated Datasets across regional nodes, never moved |
| Cleansing | UDC (15-25 voting models) | LDC (1-5 models, threshold ~30 %) |
| Validation set | Shared Validation Set | per-node only; Cleansed / Intersection Test Set used for selection |
| Training | ember / Model Monitor, optional PyTorch distributed | FedAI single / multiple environment, Teacher-Student distillation |
| Primary metric | Tangent-Score | Log Loss |
| Voting | 5 strategies | mean, median |
| Final reporting sets | Test Set (Normal / Cleaned) | Blind Test Set + DBL Set |
| Config file | viability / genetic ini | oocyte ini |
| Reproducibility | AMI, ember version | Docker + gitCommitId |

## Open points
- Inference (high): the end-to-end order WI-02 → 03 → 04 (with 06 in parallel) → 05 is read from the cross-references; no single flow chart is in the text (figures not extracted) (WI-02 §Stage Input and Outputs; WI-04 §Preliminary; WI-06 §Preliminary)
- No numeric acceptance thresholds for model release in WI-04 / WI-04-LWO; they are said to be in Greenlight Guru checklists (not in the zip) (WI-04 §checklist; WI-04-LWO §checklist)
- WI-03 holds environment details (Model Monitor host / IPs, login pattern, AMI name, MLflow URLs, an S3 bucket) that were deliberately not copied; also an htpasswd example (not a credential value) (WI-03 §Model Monitor, §MLflow)
- Export format of the frozen model is not stated beyond "frozen raw output model" on S3; `.pth` seen only for training checkpoints in WI-03 (WI-06 §AI Model Freezing; WI-03 §Constituent models 2020)
- Patent numbers differ between documents for the UDC and training methods (WO 2021/196588 in WI-02, WO 2021/195688 in WI-04 for training, WO 2021/195689 for the metric); recorded as written, not checked (WI-02 §Preliminary; WI-04 §Preliminary)
- WI-05 says the user uses "either the Drag and Drop Images Method" but also lists a Select Images Method; wording inconsistency in the embryo text (WI-05 §Add Embryo Procedure)
- WI-03 has duplicated / unfinished sentences and legacy process mixed with "new process"; which parts were still current is unclear (WI-03 §Old process, §New process)
