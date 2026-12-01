# Can a large language model predict mode choice well enough to use in a travel model?

**Last reviewed:** 2026-12-01
**Status:** Draft

## Short answer

Not as a replacement for the mode choice model yet. In the papers so far, LLMs beat conventional models mainly when labeled data is scarce. With a few hundred or more labeled trips, multinomial logit and other ML models catch up or pull ahead. The LLMs are better at overall mode shares than at individual choices, and they still miss less frequent or completely new modes. Personas help mainly with shares. Learned persona embeddings brought shares close to observed on one stated preference dataset, but in generated travel diaries, simple text personas sometimes pushed predicted travel the wrong way. Unfortunately,  none of the papers produce what a forecasting model needs: elasticities, value of time, or tested responses to changes in time and cost.

## Introduction

Mode choice is the step in a travel model that decides how each trip or tour is made: by car, transit, walking, cycling or another mode. It is one of the most studied parts of travel demand forecasting (Xu & Jiao). In the four-step model it is the mode split step, and in an activity-based model it runs for every tour and trip. Agencies use its results to plan transit service, infrastructure investment, pricing and land use (Mo et al.). It also carries many of the questions agencies bring to a model:

- What happens to transit ridership if transit service improves?
- How much does driving fall if parking costs rise?
- Who would use a new mode?

For about fifty years, the standard tool has been the logit family of discrete choice models, with machine learning as a more recent alternative. Since late 2023, a fast-growing set of papers has asked whether large language models (LLMs), the models behind tools such as ChatGPT, can predict the same choices.

This note brings those papers together for practitioners. It covers:

- how mode choice has traditionally been modeled;
- what is different about LLMs;
- how the approaches have evolved;
- what the results so far say about using LLMs in practice.

## How mode choice has traditionally been modeled

*This section follows the literature reviews in Alsaleh & Farooq, Xu & Jiao and Mo et al. The original works they cite are listed under [Background reading](#background-reading-not-in-the-index).*

### Discrete choice models

Random utility theory (McFadden, 1974), formalized for travel by Ben-Akiva & Lerman (1985), made discrete choice models the foundation of travel demand analysis. The modeler writes a utility for each mode: a weighted sum of travel time, cost, and traveler and trip attributes, plus a random term. The weights are estimated from survey data, and the choice probabilities follow from the utilities. Multinomial and nested logit models have been the the go to models for decades (Xu & Jiao).

Their main strength is interpretability: the coefficients have a clear behavioral meaning, so planners can see why choices are made (Xu & Jiao). In practice, this structure also gives a regional model:

- elasticities and value of time;
- predictable responses when time or cost changes in a scenario;
- alternative-specific constants that can be calibrated to observed mode shares.

The reviews point to three limits:

- **Restrictive assumptions.** These include independence of irrelevant alternatives (IIA) and utilities that are linear in their parameters. They restrict substitution patterns and miss nonlinear effects (Alsaleh & Farooq; Xu & Jiao).
- **Extensions that kept the inputs.** Simulation-based estimation, the basis of mixed logit (Train, 2009), relaxed some of these assumptions. Hybrid choice models added attitudes and perceptions (Ben-Akiva et al., 2002, cited in Alsaleh & Farooq). Both still depend on structured survey variables and cannot easily use unstructured or contextual information (Alsaleh & Farooq).
- **Survey data is getting harder to collect.** Declining response rates and recruitment problems are making samples less representative (Alsaleh & Farooq).

### Machine learning

Neural networks were compared with logit models for mode choice as early as the late 1990s, and showed higher predictive accuracy (Shmueli et al., 1996; Hensher & Ton, 2000). Random forests, gradient boosting, support vector machines and neural networks have since been widely applied. They often match or exceed discrete choice models in prediction because they learn nonlinear patterns and interactions from the data (Xu & Jiao; Mo et al.). They can also use new data sources such as GPS traces and WiFi signals (Alsaleh & Farooq).

The cost is interpretability. The models are a "black box": they may predict *what* mode someone will choose, but their internal logic is opaque, which limits their use in policy analysis (Xu & Jiao). They also depart from established behavioral theory (Alsaleh & Farooq). The result is a long-running trade-off, as Alsaleh & Farooq put it: econometric models explain *why* a choice was made but can lack predictive power, while machine learning models predict well without that explanation.

The LLM papers below use several of these models as baselines: random forest, multilayer perceptron, LogitBoost, gradient boosting and TabPFN. 

### The shared limit

Xu & Jiao point out a limit that both approaches share. Both work only on structured, numerical data and have no understanding of the real-world context of a trip. They argue this limits how well either kind of model transfers to new places, new situations, or policies outside the range of the training data.

## What is new with language models, and why it is different

![Three cards comparing a logit model, a machine learning classifier and a large language model: what each reads, learns from, gives back and gives up](../assets/synthesis/mode-choice-three-approaches.svg)

*Three ways to predict the same trip. The trip, probabilities and stated reason are illustrative.*

Language models come from a separate line of work in natural language processing (Alsaleh & Farooq):

- recurrent and LSTM models (from 1997);
- the transformer architecture (2017), which made large-scale pretraining possible;
- BERT (2019) and the GPT series (2020);
- retrieval-augmented generation and alignment with human feedback (2022);
- today's commercial models and open-weight families such as LLaMA (2023).

For mode choice, they change what the model starts with and what it reads:

- **Detailed Text instead of a fixed variable list.** Each trip and traveler is described in sentences, so anything that can be written down can be included, including qualitative context (Alsaleh & Farooq). The set of available modes can also differ from one record to the next without re-specifying the model. Nishida et al. test this across datasets with 2 to 4 alternatives.
- **Prior knowledge.** An LLM is trained on a very large body of general text before it sees any travel data, so it arrives with general knowledge about how people travel. That is why it can predict with no labeled examples (zero-shot) or only a handful (few-shot), which a logit model or classifier cannot do. Alsaleh & Farooq see this as a way to build data-efficient "digital respondents" while survey response rates fall which is an ongoing challenge with many agencies.
- **Examples instead of estimation.** Many approaches put a few example trips, with their observed modes, into the prompt instead of estimating coefficients. Choosing those examples becomes part of the modeling work (Xu & Jiao; Alsaleh & Farooq).
- **Stated reasons.** The model can explain each prediction in words. This offers a possible way past the trade-off between explanation and prediction. However, Mo et al. caution that these explanations can contain reasoning errors and preferences that were not in the input.

What the LLM gives up, compared with a logit model:

- There is no utility function and there are no coefficients, so elasticities, value of time and welfare measures are not directly available (Nishida et al.).
- Every prediction costs time, and money. Sending personal travel data to an outside service also raises privacy concerns (Alsaleh & Farooq).
- Results can change when the provider updates the model.
- Repeated runs may not agree. Vosoughkhosravi et al. found low run-to-run consistency for the smaller models they tested.

## How the approaches have evolved

![Timeline: a choice modeling strand from 1974 and a language model strand from 1997 meet in December 2023, when LLMs start predicting mode choice](../assets/synthesis/mode-choice-evolution.svg)

*Two strands meet. The scale widens after 2020. Sources are in the table below.*

| When | Step | Source |
|---|---|---|
| 1974 | Random utility theory and the conditional logit model | McFadden (1974) |
| 1985 | Discrete choice analysis formalized for travel demand | Ben-Akiva & Lerman (1985) |
| 1996–2000 | Neural networks tested against logit models for mode choice | Shmueli et al. (1996); Hensher & Ton (2000) |
| 2002–2009 | Hybrid choice models with attitudes; simulation-based estimation (mixed logit) | Ben-Akiva et al. (2002); Train (2009) |
| 2010s on | Random forests, gradient boosting and neural networks applied widely | reviewed in Xu & Jiao and Mo et al. |
| 2017–2020 | Transformers, BERT and GPT make large pretrained language models possible | reviewed in Alsaleh & Farooq |
| Dec 2023 | First LLM mode choice predictions: zero-shot prompting of GPT-3.5 | Mo et al. (preprint) |
| 2024 | A language model used as a text encoder, with a conventional model making the prediction | Yang et al. |
| 2025 | Few-shot prompting across choice sets; persona alignment; local fine-tuned open models; retrieval of similar trips | Nishida et al.; Liu et al. (preprint); Alsaleh & Farooq (preprint); Xu & Jiao (preprint) |
| 2026 | Comparisons with equal labeled-data budgets and prompt optimization; reasoning models with domain prompts; whole generated travel diaries | Mo et al. (published); Zhang & Xu; Vosoughkhosravi et al. |

Within the LLM period, the work moved in three steps:

1. **Can an LLM predict mode at all? (2023–2024)** Mo et al.'s first version gave GPT-3.5 a task description, the traveler's attributes and some domain knowledge, with no training data. Alsaleh & Farooq report that it reached accuracy similar to discrete choice and machine learning models, but with occasional logical errors in its explanations. Yang et al. took a more conservative route: a language model only encoded the trip text, and a conventional model made the prediction.
2. **Giving the model better context (2025).**
   - Nishida et al. tested examples, traveler attributes and differing choice sets.
   - Liu et al. aligned predictions with the population through personas.
   - Xu & Jiao retrieved similar past trips for each prediction.
   - Alsaleh & Farooq showed that open models run locally and a fine-tuned 12-billion-parameter model could match or beat the commercial ones, which addresses cost and privacy.
3. **Testing more carefully (2026).**
   - The published Mo et al. compared every method at the same labeled-data budget and learned the prompt from data instead of hand-writing it.
   - Zhang & Xu tested reasoning models and domain prompts.
   - Vosoughkhosravi et al. moved from single choices to whole travel diaries.

*Judgment:* the question has shifted from "can an LLM predict mode?" to "how much labeled data does it need, and what context should it be given?" The models changed as well, from GPT-3.5 to reasoning models (o3, o4-mini) and small open models fine-tuned on one GPU.

## Papers drawn on

- [Benchmarking Retrieval-Augmented Generation Strategies for Large Language Model-Based Travel Mode Choice Prediction (Xu & Jiao, 2027)](../papers/04-travel-choice-modeling.md#benchmarking-retrieval-augmented-generation-strategies-for-large-language-model-based-travel-mode-choice-prediction-xu--jiao-2027)
- [Large language models for travel behavior prediction (Mo et al., 2026)](../papers/04-travel-choice-modeling.md#large-language-models-for-travel-behavior-prediction-mo-et-al-2026)
- [Aligning LLM with Humans for Travel Choices: A Persona-Based Embedding Learning Approach (Liu et al., 2026)](../papers/04-travel-choice-modeling.md#aligning-llm-with-humans-for-travel-choices-a-persona-based-embedding-learning-approach-liu-et-al-2026)
- [TransMode-LLM: Feature-Informed Natural Language Modeling with Domain-Enhanced Prompting for Travel Behavior Modeling (Zhang & Xu, 2026)](../papers/04-travel-choice-modeling.md#transmode-llm-feature-informed-natural-language-modeling-with-domain-enhanced-prompting-for-travel-behavior-modeling-zhang--xu-2026)
- [Large Language Models Predict Transportation Mode Choice Behavior for a Variety of Alternative Sets (Nishida et al., 2025)](../papers/04-travel-choice-modeling.md#large-language-models-predict-transportation-mode-choice-behavior-for-a-variety-of-alternative-sets-nishida-et-al-2025)
- [Towards Locally Deployable Fine-Tuned Causal Large Language Models for Mode Choice Behaviour (Alsaleh & Farooq, 2025)](../papers/04-travel-choice-modeling.md#towards-locally-deployable-fine-tuned-causal-large-language-models-for-mode-choice-behaviour-alsaleh--farooq-2025)
- [Applying masked language model for transport mode choice behavior prediction (Yang et al., 2024)](../papers/04-travel-choice-modeling.md#applying-masked-language-model-for-transport-mode-choice-behavior-prediction-yang-et-al-2024)
- [From Personas to Travel Diaries (Vosoughkhosravi et al., 2026)](../papers/03-activity-trip-tour-simulation.md#from-personas-to-travel-diaries-evaluating-llm-agents-for-travel-behavior-and-mode-choice-simulation-vosoughkhosravi-et-al-2026)

## What the evidence says

All figures below are from the papers. 

### Accuracy against conventional models depends on how much labeled data there is

Mo et al. ran the cleanest test of this. They gave every method the same 10, 100 or 1,000 labeled examples. With 10 examples, the best LLM setup was the top method on all three tasks. With 100, MNL was best on the London and NHTS tasks. With 1,000, the conventional and tabular models came out ahead. The LLM advantage was statistically significant against every comparator only in one case: Swissmetro with 10 examples.

The other results fit this pattern but are harder to compare:

- **Xu & Jiao:** GPT-4o with retrieved examples reached 0.808 accuracy on four Seattle modes, against 0.736 to 0.747 for MNL, random forest and an MLP.
- **Zhang & Xu:** zero-shot o4-mini beat LogitBoost at 200, 500 and 1,000 trips but not at 100. Best accuracies were below 0.6. Four of their six "modes" are car body types.
- **Nishida et al.:** GPT-4 was similar to or better than MNL on most of four datasets. Their MNL used only travel time and cost.
- **Alsaleh & Farooq:** a fine-tuned 12-billion-parameter open model reached a weighted F1 of 0.6845 on Swissmetro. Earlier studies reported 0.676 for a neural network and 0.639 for MNL on the same data. Those baseline figures come from the earlier papers; Alsaleh & Farooq did not re-run them.


### Overall mode shares are easier than individual choices

- **Liu et al.:** zero-shot GPT-4o overestimated the Swissmetro share by 31.3% and underestimated car by 34.3%. Their persona-based method brought the share error (Jensen-Shannon divergence) down to 0.021, against 0.483 for MNL. Its individual-level macro F1 was still 0.556.
- **Alsaleh & Farooq:** the fine-tuned model's shares were also very close to observed (divergence 0.000245).
- **Vosoughkhosravi et al.:** three of four LLMs came close to the observed 95.5% car share in generated diaries without being told who owns a vehicle. The index entry notes this may reflect a general belief that Americans drive, rather than inference about the person. Persona attributes did not always push in the right direction: the models gave parents more trips, while in the real diaries parents traveled less.

### Rare modes stay hard

Even Xu & Jiao's best setups reached an F1 of only 0.291 to 0.304 for bike and micromobility trips.

### What improves results

**Choice of model matters most.**

- Alsaleh & Farooq: the model explained 70.6% (Swissmetro) and 75.8% (London) of the explained variance in weighted F1. Prompt style and temperature together explained under 2%.
- Nishida et al.: GPT-4 beat GPT-3.5.

**Examples help, if they are chosen well.**

- Retrieving similar past trips raised accuracy in Xu & Jiao. Choosing similar examples rather than random ones did the same in Alsaleh & Farooq. On their Mississauga survey, example selection explained 79.8% of the variance.
- Gains were not uniform. Retrieval lowered o3's accuracy unless it was combined with re-ranking (Xu & Jiao). One example lowered o4-mini's accuracy at 1,000 trips (Zhang & Xu). More examples hurt on the two-alternative Netherlands data (Nishida et al.).

**Traveler attributes help.** Adding age, gender and trip purpose improved both GPT models in Nishida et al.

**Extra domain instructions can backfire.** Mode definitions plus a reasoning procedure helped GPT-4o but lowered the reasoning models' accuracy in 5 of 8 cases (Zhang & Xu).

**Fine-tuning a small open model is feasible.** Alsaleh & Farooq fine-tuned Gemma 3 12B on a single 12 GB GPU, and on Swissmetro it outperformed every untuned model they ran.

### Transfer to new data is the clearest LLM advantage

- **Xu & Jiao:** without retraining, LLMs scored above 0.80 on Tacoma and up to 0.896 on urban NHTS trips. The conventional models fell below 0.41 and 0.37.
- **Nishida et al.:** GPT-4 was stable across datasets, while MNL accuracy varied widely depending on which dataset it was estimated on.

### Text instead of numbers, without a generative LLM

Yang et al. wrote about two million Baidu Maps trips as sentences and encoded them with a masked language model. They report that this kept prediction accuracy. Only the abstract was available for this note, so their results are not compared here.

## Where it fits in a modeling workflow

*This section is judgment, informed by the papers above.*

**Small or new samples.** In a survey with few trips for a new mode or a small market segment, an LLM with retrieved examples could produce a first-cut prediction or a benchmark for a logit model. This is where Mo et al. found the LLM advantage.

**Transfer.** When a model must be applied to a region without its own survey, the transfer results in Xu & Jiao and Nishida et al. are the strongest case. They are still accuracy on observed choices, not forecasts.

**Checking mode shares.** Aggregate shares from an LLM could serve as a sanity check against a model's base-year shares. They should not be used as calibration targets.

**Not yet a replacement for the mode choice step in an ABM.**

- *Speed:* Nishida et al. report about 0.75 s per LLM prediction. At that rate, one million tours would take roughly 200 hours of sequential calls.
- *Policy outputs:* Value of time and welfare measures cannot be derived (Nishida et al.).
- *Explanations:* the written reasons can contain errors and invented preferences (Mo et al.).

## Gaps and risks

**Sensitivity to policy is untested.** No paper here reports elasticities or checks whether predicted shares move correctly when time or cost changes by a realistic amount. The closest is Mo et al.'s check: when one alternative was made clearly best, GPT-4o-mini switched to it 87.9% of the time. A forecasting model needs graded responses, not just this.

**The same public datasets keep reappearing.** Swissmetro is used in four of the eight papers, and the London Passenger Mode Choice data in three. These datasets are public and may be in the models' training data. Mo et al.'s dominance check partly addresses memorization; the other papers do not test it.

**The papers can't be compared directly.** Each uses different modes, metrics (accuracy, weighted or macro F1, divergence of shares) and sample sizes. Some report baselines taken from other papers.

**Data and region.** Only Xu & Jiao and Zhang & Xu test mode choice on U.S. household travel surveys. Mo et al. use the NHTS for trip purpose only. Zhang & Xu's six modes include no transit or bike.

**Model churn and cost.**

- Several papers rely on closed models that change over time.
- Results vary widely between models. The model chosen explained most of the variance in Alsaleh & Farooq.
- Open models run locally avoid both problems but need fine-tuning to compete.

**Possible next tests.**

- An LLM against a fully specified logit model with level-of-service variables, on the same data.
- Shifts in mode share under a time or cost change, compared with the logit's elasticities.
- A fine-tuned open model, run at ABM scale.

## Background reading (not in the index)

The works below are cited by the papers above; this note relies on the papers' summaries of them. Ben-Akiva et al. (2002) is cited in Alsaleh & Farooq.

- Ben-Akiva, M., & Lerman, S. R. (1985). *Discrete choice analysis: Theory and application to travel demand*. MIT Press.
- Hensher, D. A., & Ton, T. T. (2000). A comparison of the predictive potential of artificial neural networks and nested logit models for commuter mode choice. *Transportation Research Part E: Logistics and Transportation Review*, *36*(3), 155–172.
- McFadden, D. (1974). Conditional logit analysis of qualitative choice behavior. In P. Zarembka (Ed.), *Frontiers in econometrics* (pp. 105–142). Academic Press.
- Shmueli, D., Salomon, I., & Shefer, D. (1996). Neural network analysis of travel behavior: Evaluating tools for prediction. *Transportation Research Part C: Emerging Technologies*, *4*(3), 151–166.
- Train, K. E. (2009). *Discrete choice methods with simulation* (2nd ed.). Cambridge University Press.
