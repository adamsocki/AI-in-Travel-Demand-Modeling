# Activity, Trip, and Tour Simulation

[← Paper Index](README.md)

*ML, deep generative models, and LLM agents that predict activity participation, trip generation, tour formation, and daily schedules. Includes LLM virtual respondents that generate complete travel patterns.*

<!-- Group papers under ### subtopic headings. Newest papers first within each subtopic. -->

### LLM Agents for Travel Diary Generation

#### From Personas to Travel Diaries: Evaluating LLM Agents for Travel Behavior and Mode Choice Simulation (Vosoughkhosravi et al., 2026)
- **Status:** Preprint
- **Links:** [SSRN](https://doi.org/10.2139/ssrn.7541503)
- **Approach:** The authors gave LLM agents personas built from eight sociodemographic attributes and asked them to generate 24-hour travel diaries for 150 employed respondents from the 2024 American Time Use Survey (ATUS). They compared four LLMs (GPT-5.6, Claude Opus 4.8, Llama 3.1 8B and Phi-4-mini) over three runs each. The generated diaries were checked against the observed ones for trip generation, mode choice, departure timing, telework, reproducibility, output validity and cost.
- **Evidence:** The models reproduced the main trip purposes, and all except Phi-4-mini captured the dominance of private vehicles. All models generated too much travel, rarely produced days with no travel, and bunched departures at round clock times. The frontier models were much more consistent across runs. The open Llama 3.1 8B came close to frontier-level mode choice accuracy at zero marginal inference cost.
- **Takeaway for practice:** Persona-based LLM agents can produce plausible mode splits, but their diaries need correction before use in an ABM. Too many trips and too few stay-at-home days would inflate trip rates, and clustered departure times would distort time-of-day results. A small open model may be a low-cost option where mode choice is the main interest. The sample is small and covers only employed workers, so results may not carry over to non-workers.
- **Tags:** `Method: LLM` `Method: LLM agents` `Method: Persona prompting` `Data: ATUS` `Region: US` `Topic: Telework`
- **Synthesis notes:** *None yet*
- **Note:** Summarized from the abstract only. The full text has not yet been checked against the [verification checklist](../contributing.md#verify-the-source).
