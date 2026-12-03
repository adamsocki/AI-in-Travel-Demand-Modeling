# Population Synthesis

[← Paper Index](README.md)

*Generative models (VAEs, GANs, diffusion, transformers) and LLMs for creating synthetic households, persons, and establishments.*

<!-- Group papers under ### subtopic headings. Newest papers first within each subtopic. -->

### LLM-Based Population Synthesis

#### [A large language model for feasible and diverse population synthesis](https://doi.org/10.1016/j.trc.2026.105581) (Lim et al., 2026)
- **Status:** Published
- **Citation:** Lim, S.-Y., Yun, H., Bansal, P., Kim, D.-K., & Kim, E.-J. (2026). A large language model for feasible and diverse population synthesis. *Transportation Research Part C: Emerging Technologies*, *185*, Article 105581.
- **Approach:** Fine-tunes a small open-source LLM (distilled GPT-2, about 82M parameters) on person records written as text, such as "Age Group is [30,35), Work Type is Simple labor, ...". A Bayesian network learned from the sample sets the order in which attributes appear (each attribute depends on at most one predecessor), so generation follows plausible dependencies. Records outside the allowed categories are filtered out and resampled. Two settings control the feasibility-diversity trade-off: decoding temperature and the number of fine-tuning epochs.
- **Evidence:** Tested on a merged South Korean household travel survey (over 1 million records, 13 attributes), treated as the "true" population, with a 5% sample used for training:
• Feasibility (share of generated combinations that exist in the population) was 95.3% for LLM-BN, versus 73.6% (VAE) and 81.4% (WGAN) for the deep generative models. Diversity (recall) was 76.0%, against 81.5% and 80.8%.
• A GPT-4o few-shot baseline reached 84.6% feasibility but only 50.2% recall. Fine-tuning the same small LLM with random attribute order gave 90.8% feasibility and 80.3% recall.
• Marginal and bivariate distribution errors (SRMSE) were higher for the LLM models than for the VAE and WGAN.
• Larger GPT-2 variants (355M and 774M) did not improve results.
- **Takeaway for practice:** A way to reduce implausible person records (for example a six-year-old with a driver's license) without hand-written rules, while still producing combinations missing from the survey sample. It runs on a single desktop GPU: the paper reports 2.67 hours to generate 1 million records on an RTX 4090, versus about 9,400 USD in API cost for GPT-4o few-shot to cover Seoul. Caveats: it is slower than VAE/GAN (0.11 to 0.12 hours for 1 million records), distribution fit is looser, and it was tested on one survey with a person-level, categorical attribute set.
- **Tags:** `Method: LLM` `Method: Fine-tuning` `Method: Bayesian network` `Topic: Feasibility`
- **Synthesis notes:** *None yet*

#### [A large language model framework for sample-free population synthesis](https://doi.org/10.1371/journal.pone.0341704) (Jones et al., 2026)
- **Status:** Published
- **Citation:** Jones, M., Dawson, R., & Mills, J. (2026). A large language model framework for sample-free population synthesis. *PLOS ONE*, *21*(6), e0341704.
- **Approach:** Uses an off-the-shelf LLM (no fine-tuning and no microdata sample) to build households directly from aggregate targets such as age by gender, household size, and household composition. Each prompt holds the schema, the target distributions, and the distributions of the population generated so far, and the LLM returns a batch of ten households. Households that break schema or rule checks (for example, no minors living alone) are returned to the LLM for correction. The process repeats until the target size is reached. Nine LLMs were benchmarked and GPT-4o was chosen.
- **Evidence:** Judged by SRMSE against the aggregate targets (lower is better):
• 109 countries, 500 households each: median SRMSE was 0.003 for gender, 0.026 for household size, 0.062 for household composition, and 0.128 for age. Fit was weakest for countries with atypical populations such as Qatar, the Maldives, and Jordan.
• Newcastle upon Tyne (UK): about 42,500 households. Marginals fit well, but couples were over-generated and "other" households under-generated, and the partner age gap came out bimodal rather than centered near one year.
• Dar es Salaam (Tanzania), with partly conflicting inputs: the LLM settled on an intermediate value for one-person households (12.8%, between the 14.5% and 9.6% targets). 9+ person households were badly under-represented (0.05% versus 3.6%).
• Versus iterative proportional updating (IPU) in one Newcastle area of 883 households: the LLM fit age, gender, and household size better, but IPU fit household composition much better (SRMSE 0.081 versus 0.206).
• Small local models (Llama 3.2 1B and 3B, Phi-3-mini) mostly failed to produce valid output.
- **Takeaway for practice:** An option where no microdata sample exists, since it needs only published aggregate tables and gives household-structured output. It suits data-scarce areas better than areas with good microdata, where IPU-type methods fit household composition better. Caveats: results vary from run to run as it targets marginals (joint structure is only partly recovered).
- **Tags:** `Method: LLM` `Data: Aggregate census data` `Topic: Sample-free synthesis` `Topic: Households`
- **Synthesis notes:** *None yet*
- **Note:** A [correction](https://doi.org/10.1371/journal.pone.0356492) to this article has been published.
