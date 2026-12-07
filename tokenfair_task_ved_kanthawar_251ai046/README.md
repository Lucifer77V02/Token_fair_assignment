# TokenFair Task 1: Tokenizer Baseline Measurement

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lucifer77V02/Token_fair_assignment/blob/main/tokenfair_task_ved_kanthawar_251ai046/task1.ipynb)

Baseline measurement of **Qwen/Qwen2.5-0.5B** tokenization cost across **English** and five Indian languages (**Hindi, Marathi, Gujarati, Kannada, Tamil**) on 200 parallel sentences from the **FLORES-200 `devtest`** split, plus Stretch Goals **B, C, D, and E**.

---

## Quickstart (Clone & Launch)

```bash
git clone https://github.com/Lucifer77V02/Token_fair_assignment.git
cd Token_fair_assignment/tokenfair_task_ved_kanthawar_251ai046
pip install -r requirements.txt
```

Run either in **Jupyter / Google Colab** (`task1.ipynb` -> *Restart and Run All*) or directly from the terminal without Jupyter:

```bash
python run_task1.py
```

- **No GPU required**: runs on CPU in under a minute once tokenizer weights are cached.
- **Portable relative paths**: uses `./data/` and `./results/` only.
- **Zero-friction data loading**: checks `./data/flores200_dataset/devtest/`, then tries `openlanguagedata/flores_plus` on Hugging Face (if authenticated), and automatically falls back to the official `facebookresearch/flores` FLORES-200 archive if needed.

---

## Repository Structure

```text
tokenfair_task_ved_kanthawar_251ai046/
├── README.md                          # Setup, launch instructions, AI disclosure, learnings
├── NOTE.md                            # Half-page analysis note (Step 6) + Stretch Goals summary
├── learning-log.md                    # Daily learning log & open question
├── requirements.txt                   # Python dependencies
├── run_task1.py                       # CLI runner for task1.ipynb (no Jupyter required)
├── task1.ipynb                        # End-to-end re-runnable notebook (Steps 0–7 + Goals B–E)
├── data/flores200_dataset/devtest/    # Aligned FLORES-200 devtest sentences for the 6 languages
└── results/
    ├── metrics.csv                    # Qwen2.5-0.5B baseline metrics (1 row per language)
    ├── tokens_per_sentence.png        # Bar chart of Qwen2.5-0.5B average tokens per sentence
    ├── fragments_examples.md          # 5 inspected Marathi sentences vs English (Step 4)
    ├── tokenizer_comparison.csv       # Goal B: Qwen2.5-0.5B vs GPT-2 vs BLOOM-560m vs NLLB-200
    ├── tokenizer_comparison.png       # Goal B: Grouped bar chart across tokenizers
    └── token_distribution.png         # Goal C: Per-sentence histograms (English, Marathi, Kannada)
```

---

## Key Results (`Qwen/Qwen2.5-0.5B`)

| Language | Tokens / Sent | Fertility | Bytes / Token | Fragment Share | Ratio vs English |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English | 28.27 | 1.29 | 4.74 | 0.00% | 1.00x |
| Hindi | 122.90 | 4.75 | 2.77 | 51.11% | 4.35x |
| Marathi | 130.92 | 6.73 | 2.79 | 57.36% | 4.63x |
| Gujarati | 191.03 | 9.08 | 1.77 | 85.57% | 6.76x |
| Kannada | 194.39 | 11.60 | 1.96 | 71.35% | 6.88x |
| Tamil | 171.65 | 9.92 | 2.50 | 63.70% | 6.07x |

![Tokens per Sentence](results/tokens_per_sentence.png)

### Stretch Goal Highlights
- **Goal B (Cross-tokenizer comparison)**: ![Tokenizer Comparison](results/tokenizer_comparison.png)
- **Goal C (Per-sentence distribution)**: ![Token Distribution](results/token_distribution.png)

---

## 3 Things Learned & 1 Thing Not Yet Understood

**3 things learned:**
1. **Byte-level BPE & UTF-8 interaction**: Devanagari, Gujarati, Kannada, and Tamil characters each take 3 UTF-8 bytes (`0xE0 ...`), so when a tokenizer lacks merges for a script, it splits single letters into 2–3 raw byte tokens that decode individually to `\ufffd` (``).
2. **Fertility vs. Bytes per Token**: Space-based word fertility (`tokens / words`) depends heavily on language morphology (agglutinative languages like Kannada and Tamil have fewer spaces and higher fertility), whereas `bytes_per_token` isolates raw script compression independently of word boundaries.
3. **Vocabulary coverage drives the disparity**: Comparing Qwen2.5-0.5B (`4.35x–6.88x`) and GPT-2 (`7.42x–15.65x`) against BLOOM-560m (`1.25x–1.39x`) and NLLB-200 (`1.23x–1.45x`) shows that Indian-script inflation is caused by under-representation in vocabulary training, not by inherent script complexity.

**1 thing I do not yet fully understand:**
- How adding new merged Indian-script tokens to Qwen2.5-0.5B (vocabulary expansion / embedding surgery) initializes embeddings for those new tokens without degrading the model's existing English/reasoning weights during fine-tuning.

---

## AI-Use Disclosure & Time Spent

- **Time spent**: ~3.5 hours (dataset verification, metric computation, sentence-level split inspection, stretch goals B–E, notebook verification, and write-up).
- **AI assistance used**:
  - Used AI coding assistance to structure `task1.ipynb` with a portable FLORES-200 fallback loader, generate matplotlib visualizations, and run helper scripts to extract token breakdowns and top-10 fragment-share statistics.
  - All code, metrics, token splits, and sanity checks were executed locally and verified directly against the generated `results/` outputs.
