# TokenFair Task 1 — Baseline Measurement Analysis Note

## Measured Results (`Qwen/Qwen2.5-0.5B`, 200 FLORES-200 `devtest` sentences)

| Language | Code | Tokens / Sentence | Fertility (tok/word) | Bytes / Token | Fragment Share | Ratio vs English |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| **English** | `eng_Latn` | 28.27 | 1.29 | 4.74 | 0.00% | 1.00x |
| **Hindi** | `hin_Deva` | 122.90 | 4.75 | 2.77 | 51.11% | 4.35x |
| **Marathi** | `mar_Deva` | 130.92 | 6.73 | 2.79 | 57.36% | 4.63x |
| **Gujarati** | `guj_Gujr` | 191.03 | 9.08 | 1.77 | 85.57% | 6.76x |
| **Kannada** | `kan_Knda` | 194.39 | 11.60 | 1.96 | 71.35% | 6.88x |
| **Tamil** | `tam_Taml` | 171.65 | 9.92 | 2.50 | 63.70% | 6.07x |

---

## 1. Which language is worst, and by how much compared with English?
**Kannada (`kan_Knda`)** is the worst overall by token count and fertility, requiring **194.39 tokens per sentence**—**6.88x** English (`28.27`)—and **11.60 tokens per word** (vs. `1.29` in English). Inspecting Kannada sentence `idx=93` (`ಕಾರ್ಖಾನೆಯಿಂದ ಬಿಳಿಯ ಹೊಗೆ ಬರುತ್ತಿರುವುದನ್ನು ಟಿವಿಗಳಲ್ಲಿ ಬಿತ್ತರಿಸಲಾಗುತ್ತಿದೆ.`) shows just **6 space-separated words exploding into 104 tokens** (`17.33` tokens/word; `71.15%` byte fragments), where Qwen2.5-0.5B keeps only a few base consonants intact (`'ಕ'`, `'ರ'`, `'ನ'`) while splitting vowel signs and virama (`ಾ`, `ಿ`, `ೆ`, `್`) into 2 byte-fragment tokens (`'à²'`, `'¾'`, `'à³'`, `'į'`). Notably, **Gujarati (`guj_Gujr`)** is close behind at **191.03 tokens/sentence (`6.76x`)** and is actually the worst on **bytes per token (`1.77`)** and **fragment share (`85.57%`)**.

## 2. Which language is best among the five, and why might that be?
**Hindi (`hin_Deva`)** is the best among the five Indian languages at **122.90 tokens per sentence (`4.35x` English)**, **4.75 fertility**, and **51.11% fragment share**. Hindi likely benefits from having substantially more Devanagari web text in Qwen2.5's pretraining corpus than Gujarati, Kannada, or Tamil, allowing BPE to learn more complete 3-byte UTF-8 Devanagari characters (and common two-character syllables like `'्र'` or `'ता'`) before hitting the 151,643-token vocabulary cap. Even so, Hindi still costs over **4.3x** as many tokens as English.

## 3. Do languages that share a script (Hindi and Marathi) behave similarly?
**Only at the byte-per-token level, not in fertility or sentence token cost.** Hindi and Marathi share Devanagari and achieve nearly identical `bytes_per_token` (**2.77** vs. **2.79**), because both map to 3-byte UTF-8 code points and share the same Devanagari character merges in Qwen2.5-0.5B. However, Marathi requires **6.5% more tokens per sentence** (**130.92** vs. **122.90**), has much higher **fertility (`6.73` vs. `4.75`)**, and suffers a higher **fragment share (`57.36%` vs. `51.11%`)**. Two factors explain this: Marathi attaches postpositions directly onto nouns (`झाडांमधून`, `अहवालांमध्ये` in `idx=93`, driving 74 tokens from 9 words), and Marathi-specific words/suffixes (`ळ`, `ण्या`, `ल्या`) received fewer BPE merges than Hindi.

## 4. What does the fragment share tell you about how the tokenizer handles that script?
Fragment share ranges from **51.11% (Hindi)** and **57.36% (Marathi)** up to **71.35% (Kannada)** and **85.57% (Gujarati)**, compared with **0.00% in English**. Because Qwen2.5 uses byte-level BPE and every Indic code point takes 3 UTF-8 bytes, a high fragment share proves that the tokenizer did not even merge most *individual characters* of that script. In Gujarati `idx=80` (`એટલાન્ટિકની`), **19 of the first 20 tokens** (`['àª', 'ı', 'àª', 'Ł', ...]`) decode to `\ufffd` (``), showing raw 2-byte prefix + 1-byte suffix splits on almost every letter (`1.77` bytes/token). Similarly, in Marathi `idx=106` (`प्लॉटिंग विश्लेषणाचा...`), **44 of 64 tokens (68.75%)** are raw byte fragments and **0** are whole Marathi words.

## 5. What happens to speed and memory on a phone? (Concrete consequence)
Autoregressive LLMs execute one full forward pass per generated token, and KV-cache RAM grows linearly with total sequence length. Using our **Stretch Goal D** linear latency model at a mid-range phone CPU speed of **20 tokens/sec**, generating the translation/reply equivalent of a **50-word English message** (`50 × 1.29 = 64.5` tokens, **~3.2 s**) expands to **~299 tokens (~14.9 s)** in Marathi (`4.63x`) and **~443 tokens (~22.2 s)** in Kannada (`6.88x`). Concretely, a Kannada user waiting for an offline keyboard suggestion or message rewrite waits **~22 seconds instead of ~3 seconds**, while the KV cache consumes **~6.9x more RAM** and hits the fixed context limit nearly 7x sooner.

## 6. What is one thing in your results that surprised you?
Two findings stood out:
1. **Fertility and bytes per token disagree across scripts.** Tamil has higher **fertility (`9.92`)** than Gujarati (**`9.08`**) because Tamil's agglutinative morphology creates fewer space-separated words per sentence, yet Tamil has **better `bytes_per_token` (`2.50` vs. `1.77`)** and **much lower `fragment_share` (`63.70%` vs. `85.57%`)** than Gujarati, because Qwen2.5 retained more intact 3-byte Tamil characters than Gujarati characters.
2. **Code-mixed ASCII numbers flatten the ratio.** In Marathi `idx=41` (`802.11 एन मानक 2.4Ghz आणि 5.0Ghz...`), the ratio vs. English drops to **2.07x** (60 vs. 29 tokens, `36.67%` fragments) because digit-by-digit splitting (`8,0,2,.,1,1`) affects English and Marathi equally, whereas pure prose (`idx=93`) spikes to **6.73x** (74 vs. 11 tokens).

---

## Summary of Stretch Goals (B, C, D, E)

- **Goal B — Cross-Tokenizer Comparison (`results/tokenizer_comparison.csv`, `results/tokenizer_comparison.png`)**:
  On the same 200 sentences, English-only `GPT-2` is even worse on Indian scripts (`202.14` Hindi, `217.92` Marathi, `336.49` Gujarati, `372.10` Kannada, `426.25` Tamil = `15.65x` English). By contrast, multilingual `BLOOM-560m` (`34.53–38.38` tok/sent, `1.25x–1.39x` English) and `NLLB-200` (`38.42–45.22` tok/sent, `1.23x–1.45x` English) keep all five Indian languages near English parity—confirming the bloat is caused by Qwen2.5's vocabulary allocation, not Indian scripts themselves.
- **Goal C — Distribution & Worst-Case Tail (`results/token_distribution.png`)**:
  Averages hide extreme long-tail sentences. English spans `10–74` tokens (median `27.0`, p95 `48.0`, worst `idx=19`), Marathi spans `35–326` tokens (median `124.5`, p95 `224.2`, worst `idx=3` at `5.17x` EN), and Kannada spans `61–537` tokens (median `180.5`, p95 `319.7`, worst `idx=197` at **537 tokens = 9.59x** English's 56 tokens).
- **Goal D — 50-Word Cost Estimate**:
  Assuming linear decoding time (`20 tok/s`) with 50 English words = `64.5` tokens (`3.22 s`), content-equivalent replies cost `14.02 s` (Hindi), `14.93 s` (Marathi), `19.58 s` (Tamil), `21.79 s` (Gujarati), and `22.17 s` (Kannada). Measuring 50 native space-separated words (`50 × fertility`) amplifies Kannada further to `579.9` tokens (`29.00 s`).
- **Goal E — Top-10 Fragment-Share Error Analysis**:
  Across all 1,000 Indian-language sentences, **all 10 of the highest fragment-share sentences are in Gujarati (`89.84%–92.66%`)**, and all 10 contain **0 ASCII alphanumeric characters** (vs. mean `5.80` ASCII chars in the bottom 10). Within Marathi, the top-10 (`65.57%–68.75%`, led by `idx=106` at `68.75%`) are dominated by dense Devanagari conjuncts and transliterated English technical/proper nouns (`प्लॉटिंग विश्लेषणाचा`, `यू.एस. संरक्षण विभाग`, `स्ट्रॅटेजिक कमांड`).
