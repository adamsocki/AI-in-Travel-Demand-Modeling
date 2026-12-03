# Activity, Trip, and Tour Simulation

[← Paper Index](README.md)

*ML, deep generative models, and LLM agents that predict activity participation, trip generation, tour formation, and daily schedules. Includes LLM virtual respondents that generate complete travel patterns.*

<!-- Group papers under ### subtopic headings. Newest papers first within each subtopic. -->

### LLM Agents for Travel Diary Generation

#### [CityBehavEx: A Scalable and Empirically Validated LLM-Assisted Urban Simulation Platform](https://doi.org/10.48550/arXiv.2607.12086) (Santos et al., 2026)
- **Status:** Preprint
- **Citation:** Santos, G. H., Viana, A. C., & Silva, T. H. (2026). *CityBehavEx: A scalable and empirically validated LLM-assisted urban simulation platform* [Preprint]. arXiv.
- **Approach:** Open source urban sim tool. LLM is not called per agent but instead an LLM writes a pool of daily diaries (15 min blocks, HOME/WORK/OTHER) and ~1,000 scored profile-diary pairs. Allows for a much faster (and more efficent, maybe) way to use LLM within large population areas. Those are then used to train small ModernBERT cross-encoders. The cross-encoders will then score diaries, point of interest types and activities for clusters of agents (clustered by person type). Destinations use exploration/preferential return...interesting! Mode choice is deterministic/rules based (distance thresholds, vehicle access), not LLM. Tested on Greater Paris GPS, Shanghai CDR and YJMOB (Nagoya). Compared to AgentSociety and CitySim.
- **Evidence:**
  - 500 agents, 7 days: 2.49 min. AgentSociety ~78 hrs, CitySim ~84 hrs.
  - 100,000 agents, 75 days: 29.2 min on one RTX 5090.
  - Paris mode share: car 58.4% of trips vs 36.9% observed.
  - Authors say destinations often land in the wrong neighborhoods (weak OD match).
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: LLM` `Method: Fine-tuning` `Data: Trajectory data` `Topic: Scalability` `Topic: Activity-based simulation` `Topic: Diary`
- **Synthesis notes:** *None yet*

#### [From Personas to Travel Diaries: Evaluating LLM Agents for Travel Behavior and Mode Choice Simulation](https://doi.org/10.2139/ssrn.7541503) (Vosoughkhosravi et al., 2026)
- **Status:** Preprint
- **Citation:** Vosoughkhosravi, S., Erfani, A., & Mohammadi-Mavi, H. (2026). *From personas to travel diaries: Evaluating LLM agents for travel behavior and mode choice simulation* [Preprint]. SSRN.
- **Approach:** The authors converted 150 employed respondents from the 2024 American Time Use Survey (ATUS) into text personas with eight attributes: age, gender, family income, household type, number of children, census division, work arrangement (telework or on-site) and diary day type. Four LLMs (GPT-5.6, Claude Opus 4.8, and locally run Llama 3.1 8B and Phi-4-mini) each generated a 24-hour travel diary per persona in JSON, over three seeds, at temperature 1.0 with zero-shot prompting. This gave 1,800 diaries, which were compared with each respondent's real diary in three tiers: trip generation, mode choice and departure timing. Extra checks covered the telework effect, run-to-run reproducibility (ICC), invalid output and cost.
- **Evidence:**
  - *Trip generation:* All models ranked the main purposes correctly but generated too many trips: 2.75 to 3.86 trips per person-day, against 2.25 observed. Every model roughly doubled grocery trips. In the real diaries, 26% of respondents made no trips, but the frontier models never produced a zero-trip day and the local models did so for under 3% of days.
  - *Mode choice:* Without being told about vehicle ownership, three models reproduced the observed 95.5% car share closely: Claude Opus 4.8 0.989, Llama 3.1 8B 0.918, GPT-5.6 0.881. Phi-4-mini reached only 0.586.
  - *Timing:* Every model put departures in spikes at round clock times. For example, 33 to 70% of generated work trips started in the 07:00 hour, against 17% observed.
  - *Telework:* All models got the direction of the telework effect right but overstated its size: -0.28 to -1.31 commute trips per day, against -0.14 observed. The three stronger models gave teleworkers no commute at all.
  - *Persona attributes:* Responses sometimes went the wrong way. The models gave parents more trips, while in the real diaries parents traveled less.
  - *Reproducibility and validity:* Run-to-run consistency (ICC) was 0.78 for Claude Opus 4.8, 0.57 for GPT-5.6, 0.17 for Llama 3.1 8B and about 0 for Phi-4-mini. Invalid output rates were 0 to 0.4% for the frontier models, against 8.5% and 12.7% for the local models.
  - *Cost:* $5.19 (GPT-5.6) and $3.28 (Claude Opus 4.8) for 450 diaries. The local models had zero marginal cost.
- **Takeaway for practice:** The agents generate a *typical* day for a type of person. This makes them more useful for aggregate mode shares and scenario testing. Mix of local and fonteir models is better. The high car share may reflect a general belief that Americans drive rather than true person-level inference. Limitations: 150 employed workers, one prompt, one temperature, and no spatial or level-of-service inputs.
- **Tags:** `Method: LLM` `Method: LLM agents` `Method: Persona prompting` `Method: Zero-shot prompting` `Data: ATUS` `Region: US` `Topic: Telework`
- **Synthesis notes:** [Can a large language model predict mode choice well enough to use in a travel model?](../synthesis/llm-mode-choice-prediction.md)

#### [Generating Individual Travel Diaries Using Large Language Models Informed by Census and Land-Use Data](https://doi.org/10.48550/arXiv.2509.09710) (Golrokh Amin et al., 2026)
- **Status:** Preprint
- **Citation:** Golrokh Amin, S., Rhoads, D., Fakhrmoosavi, F., Lownes, N. E., & Ivan, J. N. (2026). *Generating individual travel diaries using large language models informed by census and land-use data* [Preprint]. arXiv.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: LLM` `Data: ACS` `Data: Land use` `Region: US (Connecticut)` `Topic: Travel diaries`
- **Synthesis notes:** *None yet*

#### [From narrative to action: A hierarchical cognitive large language model agent framework for interpretable and adaptive human mobility behavior generation](https://doi.org/10.1016/j.engappai.2026.116203) (Li et al., 2026)
- **Status:** Published
- **Citation:** Li, Q., Ji, C., & Liu, X. (2026). From narrative to action: A hierarchical cognitive large language model agent framework for interpretable and adaptive human mobility behavior generation. *Engineering Applications of Artificial Intelligence*, *184*, Article 116203.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: LLM` `Method: LLM agents` `Topic: Activity scheduling` `Topic: Interpretability`
- **Synthesis notes:** *None yet*

#### [Synthesizing Human Mobility Patterns Using Large Language Models - A Sejong City Case Study](https://doi.org/10.7470/jkst.2026.44.2.270) (Roh & Won, 2026)
- **Status:** Published
- **Citation:** Roh, C., & Won, M. (2026). Synthesizing human mobility patterns using large language models - A Sejong City case study. *Journal of Korean Society of Transportation*, *44*(2), 270–288.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: LLM` `Method: RAG` `Data: Travel survey` `Region: South Korea (Sejong)`
- **Synthesis notes:** *None yet*

#### [Human Mobility Modeling with Household Coordination Activities under Limited Information via Retrieval-Augmented LLMs](https://doi.org/10.1109/itsc60802.2025.11423539) (Liu et al., 2025)
- **Status:** Published + preprint ([arXiv](https://arxiv.org/abs/2409.17495))
- **Citation:** Liu, Y., Liao, X., Ma, H., He, B. Y., Stanford, C., & Ma, J. (2025). Human mobility modeling with household coordination activities under limited information via retrieval-augmented LLMs. In *2025 IEEE 28th International Conference on Intelligent Transportation Systems (ITSC)* (pp. 951–958). IEEE.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: LLM` `Method: RAG` `Topic: Household coordination` `Topic: Activity chains`
- **Synthesis notes:** *None yet*

#### [Be More Real: Travel Diary Generation Using LLM Agents and Individual Profiles](https://doi.org/10.48550/arXiv.2407.18932) (Li et al., 2024)
- **Status:** Preprint
- **Citation:** Li, X., Huang, F., Lv, J., Xiao, Z., Li, G., & Yue, Y. (2024). *Be more real: Travel diary generation using LLM agents and individual profiles* [Preprint]. arXiv.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: LLM` `Method: LLM agents` `Method: Persona prompting` `Topic: Travel diaries`
- **Synthesis notes:** *None yet*

#### [Large Language Models as Urban Residents: An LLM Agent Framework for Personal Mobility Generation](https://doi.org/10.52202/079017-3957) (Wang et al., 2024)
- **Status:** Published
- **Citation:** Wang, J., Jiang, R., Yang, C., Wu, Z., Onizuka, M., Shibasaki, R., Koshizuka, N., & Xiao, C. (2024). Large language models as urban residents: An LLM agent framework for personal mobility generation. In *Advances in Neural Information Processing Systems 37* (pp. 124547–124574). Neural Information Processing Systems Foundation, Inc. (NeurIPS).
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: LLM` `Method: LLM agents` `Method: RAG` `Topic: Motivations`
- **Synthesis notes:** *None yet*

#### [Chain-of-Planned-Behaviour Workflow Elicits Few-Shot Mobility Generation in LLMs](https://doi.org/10.48550/arXiv.2402.09836) (Shao et al., 2024)
- **Status:** Preprint
- **Citation:** Shao, C., Xu, F., Fan, B., Ding, J., Yuan, Y., Wang, M., & Li, Y. (2024). *Chain-of-planned-behaviour workflow elicits few-shot mobility generation in LLMs* [Preprint]. arXiv.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: LLM` `Method: Few-shot prompting` `Method: Gravity model` `Topic: Theory of planned behavior`
- **Synthesis notes:** *None yet*

#### [Agentic Large Language Models for Generating Large-Scale Urban Daily Activity Patterns](https://doi.org/10.1109/bigdata62323.2024.10825138) (Zhang et al., 2024)
- **Status:** Published
- **Citation:** Zhang, Y., Zhang, K., Pang, Y., & Sekimoto, Y. (2024). Agentic large language models for generating large-scale urban daily activity patterns. In *2024 IEEE International Conference on Big Data (BigData)* (pp. 6815–6822). IEEE.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: LLM` `Method: LLM agents` `Method: Fine-tuning` `Topic: Urban scale`
- **Synthesis notes:** *None yet*

### Fine-Tuned and Hybrid LLM Models

#### [Integrating hybrid recurrent neural networks and large language models for daily travel behavior prediction](https://doi.org/10.1016/j.trip.2025.101793) (Sharifi et al., 2026)
- **Status:** Published
- **Citation:** Sharifi, D., Mirzahossein, H., Kalantari, N., & Sedighi, F. (2026). Integrating hybrid recurrent neural networks and large language models for daily travel behavior prediction. *Transportation Research Interdisciplinary Perspectives*, *35*, Article 101793.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: RNN` `Method: LLM` `Method: Hybrid model` `Data: NHTS` `Region: US`
- **Synthesis notes:** *None yet*

#### [Behaviorally Realistic Urban Mobility Synthesis via Fine-Tuned Large Language Models](https://doi.org/10.1145/3816246) (Bhandari et al., 2026)
- **Status:** Published
- **Citation:** Bhandari, P., Anastasopoulos, A., & Pfoser, D. (2026). Behaviorally realistic urban mobility synthesis via fine-tuned large language models. *ACM Transactions on Spatial Algorithms and Systems*, *12*(4), 1–33.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: LLM` `Method: Fine-tuning` `Topic: Seasonality`
- **Synthesis notes:** *None yet*

#### [Urban Mobility Assessment Using LLMs](https://doi.org/10.1145/3678717.3691221) (Bhandari et al., 2024)
- **Status:** Published
- **Citation:** Bhandari, P., Anastasopoulos, A., & Pfoser, D. (2024). Urban mobility assessment using LLMs. In *Proceedings of the 32nd ACM International Conference on Advances in Geographic Information Systems* (pp. 67–79). ACM.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: LLM` `Method: Fine-tuning` `Topic: Synthetic surveys` `Topic: Travel diaries`
- **Synthesis notes:** *None yet*

### Trajectory Generation

#### [MobilityGPT: Enhanced Human Mobility Modeling with a GPT model](https://doi.org/10.1109/tits.2025.3626357) (Haydari et al., 2026)
- **Status:** Published + preprint ([arXiv](https://arxiv.org/abs/2402.03264))
- **Citation:** Haydari, A., Chen, D., Lai, Z., Zhang, M., & Chuah, C.-N. (2026). MobilityGPT: Enhanced human mobility modeling with a GPT model. *IEEE Transactions on Intelligent Transportation Systems*, *27*(1), 1681–1694.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: Transformer (GPT)` `Data: Trajectory data` `Topic: Road networks`
- **Synthesis notes:** *None yet*

#### [Geo-Llama: Leveraging LLMs for Human Mobility Trajectory Generation with Constraints](https://doi.org/10.1109/mdm65600.2025.00023) (Li et al., 2025)
- **Status:** Published
- **Citation:** Li, S., Tran, T., Lin, H., Krumm, J., Shahabi, C., Zhao, L., Shafique, K., & Xiong, L. (2025). Geo-Llama: Leveraging LLMs for human mobility trajectory generation with constraints. In *2025 26th IEEE International Conference on Mobile Data Management (MDM)* (pp. 20–31). IEEE.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: LLM` `Method: Fine-tuning` `Data: Trajectory data` `Topic: Visit constraints`
- **Synthesis notes:** *None yet*

### Neural Network Scheduling Models (Non-LLM Baselines)

#### [A joint, context-aware neural network-based travel demand and scheduling model](https://doi.org/10.1016/j.trc.2025.105512) (Fredriksson & Karlström, 2026)
- **Status:** Published
- **Citation:** Fredriksson, J., & Karlström, A. (2026). A joint, context-aware neural network-based travel demand and scheduling model. *Transportation Research Part C: Emerging Technologies*, *184*, Article 105512.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: Neural network` `Topic: Joint choice` `Topic: Daily schedules` `Topic: Non-LLM baseline`
- **Synthesis notes:** *None yet*

#### [A Fully Neural Network-Based Travel Demand and Scheduling Model, Covering Activities, Destinations, and Modes of Transportation](https://doi.org/10.1007/s42421-025-00141-5) (Fredriksson & Karlström, 2025)
- **Status:** Published
- **Citation:** Fredriksson, J., & Karlström, A. (2025). A fully neural network-based travel demand and scheduling model, covering activities, destinations, and modes of transportation. *Data Science for Transportation*, *7*(3), Article 28.
- **Approach:** *To be added.*
- **Evidence:** *To be added.*
- **Takeaway for practice:** *To be added.*
- **Tags:** `Method: Neural network` `Topic: Daily schedules` `Topic: Non-LLM baseline`
- **Synthesis notes:** *None yet*
