# Week 4 Assignment Report - AI in Software Engineering

## Part 1 - Theoretical Analysis
Q1: AI-driven code generation tools reduce development time by suggesting code, reducing boilerplate, and improving discoverability. Limitations include logical errors, security risks, and possible copyright concerns.

Q2: Supervised vs Unsupervised learning for bug detection: supervised requires labeled bug examples; unsupervised detects anomalies and novel bug types.

Q3: Bias mitigation is critical for fair personalization to avoid excluding groups and ensure equitable UX.


## Case Study Summary
AIOps improves deployment via predictive failure detection and automated root cause analysis.


## Part 2 - Practical Implementation

### Task 1 - Sorting function

Manual implementation and AI-suggested code shown in the notebook. Analysis: AI adds robustness (item.get, exception handling); both use Timsort so similar complexity O(n log n).


### Task 2 - Automated Testing

Selenium script included at `tests/selenium_login_test.py`. Summary: AI test tools improve locator resiliency and reduce maintenance.


### Task 3 - Predictive Model

Notebook contains a Random Forest model using scikit-learn's breast cancer dataset adapted to a multi-class (simulated) priority label; includes accuracy and F1 metrics.


## Part 3 - Ethical Reflection

Discusses dataset representation risks and mitigation with IBM AI Fairness 360 (reweighting, adversarial debiasing).


## Bonus - AutoDocAI Proposal

One-page proposal included in repo under `bonus/AutoDocAI_proposal.md`.


## How to run

- Open `notebooks/Week4_Assignment.ipynb` in Google Colab.
- Install requirements: scikit-learn, pandas, matplotlib, selenium, webdriver-manager

