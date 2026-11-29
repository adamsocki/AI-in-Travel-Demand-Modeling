# Activity, Trip, and Tour Simulation

[← Paper Index](README.md)

*ML, deep generative models, and LLM agents that predict activity participation, trip generation, tour formation, and daily schedules. Includes LLM virtual respondents that generate complete travel patterns.*

<!-- Group papers under ### subtopic headings. Newest papers first within each subtopic. -->

### LLM Agents for Travel Diary Generation

#### From Personas to Travel Diaries: Evaluating LLM Agents for Travel Behavior and Mode Choice Simulation (Vosoughkhosravi et al., 2026)
- **Status:** Preprint
- **Citation:** Vosoughkhosravi, S., Erfani, A., & Mohammadi-Mavi, H. (2026). *From personas to travel diaries: Evaluating LLM agents for travel behavior and mode choice simulation* [Preprint]. SSRN. https://doi.org/10.2139/ssrn.7541503
- **Links:** [SSRN](https://doi.org/10.2139/ssrn.7541503)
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
- **Synthesis notes:** *None yet*
