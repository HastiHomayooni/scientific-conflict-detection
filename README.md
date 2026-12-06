# Detecting Scientific Conflicts with Prompting

## Assignment 1 – Engineering with Generative AI

**Author:** Hasti Homayooni  
**University:** RPTU Kaiserslautern-Landau  
**Semester:** Winter Semester 2026/27

## 1. Project Overview

This project investigates the ability of large language
models to detect scientific disagreements between
research papers using different prompting strategies.

Three conflicting paper pairs are evaluated using:

- Zero-shot prompting
- Structured prompting
- Definition-guided prompting

The third strategy is an exploratory follow-up experiment
designed after observing the initial results.

## 2. Paper Pairs

| Pair | Research Topic | Gold Conflict Type |
|---|---|---|
| 1 | Attention as Explanation | definition_scope_mismatch |
| 2 | Neural Collaborative Filtering | replication_failure |
| 3 | AtomNet and DUD-E Dataset Bias | methodological_disagreement |

Bibliographic details, reference answers, and supporting
evidence are provided in the gold_labels directory.

## 3. Project Structure

```text
project/
├── papers/
│   ├── pair1/
│   │   ├── paper_a.pdf
│   │   └── paper_b.pdf
│   ├── pair2/
│   │   ├── paper_a.pdf
│   │   └── paper_b.pdf
│   └── pair3/
│       ├── paper_a.pdf
│       └── paper_b.pdf
├── gold_labels/
│   ├── pair1.json
│   ├── pair2.json
│   └── pair3.json
├── inputs/
│   ├── pair1.json
│   ├── pair2.json
│   └── pair3.json
├── prompts/
│   ├── zero_shot.txt
│   ├── structured.txt
│   └── definition_guided.txt
├── notebooks/
│   └── Assignment_1.ipynb
├── results/
│   ├── all_results.json
│   ├── evaluation.json
│   ├── evaluation.csv
│   ├── strategy_summary.csv
│   └── type_comparison.csv
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

The results directory also contains the individual JSON
responses for all nine experiments.

## 4. Installation

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root using
`.env.example` as a template:

```env
GROQ_API_KEY=your_api_key_here
GROQ_MODEL=openai/gpt-oss-120b
```

A valid Groq API key is required.

Do not commit the `.env` file to Git.

## 5. Running the Experiments

Ensure that the six paper PDFs are available under
the papers directory using the filenames shown above.
The source URLs are included in the gold-label JSON files.

Open `notebooks/Assignment_1.ipynb` using Jupyter
Notebook or Visual Studio Code.

Execute the notebook cells sequentially.

The notebook performs the following steps:

1. Verify the research paper files.
2. Load the reference gold labels.
3. Extract the paper abstracts.
4. Prepare the model inputs.
5. Load the prompting templates.
6. Connect to the Groq API.
7. Run the initial six experiments.
8. Evaluate the initial responses.
9. Run the three definition-guided experiments.
10. Save the final results and evaluation files.

## 6. Model Configuration

- Model: openai/gpt-oss-120b
- Provider: Groq
- Temperature: 0.0
- Reasoning effort: medium
- Maximum completion tokens: 4096
- Response format: JSON object

All prompting strategies receive the same paper titles
and abstracts.

Gold-label answers are not included in the model prompts.

## 7. Evaluation

The model responses are evaluated using:

- Conflict type accuracy
- Conflicting claim accuracy
- Explanation quality on a scale from 1 to 5

Conflict type correctness is calculated automatically
using exact matching against the reference labels.

Claim correctness and explanation quality are assessed
manually with AI assistance.

## 8. Results

| Strategy | Type Accuracy | Claim Accuracy | Mean Explanation Score |
|---|---:|---:|---:|
| Zero-shot | 0.00% | 66.67% | 3.67/5 |
| Structured | 0.00% | 66.67% | 3.00/5 |
| Definition-guided | 66.67% | 66.67% | 4.00/5 |

All nine experiments produced valid JSON responses.

Definition-guided prompting achieved the highest
conflict type accuracy and explanation quality in
this small experimental dataset.

## 9. Reproducibility

The original model responses and evaluation results
are preserved in the results directory.

Existing individual experiment JSON files are reused
to avoid overwriting the original responses.

To generate fresh responses, first back up the original
results and then remove the individual experiment JSON
files before executing the notebook.

New API responses may differ from the original responses,
even with temperature set to zero.

Manual claim assessments and explanation scores must
be reviewed again if new responses are generated.

## 10. AI Tool Disclosure

ChatGPT assisted with literature exploration, gold-label
drafting, Python implementation, prompt design,
evaluation suggestions, and documentation.

GPT-OSS-120B through the Groq API generated the
experimental responses.

The original model outputs were retained without
correction.

## 11. Limitations

The experiment includes only three paper pairs and
one response per pair and strategy.

The definition-guided strategy was designed after
observing the initial results.

Therefore, the findings are exploratory and should
not be generalized to all scientific disagreements.

Abstract-only analysis may lack important methodological
and experimental evidence. These limitations motivate
the use of Retrieval-Augmented Generation in Assignment 2.