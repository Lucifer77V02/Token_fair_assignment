# Inspected Token Splits: 5 Marathi Sentences vs. English (`Qwen/Qwen2.5-0.5B`)

All five sentences below come from the **FLORES-200 `devtest`** split (0-based row indices from the first 200 parallel sentences) and were encoded with `add_special_tokens=False`.

- **Whole words**: tokens that decode to a complete lexical word (optionally with a leading space).
- **Word pieces / valid symbols**: tokens that decode to valid UTF-8 subwords, single Devanagari characters/matras, digits, ASCII fragments, or punctuation (no `\ufffd`).
- **Raw byte fragments**: tokens whose single-ID `decode([id])` contains `\ufffd` (``), meaning the token holds only 1–2 bytes of a 3-byte UTF-8 Devanagari character (or crosses a character boundary, such as `'Ġà¤'` or `'à¤¾à¤'`).

---

## 1. Unusually Low Ratio (`idx = 41`, Ratio = 2.07x)

- **Marathi (`mar_Deva`)**: `802.11 एन मानक 2.4Ghz आणि 5.0Ghz वारंवारता दोन्हीवर कार्यरत आहे.`
- **English (`eng_Latn`)**: `The 802.11n standard operates on both the 2.4Ghz and 5.0Ghz frequencies.`
- **Token counts**: Marathi = **60 tokens** (10 words) | English = **29 tokens** (11 words) | **Ratio = 2.07x** (baseline Marathi average = 4.63x)
- **English tokens (`convert_ids_to_tokens`)**:
  `['The', 'Ġ', '8', '0', '2', '.', '1', '1', 'n', 'Ġstandard', 'Ġoperates', 'Ġon', 'Ġboth', 'Ġthe', 'Ġ', '2', '.', '4', 'G', 'hz', 'Ġand', 'Ġ', '5', '.', '0', 'G', 'hz', 'Ġfrequencies', '.']`
- **Marathi tokens (`convert_ids_to_tokens`)**:
  `['8', '0', '2', '.', '1', '1', 'Ġà¤', 'ı', 'à¤¨', 'Ġà¤®', 'à¤¾à¤', '¨', 'à¤ķ', 'Ġ', '2', '.', '4', 'G', 'hz', 'Ġà¤', 'Ĩ', 'à¤£', 'à¤¿', 'Ġ', '5', '.', '0', 'G', 'hz', 'Ġà¤', 'µ', 'à¤¾à¤', '°', 'à¤Ĥ', 'à¤µ', 'à¤¾à¤', '°', 'à¤¤', 'à¤¾', 'Ġà¤', '¦', 'à¥ĭ', 'à¤¨', 'à¥įà¤', '¹', 'à¥Ģ', 'à¤µ', 'à¤°', 'Ġà¤ķ', 'à¤¾à¤', '°', 'à¥įà¤', '¯', 'à¤°', 'à¤¤', 'Ġà¤', 'Ĩ', 'à¤¹', 'à¥ĩ', '.']`
- **Breakdown**:
  - **English (29 tokens)**: 8 whole lexical words (`'The'`, `' standard'`, `' operates'`, `' on'`, `' both'`, `' the'`, `' and'`, `' frequencies'`), 20 word/digit pieces (`'8'`, `'0'`, `'2'`, `'.'`, `'1'`, `'1'`, `'n'`, `'2'`, `'4'`, `'G'`, `'hz'`, `'5'`, `'0'`, spaces, period), **0 raw byte fragments**.
  - **Marathi (60 tokens)**: **0 whole Marathi words**, 38 valid word/ASCII/punctuation pieces (digits `8,0,2,1,1,2,4,5,0`, `'G'`, `'hz'`, spaces, `'.'`, and 17 single Devanagari characters/matras such as `'न'`, `' म'`, `'क'`, `'ण'`, `'ि'`, `'ं'`, `'व'`, `'त'`, `'ा'`, `'ो'`, `'ी'`, `'र'`, `' क'`, `'ह'`, `'े'`), and **22 raw byte fragments (36.7%)** (`'Ġà¤'`, `'ı'`, `'à¤¾à¤'`, `'¨'`, `'à¥įà¤'`, `'¹'`, etc.).
- **Why the ratio is unusually low (2.07x)**: Over a third of this sentence consists of ASCII technical identifiers (`802.11`, `2.4Ghz`, `5.0Ghz`). Qwen2.5 tokenizes digits one character at a time (`'8'`, `'0'`, `'2'`, `'.'`, `'1'`, `'1'`) in *both* languages, inflating English to 29 tokens for 11 words while costing zero extra Devanagari byte splits in Marathi.

---

## 2. Unusually High Ratio (`idx = 93`, Ratio = 6.73x)

- **Marathi (`mar_Deva`)**: `दूरदर्शनच्या अहवालांमध्ये झाडांमधून पांढरा धूर येत असल्याचे दाखविले आहे.`
- **English (`eng_Latn`)**: `Television reports show white smoke coming from the plant.`
- **Token counts**: Marathi = **74 tokens** (9 words) | English = **11 tokens** (9 words) | **Ratio = 6.73x** (highest Marathi-to-English ratio in the 200-sentence set)
- **English tokens (`convert_ids_to_tokens`)**:
  `['Te', 'levision', 'Ġreports', 'Ġshow', 'Ġwhite', 'Ġsmoke', 'Ġcoming', 'Ġfrom', 'Ġthe', 'Ġplant', '.']`
- **Marathi tokens (`convert_ids_to_tokens`)**:
  `['à¤¦', 'à¥', 'Ĥ', 'à¤°', 'à¤¦', 'à¤°', 'à¥įà¤', '¶', 'à¤¨', 'à¤ļ', 'à¥įà¤', '¯', 'à¤¾', 'Ġà¤', 'ħ', 'à¤¹', 'à¤µ', 'à¤¾à¤', '²', 'à¤¾à¤', 'Ĥ', 'à¤®', 'à¤§', 'à¥įà¤', '¯', 'à¥ĩ', 'Ġà¤', 'Ŀ', 'à¤¾à¤', '¡', 'à¤¾à¤', 'Ĥ', 'à¤®', 'à¤§', 'à¥', 'Ĥ', 'à¤¨', 'Ġà¤ª', 'à¤¾à¤', 'Ĥ', 'à¤¢', 'à¤°', 'à¤¾', 'Ġà¤', '§', 'à¥', 'Ĥ', 'à¤°', 'Ġà¤', '¯', 'à¥ĩà¤', '¤', 'Ġà¤', 'ħ', 'à¤¸', 'à¤²', 'à¥įà¤', '¯', 'à¤¾à¤', 'ļ', 'à¥ĩ', 'Ġà¤', '¦', 'à¤¾à¤', 'ĸ', 'à¤µ', 'à¤¿à¤', '²', 'à¥ĩ', 'Ġà¤', 'Ĩ', 'à¤¹', 'à¥ĩ', '.']`
- **Breakdown**:
  - **English (11 tokens)**: 8 whole lexical words (`' reports'`, `' show'`, `' white'`, `' smoke'`, `' coming'`, `' from'`, `' the'`, `' plant'`), 2 word pieces (`'Te'`, `'levision'`), plus `'.'`, **0 raw byte fragments**.
  - **Marathi (74 tokens)**: **0 whole Marathi words**, 28 valid character/punctuation pieces (e.g., `'द'`, `'र'`, `'न'`, `'च'`, `'ा'`, `'ह'`, `'व'`, `'म'`, `'ध'`, `'.'`), and **46 raw byte fragments (62.2%)**. Even a single compound word like `दूरदर्शनच्या` ("of television") expands into **13 tokens** (`['à¤¦', 'à¥', 'Ĥ', 'à¤°', 'à¤¦', 'à¤°', 'à¥įà¤', '¶', 'à¤¨', 'à¤ļ', 'à¥įà¤', '¯', 'à¤¾']`).
- **Why the ratio is unusually high (6.73x)**: Every English content word here is a common high-frequency word encoded in 1 token (except `Television` = 2 tokens), whereas the Marathi translation packs postpositional suffixes (`-च्या`, `-मध्ये`, `-मधून`) into multi-syllable words containing conjuncts (`र्श्`, `च्या`, `ध्य`, `ल्या`) and long vowel signs (`ू`) that Qwen2.5 cuts into 1–2 byte pieces.

---

## 3. Highest Fragment Share in Marathi (`idx = 106`, Ratio = 4.92x, Fragment Share = 68.75%)

- **Marathi (`mar_Deva`)**: `प्लॉटिंग विश्लेषणाचा निकाल सार्वजनिक संकेत स्थळावर पोस्ट केला जाईल.`
- **English (`eng_Latn`)**: `The result of plotting analysis will be posted to a public website.`
- **Token counts**: Marathi = **64 tokens** (9 words) | English = **13 tokens** (12 words) | **Ratio = 4.92x**
- **English tokens (`convert_ids_to_tokens`)**:
  `['The', 'Ġresult', 'Ġof', 'Ġplotting', 'Ġanalysis', 'Ġwill', 'Ġbe', 'Ġposted', 'Ġto', 'Ġa', 'Ġpublic', 'Ġwebsite', '.']`
- **Marathi tokens (`convert_ids_to_tokens`)**:
  `['à¤ª', 'à¥įà¤', '²', 'à¥', 'ī', 'à¤Ł', 'à¤¿à¤', 'Ĥ', 'à¤Ĺ', 'Ġà¤', 'µ', 'à¤¿à¤', '¶', 'à¥įà¤', '²', 'à¥ĩà¤', '·', 'à¤£', 'à¤¾à¤', 'ļ', 'à¤¾', 'Ġà¤', '¨', 'à¤¿à¤', 'ķ', 'à¤¾à¤', '²', 'Ġà¤¸', 'à¤¾à¤', '°', 'à¥įà¤', 'µ', 'à¤ľ', 'à¤¨', 'à¤¿à¤', 'ķ', 'Ġà¤¸', 'à¤Ĥ', 'à¤ķ', 'à¥ĩà¤', '¤', 'Ġà¤¸', 'à¥įà¤', '¥', 'à¤', '³', 'à¤¾à¤', 'µ', 'à¤°', 'Ġà¤ª', 'à¥ĭ', 'à¤¸', 'à¥įà¤', 'Ł', 'Ġà¤ķ', 'à¥ĩà¤', '²', 'à¤¾', 'Ġà¤', 'ľ', 'à¤¾à¤', 'Ī', 'à¤²', '.']`
- **Breakdown**:
  - **English (13 tokens)**: 12 whole lexical words (`'The'`, `' result'`, ..., `' website'`) + `'.'`, **0 raw byte fragments**.
  - **Marathi (64 tokens)**: **0 whole Marathi words**, 20 valid single-character/punctuation pieces (`'प'`, `'ट'`, `'ण'`, `'ा'`, `' स'`, `'र'`, `'ज'`, `'न'`, `'ं'`, `'क'`, `' प'`, `'ो'`, `' क'`, `'ल'`, `'.'`), and **44 raw byte fragments (68.75%)**.
- **Comment**: This sentence has zero ASCII characters and heavy Devanagari conjuncts (`प्लॉ`, `श्ले`, `र्व`, `स्थ`, `स्ट`) plus rare/transliterated vowel marks (`ॉ`, `ळ`, `ई`), causing over two-thirds of tokens to be sub-character byte fragments. Notice how `प्लॉटिंग` (one English loanword, "plotting") takes **9 tokens** in Marathi versus **1 token** (`' plotting'`) in English.

---

## 4. Typical Native Prose (`idx = 113`, Ratio = 4.11x)

- **Marathi (`mar_Deva`)**: `हा रोग डुकरांमुळे होतो, जो नंतर डासांच्या माध्यमातून मनुष्यांपर्यंत पोहोचतो.`
- **English (`eng_Latn`)**: `The disease is carried by pigs, which then migrates to humans through mosquitos.`
- **Token counts**: Marathi = **74 tokens** (10 words) | English = **18 tokens** (13 words) | **Ratio = 4.11x**
- **English tokens (`convert_ids_to_tokens`)**:
  `['The', 'Ġdisease', 'Ġis', 'Ġcarried', 'Ġby', 'Ġpigs', ',', 'Ġwhich', 'Ġthen', 'Ġmigr', 'ates', 'Ġto', 'Ġhumans', 'Ġthrough', 'Ġmos', 'qu', 'itos', '.']`
- **Marathi tokens (`convert_ids_to_tokens`)**:
  `['ह', 'ा', 'Ġà¤', '°', 'à¥ĭ', 'à¤Ĺ', 'Ġà¤', '¡', 'à¥ģ', 'à¤ķ', 'à¤°', 'à¤¾à¤', 'Ĥ', 'à¤®', 'à¥ģ', 'à¤', '³', 'à¥ĩ', 'Ġà¤¹', 'à¥ĭ', 'à¤¤', 'à¥ĭ', ',', 'Ġà¤', 'ľ', 'à¥ĭ', 'Ġà¤', '¨', 'à¤Ĥ', 'à¤¤', 'à¤°', 'Ġà¤', '¡', 'à¤¾à¤', '¸', 'à¤¾à¤', 'Ĥ', 'à¤ļ', 'à¥įà¤', '¯', 'à¤¾', 'Ġà¤®', 'à¤¾à¤', '§', 'à¥įà¤', '¯', 'à¤®', 'à¤¾à¤', '¤', 'à¥', 'Ĥ', 'à¤¨', 'Ġà¤®', 'à¤¨', 'à¥ģ', 'à¤·', 'à¥įà¤', '¯', 'à¤¾à¤', 'Ĥ', 'à¤ª', 'à¤°', 'à¥įà¤', '¯', 'à¤Ĥ', 'à¤¤', 'Ġà¤ª', 'à¥ĭ', 'à¤¹', 'à¥ĭ', 'à¤ļ', 'à¤¤', 'à¥ĭ', '.']`
- **Breakdown**:
  - **English (18 tokens)**: 11 whole lexical words, 5 subword pieces (`'migr'`, `'ates'`, `' mos'`, `'qu'`, `'itos'`), 2 punctuation marks (`','`, `'.'`), **0 raw byte fragments**.
  - **Marathi (74 tokens)**: **0 whole Marathi words**, 40 valid single-character/punctuation pieces (`'ह'`, `'ा'`, `'ो'`, `'ग'`, `'ु'`, `'क'`, `'र'`, `'म'`, `'े'`, `' ह'`, `'त'`, `','`, `'ं'`, `' म'`, `'न'`, `'ष'`, `'प'`, `' प'`, `'च'`, `'.'`), and **34 raw byte fragments (45.9%)**.
- **Comment**: Even short, everyday Marathi function words like `हा` ("this") split into 2 single-character tokens (`'ह'`, `'ा'`), and simple verbs like `होतो` ("becomes") split into 4 character tokens (`' ह'`, `'ो'`, `'त'`, `'ो'`).

---

## 5. Mixed Script with English Acronym & Proper Nouns (`idx = 81`, Ratio = 4.55x)

- **Marathi (`mar_Deva`)**: `नॅशनल हरिकेन सेंटर (NHC) चे असे म्हणणे आहे की, या क्षणी जेरीचा जमिनीला कोणत्याही प्रकारचा धोका नाही.`
- **English (`eng_Latn`)**: `The National Hurricane Center (NHC) says that at this point Jerry poses no threat to land.`
- **Token counts**: Marathi = **91 tokens** (17 words) | English = **20 tokens** (16 words) | **Ratio = 4.55x**
- **English tokens (`convert_ids_to_tokens`)**:
  `['The', 'ĠNational', 'ĠHurricane', 'ĠCenter', 'Ġ(', 'N', 'HC', ')', 'Ġsays', 'Ġthat', 'Ġat', 'Ġthis', 'Ġpoint', 'ĠJerry', 'Ġposes', 'Ġno', 'Ġthreat', 'Ġto', 'Ġland', '.']`
- **Marathi tokens (`convert_ids_to_tokens`)**:
  `['à¤¨', 'à¥', 'ħ', 'à¤¶', 'à¤¨', 'à¤²', 'Ġà¤¹', 'à¤°', 'à¤¿à¤', 'ķ', 'à¥ĩà¤', '¨', 'Ġà¤¸', 'à¥ĩà¤', 'Ĥ', 'à¤Ł', 'à¤°', 'Ġ(', 'N', 'HC', ')', 'Ġà¤', 'ļ', 'à¥ĩ', 'Ġà¤', 'ħ', 'à¤¸', 'à¥ĩ', 'Ġà¤®', 'à¥įà¤', '¹', 'à¤£', 'à¤£', 'à¥ĩ', 'Ġà¤', 'Ĩ', 'à¤¹', 'à¥ĩ', 'Ġà¤ķ', 'à¥Ģ', ',', 'Ġà¤', '¯', 'à¤¾', 'Ġà¤ķ', 'à¥įà¤', '·', 'à¤£', 'à¥Ģ', 'Ġà¤', 'ľ', 'à¥ĩ', 'à¤°', 'à¥Ģ', 'à¤ļ', 'à¤¾', 'Ġà¤', 'ľ', 'à¤®', 'à¤¿à¤', '¨', 'à¥Ģ', 'à¤²', 'à¤¾', 'Ġà¤ķ', 'à¥ĭ', 'à¤£', 'à¤¤', 'à¥įà¤', '¯', 'à¤¾à¤', '¹', 'à¥Ģ', 'Ġà¤ª', 'à¥įà¤°', 'à¤ķ', 'à¤¾à¤', '°', 'à¤ļ', 'à¤¾', 'Ġà¤', '§', 'à¥ĭ', 'à¤ķ', 'à¤¾', 'Ġà¤', '¨', 'à¤¾à¤', '¹', 'à¥Ģ', '.']`
- **Breakdown**:
  - **English (20 tokens)**: 15 whole lexical words, 2 acronym pieces (`'N'`, `'HC'`), 3 punctuation tokens (`' ('`, `')'`, `'.'`), **0 raw byte fragments**.
  - **Marathi (91 tokens)**: **0 whole Marathi words**, 53 valid character/ASCII/punctuation pieces (including `' ('`, `'N'`, `'HC'`, `')'`, `','`, `'.'`, and one genuine 2-character Devanagari syllable piece `'्र'` in `प्रकारचा`), and **38 raw byte fragments (41.8%)**.
- **Comment**: The English acronym `(NHC)` takes the exact same 4 tokens in both languages, slightly lowering the fragment share (41.8% vs. Marathi's 57.4% average). Meanwhile, transliterated English names (`नॅशनल हरिकेन सेंटर`, 3 words) explode into **17 tokens** (versus 3 single-word tokens `' National'`, `' Hurricane'`, `' Center'` in English).
