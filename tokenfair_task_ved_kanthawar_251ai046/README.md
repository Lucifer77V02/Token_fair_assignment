# TokenFair Task 1: Tokenizer Baseline Measurement

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lucifer77V02/Token_fair_assignment/blob/main/tokenfair_task_ved_kanthawar_251ai046/task1.ipynb)

A reproducible baseline study measuring how **Qwen2.5-0.5B** (`Qwen/Qwen2.5-0.5B`, vocabulary size `151,643`) tokenizes **English** and five Indian languages (**Hindi, Marathi, Gujarati, Kannada, Tamil**) on the exact same **200 parallel sentences** from the **FLORES-200 `devtest`** benchmark—including core baseline metrics, token-by-token split inspections (`mar_Deva`), and **Stretch Goals B, C, D, and E**.

---

## Table of Contents
1. [Why This Project Exists](#1-why-this-project-exists)
2. [How Tokenization & Metrics Work](#2-how-tokenization--metrics-work)
3. [Dataset & Experimental Setup](#3-dataset--experimental-setup)
4. [Quickstart (Colab, Jupyter, or Terminal)](#4-quickstart-colab-jupyter-or-terminal)
5. [Repository Structure](#5-repository-structure)
6. [Core Baseline Results (`Qwen/Qwen2.5-0.5B`)](#6-core-baseline-results-qwenqwen25-05b)
7. [Token Split Inspection Summary (Marathi)](#7-token-split-inspection-summary-marathi)
8. [Stretch Goals (B, C, D, E)](#8-stretch-goals-b-c-d-e)
9. [3 Things Learned & 1 Open Question](#9-3-things-learned--1-open-question)
10. [AI-Use Disclosure & Time Spent](#10-ai-use-disclosure--time-spent)

---

## 1. Why This Project Exists

**TokenFair** is an offline Android keyboard powered by an on-device **0.5B-parameter language model (`Qwen2.5-0.5B`)** for spelling correction, tone rewriting, and translation directly on a phone CPU.

Because `Qwen2.5-0.5B` was trained predominantly on English and Chinese text, its tokenizer has very few learned merges for Indian scripts. That creates a severe "token tax" for Indian-language users on mobile hardware:
- **Slower generation**: autoregressive LLMs decode **1 token per forward pass**, so `5x–7x` more tokens means roughly `5x–7x` longer wait times.
- **Higher RAM usage**: the model's **KV cache** grows linearly with token count, increasing memory pressure on budget phones.
- **Shorter effective context window**: long sentences hit fixed context limits ~`4x–7x` faster.
- **Lower generation quality**: words are shattered into sub-character byte pieces rather than meaningful lexical units.

Task 1 establishes exact, reproducible numbers proving how severe this baseline fragmentation is before we design a fairer tokenizer.

---

## 2. How Tokenization & Metrics Work

### Byte-Level BPE and UTF-8 Bytes
`Qwen2.5-0.5B` uses **byte-level Byte-Pair Encoding (BPE)**. It starts from raw UTF-8 bytes (`0–255`) and iteratively merges frequent neighboring byte pairs into vocabulary tokens (`151,643` entries total):
- **English (ASCII)**: 1 character = **1 UTF-8 byte**. Frequent words merge into single tokens (`" website"` → 1 token).
- **Indian scripts (Devanagari, Gujarati, Kannada, Tamil)**: 1 Unicode code point = **3 UTF-8 bytes** (`0xE0 ...`). When a script was rare in pretraining data, BPE runs out of vocabulary slots before merging even single characters—splitting a single letter into **2 or 3 raw byte tokens**.
- **Fragment tokens (`\ufffd`)**: When decoding a single token ID with `tok.decode([id])` produces the Unicode replacement character `\ufffd` (``), that token contains only an incomplete slice of a multi-byte UTF-8 character (e.g. `'àª'` = 2 bytes out of 3, or `'à¤¾à¤'` crossing two characters).

### Exact Metric Definitions
All sentences are encoded with **`add_special_tokens=False`** so only real text tokens are counted (no BOS/EOS padding markers):

| Metric | Formula | What It Measures | Better Is |
| :--- | :--- | :--- | :--- |
| **Tokens per sentence** | $\frac{\text{total tokens}}{200}$ | Average sequence length cost per sentence | Lower |
| **Fertility** | $\frac{\text{total tokens}}{\text{total words}}$ (space-split) | Average tokens needed per word (`1.0` = 1 token/word) | Lower |
| **Bytes per token** | $\frac{\text{total UTF-8 bytes}}{\text{total tokens}}$ | Text density per token (independent of word spacing) | Higher |
| **Fragment share** | $\frac{\text{tokens where }\texttt{\textbackslash ufffd}\in\texttt{decode([id])}}{\text{total tokens}}$ | Fraction of tokens that are broken partial UTF-8 bytes | Lower |
| **Ratio vs English** | $\frac{\text{tokens/sentence}_{\text{lang}}}{\text{tokens/sentence}_{\text{English}}}$ | Token overhead relative to English (`1.00x` = parity) | Lower |

---

## 3. Dataset & Experimental Setup

- **Benchmark**: **FLORES-200 (`devtest` split)**, first **200 sentences** (`idx = 0..199`).
- **Why parallel sentences?** Row `i` expresses the **exact same meaning** in all six languages, isolating differences caused by the **tokenizer** rather than sentence topic or complexity.
- **Languages measured**:
  - **English** (`eng_Latn`) — baseline
  - **Hindi** (`hin_Deva`) — Devanagari script
  - **Marathi** (`mar_Deva`) — Devanagari script (author's strongest regional language, used for Step 1 & Step 4)
  - **Gujarati** (`guj_Gujr`) — Gujarati script
  - **Kannada** (`kan_Knda`) — Kannada script
  - **Tamil** (`tam_Taml`) — Tamil script
- **Automated sanity checks** (verified in `task1.ipynb`):
  1. Every language has exactly `200` non-empty, row-aligned sentences.
  2. English has the lowest tokens/sentence (`28.27`).
  3. English fertility falls within `[1.0, 2.0]` (`1.2895`).

---

## 4. Quickstart (Colab, Jupyter, or Terminal)

### Option A: Launch in Google Colab
Click the **Open in Colab** badge at the top of this README, then select **Runtime → Run all**.

### Option B: Run Locally (Jupyter or CLI)
```bash
git clone https://github.com/Lucifer77V02/Token_fair_assignment.git
cd Token_fair_assignment/tokenfair_task_ved_kanthawar_251ai046
pip install -r requirements.txt
```

Run all cells in Jupyter (`task1.ipynb` → **Restart and Run All**), or execute the entire notebook deterministically from the terminal without Jupyter:
```bash
python run_task1.py
```

### Portability & Offline Resilience
- **No GPU required**: executes on CPU in ~30–60 seconds once tokenizer files are cached.
- **No hard-coded paths**: uses relative paths (`./data/`, `./results/`) only.
- **Resilient data & model loading**:
  - Checks `./data/flores200_dataset/devtest/*.devtest` first (included in repo for instant offline reproducibility).
  - Otherwise tries Hugging Face `openlanguagedata/flores_plus` (when authenticated), and automatically falls back to downloading `facebookresearch/flores` (`flores200_dataset.tar.gz`).
  - `load_tokenizer_resilient()` falls back to `local_files_only=True` if Hugging Face Hub is unreachable when weights are already cached.

---

## 5. Repository Structure

```text
tokenfair_task_ved_kanthawar_251ai046/
├── README.md                          # Detailed project guide, results, learnings & AI disclosure
├── NOTE.md                            # Concise half-page analysis (Step 6) + Stretch Goals B–E
├── learning-log.md                    # Daily learning log and open research question
├── requirements.txt                   # Minimal Python dependencies
├── run_task1.py                       # CLI runner executing task1.ipynb cells sequentially
├── task1.ipynb                        # Complete re-runnable notebook (Steps 0–7 + Goals B–E)
├── .gitignore                         # Ignores downloaded tarballs, caches, and checkpoints
├── data/flores200_dataset/devtest/    # Aligned FLORES-200 devtest sentences for all 6 languages
└── results/
    ├── metrics.csv                    # Core Qwen2.5-0.5B metrics (1 row per language)
    ├── tokens_per_sentence.png        # Core bar chart: tokens per sentence & ratio vs English
    ├── fragments_examples.md          # Step 4: 5 inspected Marathi sentences vs English
    ├── tokenizer_comparison.csv       # Goal B: Qwen2.5-0.5B vs GPT-2 vs BLOOM-560m vs NLLB-200
    ├── tokenizer_comparison.png       # Goal B: Multi-tokenizer comparison chart
    └── token_distribution.png         # Goal C: Per-sentence histograms (English, Marathi, Kannada)
```

---

## 6. Core Baseline Results (`Qwen/Qwen2.5-0.5B`)

| Language | Code | Tokens / Sentence | Fertility (tok/word) | Bytes / Token | Fragment Share | Ratio vs English |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| **English** | `eng_Latn` | 28.27 | 1.29 | 4.74 | 0.00% | 1.00x |
| **Hindi** | `hin_Deva` | 122.90 | 4.75 | 2.77 | 51.11% | 4.35x |
| **Marathi** | `mar_Deva` | 130.92 | 6.73 | 2.79 | 57.36% | 4.63x |
| **Gujarati** | `guj_Gujr` | 191.03 | 9.08 | 1.77 | 85.57% | 6.76x |
| **Kannada** | `kan_Knda` | 194.39 | 11.60 | 1.96 | 71.35% | 6.88x |
| **Tamil** | `tam_Taml` | 171.65 | 9.92 | 2.50 | 63.70% | 6.07x |

![Tokens per Sentence](results/tokens_per_sentence.png)

### Key Takeaways
- **Worst by token count & fertility**: **Kannada** (`194.39` tokens/sentence = **`6.88x` English**, `11.60` tokens/word). In sentence `idx=93`, just **6 Kannada words** become **104 tokens** (`17.33` tokens/word, `71.15%` fragments).
- **Worst by byte density & fragmentation**: **Gujarati** (`1.77` bytes/token, **`85.57%` fragment share**). In `idx=80` (`એટલાન્ટિકની...`), **19 of the first 20 tokens** decode to `\ufffd` (`['àª', 'ı', 'àª', 'Ł', ...]`).
- **Best among the five Indian languages**: **Hindi** (`122.90` tokens/sentence = **`4.35x` English**, `51.11%` fragments), benefiting from higher Devanagari web prevalence in Qwen2.5's pretraining mix.
- **Same script, different cost**: Hindi and Marathi share Devanagari and have nearly identical `bytes_per_token` (**`2.77`** vs. **`2.79`**), but Marathi needs **6.5% more tokens/sentence** (`130.92` vs. `122.90`) and has much higher fertility (`6.73` vs. `4.75`) due to agglutinative postpositions (`-च्या`, `-मध्ये`, `-मधून`) and fewer Marathi-specific merges.
- **Fertility vs. Bytes/Token divergence**: Tamil has higher fertility than Gujarati (`9.92` vs. `9.08`) because Tamil merges morphemes into longer space-separated words, yet Tamil achieves better `bytes_per_token` (`2.50` vs. `1.77`) and lower `fragment_share` (`63.70%` vs. `85.57%`).

---

## 7. Token Split Inspection Summary (Marathi)

Across all **5 inspected Marathi sentences** in [results/fragments_examples.md](results/fragments_examples.md), **0 whole Marathi words** exist as single tokens (`Qwen2.5-0.5B` splits every native word into single characters, Devanagari matra pieces, or raw byte fragments):

| Sentence Index | Case Type | English Tokens | Marathi Tokens | Ratio (MR/EN) | Marathi Fragment Share | Why |
| :---: | :--- | ---: | ---: | ---: | ---: | :--- |
| `41` | **Unusually low ratio** | 29 | 60 | **2.07x** | 36.67% | Heavy ASCII numbers/units (`802.11`, `2.4Ghz`, `5.0Ghz`) split digit-by-digit in both languages |
| `93` | **Unusually high ratio** | 11 | 74 | **6.73x** | 62.16% | Simple English words (1 token each) vs. Marathi suffixed compounds (`दूरदर्शनच्या` = 13 tokens) |
| `106` | **Highest Marathi frag share** | 13 | 64 | **4.92x** | **68.75%** | Zero ASCII characters; dense conjuncts & loanwords (`प्लॉटिंग` = 9 tokens vs. 1 in English) |
| `113` | Typical native prose | 18 | 74 | **4.11x** | 45.95% | Short function words split per character (`हा` = 2 tokens, `होतो` = 4 tokens) |
| `81` | Mixed script / acronym | 20 | 91 | **4.55x** | 41.76% | `(NHC)` costs 4 tokens in both, while `नॅशनल हरिकेन सेंटर` takes 17 tokens vs. 3 in English |

---

## 8. Stretch Goals (B, C, D, E)

### Goal B — Cross-Tokenizer Comparison ([results/tokenizer_comparison.csv](results/tokenizer_comparison.csv))
Testing three additional public tokenizers on the **same 200 FLORES sentences** proves that the token bloat is specific to English/Chinese-centric vocabularies, not Indian scripts:

| Language | Qwen2.5-0.5B | GPT-2 | BLOOM-560m | NLLB-200 |
| :--- | ---: | ---: | ---: | ---: |
| **English** | 28.27 | 27.23 | 27.69 | 31.22 |
| **Hindi** | 122.90 | 202.14 | 35.88 | 38.43 |
| **Marathi** | 130.92 | 217.92 | 34.54 | 40.37 |
| **Gujarati** | 191.03 | 336.49 | 38.38 | 43.27 |
| **Kannada** | 194.39 | 372.10 | 36.98 | 43.21 |
| **Tamil** | 171.65 | 426.25 | 36.32 | 45.22 |

- **GPT-2** (English-only BPE) explodes up to **`426.25` tokens/sentence** in Tamil (**`15.65x`** English).
- **BLOOM-560m** (`1.25x–1.39x`) and **NLLB-200** (`1.23x–1.45x`) bring all five Indian languages within ~1.4x of English.

![Tokenizer Comparison](results/tokenizer_comparison.png)

### Goal C — Distribution & Worst-Case Tail
Averages conceal severe long-tail spikes:
- **English**: min `10`, median `27.0`, p95 `48.0`, max **`74`** (`idx=19`)
- **Marathi**: min `35`, median `124.5`, p95 `224.2`, max **`326`** (`idx=3`, `5.17x` EN)
- **Kannada**: min `61`, median `180.5`, p95 `319.7`, max **`537`** (`idx=197`, **`9.59x`** English's 56 tokens)

![Token Distribution](results/token_distribution.png)

### Goal D — 50-Word Message Phone Latency Estimate
Assuming linear decoding latency on a mid-range mobile CPU at **`20 tokens/sec`** (ignoring prefill overhead), generating a **50-word English-equivalent message** (`64.47` tokens, **`3.22 s`**) scales to:
- **Hindi**: `280.3` tokens → **`14.02 s`** (`4.35x`)
- **Marathi**: `298.6` tokens → **`14.93 s`** (`4.63x`)
- **Tamil**: `391.5` tokens → **`19.58 s`** (`6.07x`)
- **Gujarati**: `435.7` tokens → **`21.79 s`** (`6.76x`)
- **Kannada**: `443.4` tokens → **`22.17 s`** (`6.88x`, or `29.00 s` for 50 native space-separated Kannada words)

### Goal E — Top-10 Highest Fragment-Share Error Analysis
- Across all **1,000 Indian-language sentences**, **all 10 of the highest fragment-share sentences are in Gujarati (`89.84%–92.66%`)**, led by `idx=80` (`92.66%`, `164/177` tokens).
- Every single one of those top-10 sentences contains **`0` ASCII alphanumeric characters** (vs. mean `5.80` in the bottom 10), meaning pure Indic script with virama conjuncts and transliterated names leaves zero ASCII tokens to dilute the byte-split rate.
- Within **Marathi**, the top-10 fragment-share sentences (`65.57%–68.75%`, led by `idx=106` at `68.75%`) are similarly packed with dense Devanagari conjuncts and transliterated English nouns (`प्लॉटिंग विश्लेषणाचा`, `स्ट्रॅटेजिक कमांड`).

---

## 9. 3 Things Learned & 1 Open Question

**3 things learned:**
1. **Byte-level BPE & UTF-8 interaction**: Devanagari, Gujarati, Kannada, and Tamil characters each require 3 UTF-8 bytes, so missing merges cause single letters to split into partial byte tokens decoding to `\ufffd`.
2. **Fertility vs. Bytes per Token**: Space-based fertility (`tokens / words`) shifts with agglutinative grammar, whereas `bytes_per_token` isolates pure script compression.
3. **Vocabulary allocation is the root cause**: Cross-tokenizer testing (`BLOOM-560m`, `NLLB-200`) demonstrates that Indic token inflation drops from `4.35x–6.88x` down to `1.23x–1.45x` when Indic scripts are properly represented in the vocabulary.

**1 thing I do not yet fully understand:**
- When adding custom Indian-script tokens to `Qwen2.5-0.5B` (vocabulary expansion / embedding surgery), how are embeddings for newly added tokens initialized without destabilizing the model's pretrained English weights during limited fine-tuning?

*(See [learning-log.md](learning-log.md) and [NOTE.md](NOTE.md) for the full write-up and daily log.)*

---

## 10. AI-Use Disclosure & Time Spent

- **Time spent**: ~3.5 hours (dataset alignment verification, baseline metrics, Marathi split inspection, Stretch Goals B–E, notebook/CLI reproducibility checks, and analysis write-up).
- **AI assistance used**:
  - Used AI coding assistance to structure `task1.ipynb` with a portable FLORES-200 fallback loader and offline-resilient tokenizer loader, build `run_task1.py`, plot matplotlib charts, and extract exact token-level breakdowns and top-10 fragment-share statistics.
  - Every script, metric, token split, and sanity check was executed locally and verified directly against the saved outputs in `results/`.
