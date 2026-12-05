# Travel Data Processing and OD Estimation

[← Paper Index](README.md)

*ML and LLMs for survey coding and imputation, trip, mode, and purpose inference from GPS and passive data, and estimating origin-destination (OD) matrices from observed data.*

<!-- Group papers under ### subtopic headings. Newest papers first within each subtopic. -->

### OD Flow Generation

#### [DynaOD: Dynamic Origin-Destination Flow Generation with Discrete-to-Continuous Temporal Semantic Modeling](https://doi.org/10.24963/ijcai.2026/362) (Zhao et al., 2026)
- **Status:** Published
- **Citation:** Zhao, J., Dai, X., Feng, J., Wang, H., & Li, Y. (2026). DynaOD: Dynamic origin-destination flow generation with discrete-to-continuous temporal semantic modeling. In *Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence* (pp. 3259–3267). International Joint Conferences on Artificial Intelligence Organization.
- **Approach:** DynaOD generates daily tract-level OD matrices from region attributes (POI mix, demographics) and a temporal context (weekday, holiday), with no historical OD or real-time traffic input. A frozen, pretrained static OD generator is made time-varying by modulating its region inputs:
1. An LLM infers discrete directional controls (increase, stable, or decrease) for each POI and demographic feature, given the region and date.
2. ShapeNet converts those controls into continuous day-to-day feature changes.
3. The modulated features go into the frozen generator (WeDAN by default; NetGAN also tested) to produce that day's OD flows.
4. Optional: retrieval of shape priors from the 5 most similar tracts for new cities, and distillation of the LLM into a fine-tuned Qwen2.5-1.5B for cheaper inference.
- **Evidence:** Tested on 500 U.S. counties (tract-level, January 2019), training on seen counties and dates and testing on unseen counties at unseen dates:
• Versus baselines (gravity, RF, SVR, GBRT, Deep Gravity, NetGAN, WeDAN), DynaOD had the best score on every metric: CPC 0.492 (34.7% above the strongest baseline) and RMSE 253.09 (11.7% lower), with up to 42.8% lower JSD.
• Removing the directional controls degraded every metric, and replacing the LLM with an MLP classifier lowered CPC from 0.492 to 0.413.
• The same add-on improved both pretrained generators tested (NetGAN, WeDAN). The fine-tuned 1.5B student (CPC 0.476) came close to GPT-4o-mini (0.492).
- **Takeaway for practice:** Suggests a way to get day-specific OD patterns (for example weekday versus holiday) without observed OD for every day, by adding a temporal layer on top of an existing static OD generator. Caveats from the paper: it was tested only on U.S. data from one month, absolute accuracy still depends on the underlying generator, and it generates synthetic flows rather than estimating from counts or observed trips.
- **Tags:** `Method: Deep generative model` `Topic: OD flows` `Topic: Temporal dynamics`
- **Synthesis notes:** *None yet*

### Activity Type Inference from Trajectories

#### [FLAIR: An LLM-integrated multi-layer framework for fine-grained activity type inference in human trajectory data](https://doi.org/10.1016/j.trc.2026.105787) (Lyu et al., 2026)
- **Status:** Published
- **Citation:** Lyu, Y., Liu, K., Cao, Z., Luo, Y., Yin, L., Yang, T., & Chen, Z. (2026). FLAIR: An LLM-integrated multi-layer framework for fine-grained activity type inference in human trajectory data. *Transportation Research Part C: Emerging Technologies*, *190*, Article 105787.
- **Approach:** FLAIR addresses the challenge of inferring fine-grained human activity types from passive trajectory data—where standalone machine learning models struggle with nuanced categories and direct Large Language Model (LLM) prompting suffers from hallucinations by employing a "divide-and-conquer" architecture across three sequential layers:
1. Rule-Based Mandatory Filtering: Spatiotemporal constraints and historical mobility features first identify and isolate primary, routine activities (specifically home and work/school stays).
2. Machine Learning Motivation Classification: Remaining non-mandatory stops are passed to dual Random Forest classifiers that partition trips into two broad behavioral motivations: maintenance (e.g., errands, shopping, medical visits) and leisure (e.g., dining, recreation, social activities).
3. Constrained Parallel LLM Reasoning: Filtered subsets are routed to dedicated LLM branches (LLM_maint and LLM_leis). To prevent context overload and improve spatial reasoning, the framework applies a distinctive-prevalent Point of Interest (POI) sampling strategy alongside self-consistency prompting to output the exact fine-grained activity label.
- **Evidence:** The framework was evaluated using a 12-activity-type Household Travel Survey (HTS) benchmark dataset from Shenzhen, China:
• Overall and Fine-Grained Accuracy: FLAIR achieved 0.79 overall accuracy across all 12 categories and 0.52 accuracy on non-mandatory activities, consistently outperforming flat supervised machine learning models and zero-shot/few-shot standalone LLM baselines.
• Ablation Findings: Component ablation experiments confirmed that removing either the rule-based filter or the machine learning motivation router caused significant drops in LLM classification precision. These results demonstrate that LLMs are most effective in mobility inference when their semantic search space is progressively narrowed by deterministic and statistical priors.
- **Takeaway for practice:** FLAIR transforms raw, passive mobility data (GPS and mobile phone logs) into actionable behavioral inputs for modern travel demand models, reducing reliance on costly, infrequent Household Travel Surveys (HTS):
• Feeds Activity-Based Models (ABMs): Infers 12 specific activity types (such as dining, medical, and shopping) rather than broad trip purposes, directly supplying the granular daily schedules that ABMs require.
• Scales Up Survey Samples: Enriches massive passive datasets with reliable trip purposes, improving calibration for destination, mode, and time-of-day choice models across under-sampled areas.
• Enables Continuous Model Updates: Allows agencies to track shifting travel patterns (like remote-work effects and changing discretionary trips) in near real-time without waiting years between regional surveys.
• Scales Affordably for Agencies: Filters out routine home and work trips with lightweight rules first, reserving expensive LLM processing strictly for complex discretionary stops—making regional deployment computationally and financially viable.
- **Tags:** `Method: LLM` `Data: Trajectory data` `Topic: Activity inference`
- **Synthesis notes:** *None yet*

### GPS-Based Mode Inference

#### [Inferring transportation modes from GPS trajectories using a convolutional neural network](https://doi.org/10.1016/j.trc.2017.11.021) (Dabiri & Heaslip, 2018)
- **Status:** Published + preprint ([arXiv](https://arxiv.org/abs/1804.02386))
- **Citation:** Dabiri, S., & Heaslip, K. (2018). Inferring transportation modes from GPS trajectories using a convolutional neural network. *Transportation Research Part C: Emerging Technologies*, *86*, 360–371.
- **Approach:** The authors trained a convolutional neural network (CNN) to classify each segment of a labeled GPS trajectory as walk, bike, bus, driving (car and taxi), or train (all rail), using only raw GPS points (latitude, longitude, timestamp) and no hand-crafted features:
1. Each user's GPS track is split into trips at gaps of more than 20 minutes, then into single-mode segments of 200 points (the median trip length, about 10 minutes at the 1–5 s logging rate). Shorter segments are zero-padded.
2. Every point gets four motion features: speed, acceleration, jerk, and bearing rate (change in heading). These are stacked as four channels of a 1 × 200 × 4 input, like the color channels of an image.
3. Cleaning removes points with out-of-order timestamps or unrealistic speeds or accelerations for the labeled mode, drops segments with fewer than 10 points, and smooths the series with a Savitzky-Golay filter.
4. Nine CNN layouts were compared. The best (model G: six convolutional layers with max-pooling, dropout, and two fully connected layers) was tuned for dropout and epochs, then bagged into an ensemble of seven CNNs trained on bootstrap samples.
- **Evidence:** Tested on the Microsoft GeoLife data (69 users in Beijing, 32,444 segments), with a random 80/20 split of segments:
• The best single CNN reached 82.3% test accuracy and the seven-CNN ensemble 84.8%. Training the single model took about 25 minutes on a laptop CPU.
• Using the same segments and the standard hand-crafted features from Zheng et al. (2008), the CNN ensemble beat random forest (78.1%), decision tree (75.2%), SVM (65.4%), KNN (63.5%), and an MLP (59.4%). Even the simplest two-layer CNN (75.6%) beat all but random forest.
• Accuracy by mode tracked sample size. Recall was 95.7% for walk and 85.3% for train, but only 67.4% for driving (the smallest class), which was most often confused with bus.
• The ensemble also beat the best published results on GeoLife: 76.2% (Zheng et al.), 67.9% (Endo et al.), and 74.1% (Wang et al.).
- **Takeaway for practice:** A useful starting design for labeling mode on GPS-assisted travel surveys or app data where only point locations are logged: compute speed, acceleration, jerk, and bearing rate per point and let a small CNN learn from them. Caveats: segments were split randomly rather than by person, so the reported accuracy probably overstates performance on new users and devices; the input assumes dense (1–5 s) logging and segments already split by mode; car and bus are the hardest pair to separate. It infers the mode of a trip already made, so it can supply or check survey data but cannot replace a mode-choice model for forecasting.
- **Tags:** `Method: CNN` `Data: GeoLife GPS` `Region: China` `Topic: Mode inference`
- **Synthesis notes:** *None yet*

### Natural Language Processing of Survey Responses

#### [Open vs closed-ended questions in attitudinal surveys – Comparing, combining, and interpreting using natural language processing](https://doi.org/10.1016/j.trc.2022.103589) (Baburajan et al., 2022)
- **Status:** Published + preprint ([arXiv](https://arxiv.org/abs/2205.01317))
- **Citation:** Baburajan, V., de Abreu e Silva, J., & Pereira, F. C. (2022). Open vs closed-ended questions in attitudinal surveys – Comparing, combining, and interpreting using natural language processing. *Transportation Research Part C: Emerging Technologies*, *137*, Article 103589.
- **Approach:** The authors tested whether attitudes collected as free text can stand in for Likert-scale attitudes in a choice model, and built a model that links the two so respondents can answer in whichever format they prefer:
1. *Survey design:* A U.S. online survey (Cint panel, January–March 2020) randomly gave respondents one of three versions measuring perceived ease of use and perceived usefulness of autonomous vehicles (AVs): Likert only (Ver_LK), Likert preceded by two open-ended questions (Ver_LKOE), or open-ended only (Ver_OE). All versions ended with the same stated preference choice for commuting: regular car, private AV, or shared AV.
2. *Text to attitudes:* Open-ended answers were spell-corrected, negations were joined (for example "no_trust"), and the text was lemmatized, stemmed, and stripped of stopwords. Latent Dirichlet allocation (LDA) then extracted 4 topics for ease of use and 7 for usefulness. Each respondent's topic proportions serve as their attitude indicators.
3. *Choice model:* A probabilistic graphical model (similar to a Bayesian hybrid choice model) links the attitude indicators to latent attitudes and a multinomial logit of the commute choice. It was estimated with stochastic variational inference in Pyro, both separately for each version and as one combined model that shares a single latent attitude across all three versions.
4. *Translating between formats:* With the combined model estimated, Gibbs sampling predicts the Likert answers a respondent who wrote free text would likely have given, or the topic mix a Likert respondent would likely have written.
- **Evidence:** 3,002 complete responses (about 1,000 per version), with 80/20 random train/test splits:
• The topics matched most Likert statements, one-to-one for ease of use. They also surfaced themes the Likert items missed: the need for human control, mobility for people with disabilities, congestion, the environment, and travel time.
• Attitudes from free text predicted choices worse than Likert attitudes. Test accuracy was 0.47 for open-ended only, versus 0.55 for Likert only and 0.56 for Likert preceded by open-ended questions.
• Asking the open-ended questions before the Likert items gave the best test-set fit (F1 0.53, versus 0.45 for the other two versions). It also shifted stated choices: 50% chose the regular car in Ver_LK, against about 40% in the other two versions.
• The combined model fit about as well as the separately estimated models. Test accuracy and F1 were within 0.02 of each other for every version.
- **Takeaway for practice:** For attitudinal questions in travel surveys, the authors' results favor keeping Likert items but placing a short open-ended question before them, which improved fit and costs little. Topic modeling is a fast, consistent alternative to hand-coding free text and can reveal attitudes the questionnaire designer did not anticipate, but text cleaning takes expert judgment and topic-based attitudes predicted choices less well. The combined model is a route to using voice or free-text responses in an existing Likert-based model. Caveats: the evidence is one stated preference experiment about AVs, the choice is hypothetical, and goodness-of-fit ignores the LDA's own parameters.
- **Tags:** `Method: NLP` `Method: Topic modeling` `Method: Hybrid choice model` `Data: Stated preference survey` `Region: US` `Topic: Survey processing` `Topic: AVs`
- **Synthesis notes:** *None yet*
