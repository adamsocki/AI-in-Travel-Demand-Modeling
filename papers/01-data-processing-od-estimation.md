# Travel Data Processing and OD Estimation

[← Paper Index](README.md)

*ML and LLMs for survey coding and imputation, trip, mode, and purpose inference from GPS and passive data, and estimating origin-destination (OD) matrices from observed data.*

<!-- Group papers under ### subtopic headings. Newest papers first within each subtopic. -->

### OD Flow Generation

#### [DynaOD: Dynamic Origin-Destination Flow Generation with Discrete-to-Continuous Temporal Semantic Modeling](https://doi.org/10.24963/ijcai.2026/362) (Zhao et al., 2026)
- **Status:** Published
- **Citation:** Zhao, J., Dai, X., Feng, J., Wang, H., & Li, Y. (2026). DynaOD: Dynamic origin-destination flow generation with discrete-to-continuous temporal semantic modeling. In *Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence* (pp. 3259–3267). International Joint Conferences on Artificial Intelligence Organization.
- **Approach:** Generates daily tract-level OD matrices from region attributes (POI mix, demographics) and a temporal context (weekday, holiday), with no historical OD or real-time traffic input. A frozen, pretrained static OD generator is made time-varying by modulating its region inputs:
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
