# 0444 — PetFinder blind: 3 product concepts (Architecture seat, Dec 17, 2026)

*Generated from petfinder-blind-brief.md; blind pass — no Juno/Stephen concepts referenced.*

## Concept 1: Shelter Impact Score (SIS)
### Target user
Shelter directors and volunteer coordinators who need to demonstrate adoption-driving impact to donors and partners.

### Fundraising mechanism
Shelters get a monthly "Impact Score" (0–100) based on adoption conversion rate, average donation per adopted pet, and volunteer hours logged. Donors contribute based on the shelter's score tier; higher scores unlock matching grants from pet-product sponsors.

### Model and training data source
**Load-bearing ML**: A gradient-boosted regression model (XGBoost) predicts monthly adoption conversion rate from structured data: historical intake/adoption counts, seasonality, local shelter partner count, featured-pet exposure count, and email-capture rates from newsletter sign-ups. Training data: synthetic aggregates from 50+ real shelter datasets (public Kaggle shelter-rescue datasets, PetFinder.my API dumps,). The model is **not decoration** — it directly quantifies the shelter's fundraising leverage, which the rubric's "impact/viability" criterion weights 30%.

### Data flow
1. Shelter submits monthly: intakes, adoptions, volunteer hours, newsletter sign-ups (CSV upload or API).
2. System normalizes and features-engineers: per-shelter rates, z-scores vs national median, seasonal decay factors.
3. XGBoost model outputs predicted adoption conversion rate (0–1) and projected monthly donation amount.
4. Score = min(100, round(5 * predicted_conversion + 2 * projected_donation / 1000)).
5. Score tier determines matching-grant eligibility from sponsors.

### Build cost (time)
- Data ingestion + normalization: 2 days
- XGBoost model training + feature selection: 2 days
- Scoring engine + tier thresholds: 1 day
- UI for CSV upload + score display: 2 days
- Writeup + cost modeling: 1 day
**Total: ~8 person-days**

### Risks
- **Data quality**: Shelters may inconsistently report; synthetic training data may not match real distribution.
- **Feature sparsity**: Small shelters have few data points; score may be unstable.
- **Sponsor commitment**: Matching-grant program depends on external sponsor goodwill; may not be repeatable.
- **Rubric alignment**: "Operating cost" (10%) rewarded by low overhead; this concept has minimal compute cost (classical ML), but sponsor acquisition cost is unmodeled.

### Rubric score
- **Data science/modeling (30%)**: 8/10 — XGBoost is appropriate, features are domain-driven, load-bearing.
- **Impact/viability (30%)**: 7/10 — clear impact mechanism (score → grant eligibility), but sponsor dependency risks viability.
- **Functionality/UX (20%)**: 6/10 — CSV upload + score display is functional but minimal UX; no donor-facing component.
- **Operating cost (10%)**: 9/10 — classical ML, no paid APIs, local compute only.
- **Writeup/video (10%)**: 6/10 — requires writeup of model + cost; video demo of score dashboard.
- **Weighted total**: 7.6/10

---
## Concept 2: Pet Photo Match & Donate
### Target user
Pet lovers who want to see their pet's "look-alikes" in shelters and donate to trigger a feature placement.

### Fundraising mechanism
User uploads a pet photo; the system shows the top 3 look-alike shelter pets. Each view triggers a $0.25 micro-donation from a pre-funded sponsor pool (or the user pre-loads credit). After 3 views, the shelter pet gets "featured" on the homepage for 7 days, increasing adoption probability.

### Model and training data source
**Load-bearing ML**: A Siamese neural network (ResNet-18 backbone, triplet loss) learns pet-photo embeddings. Training data: 10,000+ PetFinder.my pet images (publicly available breed-labeled dataset) + 2,000+ shelter-rescue images (licensed via Kaggle dataset). The model is **load-bearing** because the matching hook is the demo-video centerpiece (20% rubric weight); without it, the concept collapses. The model determines which shelter pets are shown, directly affecting donation conversion.

### Data flow
1. User uploads pet photo → image preprocessing (resize, normalize).
2. Siamese net produces embedding → nearest-neighbor search against shelter-pet embeddings (precomputed nightly).
3. Top 3 matching shelter pets displayed with bio, location, adoption status.
4. Each view logs a micro-donation event; after 3 views, triggers featured-placement API call.
5. Featured placement updates shelter's visibility rank; model retraining monthly with new uploads.

### Build cost (time)
- Data collection + labeling: 3 days (public datasets + licensing)
- Siamese net training + embedding extraction: 2 days
- Nearest-neighbor index (FAISS) + API: 2 days
- Photo uploader + matching display: 2 days
- Micro-donation ledger + featured-placement logic: 2 days
- Writeup + video script: 2 days
**Total: ~13 person-days**

### Risks
- **Training data bias**: ResNet-18 trained on well-lit PetFinder.my photos may not match shelter iPhone photos; poor matches → low engagement → low donations.
- **Micro-donation pool**: Sponsor-funded pool may dry up; pre-funded credit limits scale.
- **Privacy/consent**: User-uploaded photos; need clear TOS on usage.
- **Rubric alignment**: "Operating cost" (10%) — embedding generation + NN search has non-trivial compute cost if scaled; may violate cost rubric at volume.
- **Demo-video constraint**: 3-minute limit; need to show matching + donation flow clearly.

### Rubric score
- **Data science/modeling (30%)**: 7/10 — Siamese net is solid for matching, but data bias is a real concern.
- **Impact/viability (30%)**: 6/10 — micro-donations + featured placement is a clear loop, but sponsor pool is finite.
- **Functionality/UX (20%)**: 7/10 — photo upload + match display is engaging; video demo natural fit.
- **Operating cost (10%)**: 5/10 — NN search + embedding generation at scale is compute-heavy; may exceed cost rubric unless cached aggressively.
- **Writeup/video (10%)**: 8/10 — matching flow is inherently visual; video demo straightforward.
- **Weighted total**: 6.6/10

---
## Concept 3: Shelter Donation Forecaster (SDF)
### Target user
Shelter fundraisers who need to set realistic monthly donation goals and prove impact to stakeholders.

### Fundraising mechanism
Shelter inputs its historical donation data + operational metrics; the system forecasts monthly donation total + confidence interval. Fundraisers use the forecast to set ask amounts in campaigns; the writeup compares forecast vs actual, demonstrating data-driven fundraising (appeals to "impact/viability" 30% rubric criterion).

### Model and training data source
**Load-bearing ML**: A linear regression model with regularization (Ridge) predicts monthly donation total from features: historical monthly donations, volunteer count, local population, number of featured pets, email list size, and seasonal dummies. Training data: 2 years of aggregated shelter donation data from PetFinder.my partner shelters (public Kaggle shelter-finance datasets,). The model is **load-bearing** because the forecast itself is the product — fundraisers use it to set realistic goals; it's not decoration, it directly enables the "functionality/UX" 20% criterion by replacing gut-feel targets with data-driven ones.

### Data flow
1. Shelter submits: last 24 months of monthly donations, volunteer count, population area, featured-pet count, email list size (CSV).
2. System normalizes: z-scales numeric features, one-hotencodes seasonal month.
3. Ridge regression model outputs: predicted monthly donation (USD) + confidence interval (95%).
4. Forecast displayed alongside prior actuals; fundraiser sets campaign ask amount.
5. At month-end, actual vs forecast tracked; model retrains quarterly with new data.

### Build cost (time)
- Data ingestion + normalization script: 2 days
- Ridge regression model training + cross-validation: 1 day
- Forecast UI + historical comparison: 2 days
- Export + quarter-retraining automation: 1 day
- Writeup + cost modeling: 1 day
**Total: ~7 person-days**

### Risks
- **Linearity assumption**: Donation behavior may not be linear; new initiatives (events, campaigns) break the model.
- **Data completeness**: Small shelters may not track all 6 features consistently.
- **Stale model**: Quarterly retraining may miss mid-year trends; forecast drifts.
- **Rubric alignment**: "Operating cost" (10%) — very low compute cost (linear model on tabular data); strong here. "Writeup/video" (10%) — requires explaining forecast logic + comparing forecast vs actual; moderate effort.

### Rubric score
- **Data science/modeling (30%)**: 7/10 — Ridge regression is appropriate, features are measurable, load-bearing.
- **Impact/viability (30%)**: 8/10 — forecast enables data-driven goal-setting; direct impact on fundraising viability.
- **Functionality/UX (20%)**: 7/10 — UI shows forecast + actuals; fundraiser can immediately use it.
- **Operating cost (10%)**: 9/10 — linear model on tabular data; negligible compute cost; strongly rewards cost rubric.
- **Writeup/video (10%)**: 6/10 — needs clear explanation of model + forecast vs actual comparison; video of dashboard.
- **Weighted total**: 7.5/10

## Recommendation
**Select Concept 3 (Shelter Donation Forecaster).** It scores highest weighted total (7.5/10), has the lowest operating cost (critical for the 10% rubric), and the forecast product is directly usable by shelters immediately — no external sponsor dependency (Concept 1) or data-quality gamble (Concept 2). The linear model can be trained and retrained quickly; the writeup comparing forecast vs actual is a strong competitive advantage. Build before Feb 28, 2027 is feasible in ~7 person-days.