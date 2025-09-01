## Speech & NLP Evaluation Metrics: CER, WER, BLEU, ROUGE Explained

**CER, WER, BLEU, ROUGE, Perplexity** – এই মেট্রিক্সগুলো মূলত **ন্যাচারাল ল্যাঙ্গুয়েজ প্রসেসিং (NLP)** এবং **স্পিচ রিকগনিশন** মডেলের পারফরম্যান্স পরিমাপ করতে ব্যবহৃত হয়। 

## ১. **CER (Character Error Rate) **

**CER** হলো একটি টেক্সট বা বাক্যে **ক্যারেক্টার-লেভেলে ভুলের হার**। এটি সাধারণত **OCR (Optical Character Recognition)** বা **ASR (Automatic Speech Recognition)** সিস্টেমের জন্য ব্যবহার করা হয়।

**সূত্র:**

```
CER = (Substitutions + Deletions + Insertions) / Total Characters
```

- `S`: ভুল অক্ষর
- `D`: বাদ পড়া অক্ষর
- `I`: অপরযোজনীয় অক্ষর
- `N`: মোট অক্ষর সংখ্যা

- **উদাহরণ:**
   - Ground Truth: "আমার"
   - Prediction: "আমাল"
   - CER: 1 substitution / 3 = **33.33%**

- **কখন ব্যবহার করব?**

  - টেক্সট বা স্পিচ রিকগনিশনে **ক্যারেক্টার-লেভেল একুরেসি** চেক করতে।

  - **বাংলা/চাইনিজের মতো** ভাষায় যেখানে **শব্দের বদলে অক্ষর গুরুত্বপূর্ণ**।

  - OCR (অক্ষর শনাক্তকরণ) বা **স্পেল চেকিং** টাস্কে।

------

## 2. WER (Word Error Rate)

- **WER** হলো **শব্দ-স্তরে ভুলের হার**। এটি **স্পিচ টেক্সট বা ট্রান্সক্রিপশন** মডেলের জন্য বেশি ব্যবহৃত হয়।

   **সূত্র**:

   ```
   WER = (S + D + I) / N  
   ```

   - `S` = Substitute (ভুল শব্দ)
   - `D` = Delete (শব্দ বাদ পড়েছে)
   - `I` = Insert (অপ্রয়োজনীয় শব্দ যোগ হয়েছে)
   - `N` = মোট শব্দ সংখ্যা


- **উদাহরণ:**

  - **Ground Truth**: "আমার নাম"

  - **Prediction**: "তোমার নাম"

  - **WER**: `(1 substitution) / 2 = 50%`

- **কখন ব্যবহার করব?**

  - *ASR (স্পিচ রিকগনিশন)** বা **ট্রান্সলেশন মডেল**-এর শব্দ-স্তরের ভুল পরিমাপ করতে।

  - **ইংরেজি/স্প্যানিশের মতো** ভাষায় যেখানে **শব্দ-স্তরে ভুল গুরুত্বপূর্ণ**।

  - ASR সিস্টেমের পারফরম্যান্স মূল্যায়নে।

------

### **গুরুত্বপূর্ণ প্রশ্নোত্তর**

**Q: CER নাকি WER বেশি গুরুত্বপূর্ণ?**

- **CER**: যদি **অক্ষর-লেভেল প্রিসিশন** গুরুত্বপূর্ণ হয় (যেমন: **বাংলা ASR**)।
- **WER**: যদি **শব্দ-লেভেল প্রিসিশন** গুরুত্বপূর্ণ হয় (যেমন: **ভয়েস অ্যাসিস্টেন্ট**)।

**Q: CER/WER কত হলে ভালো?**

- **CER**: < ১০% (সাধারণত ভালো), < ৫% (এক্সিলেন্ট)।
- **WER**: < ২০% (সাধারণত ভালো), < ১০% (এক্সিলেন্ট)।

**Q: CER/WER কীভাবে কমাবেন?**

- **ডেটা অগমেন্টেশন** (Speed Perturbation, Noise Addition)।
- **ল্যাঙ্গুয়েজ মডেল** (বাংলা LM যোগ করে)।
- **বেটার অ্যাকোস্টিক মডেল** (Wav2Vec 2.0, Whisper)।

------

### **পাইথনে CER/WER ক্যালকুলেশন**

```python
import jiwer  # pip install jiwer

ground_truth = "আমার নাম"
prediction = "তোমার নাম"

# CER
cer = jiwer.cer(ground_truth, prediction)
print("CER:", cer * 100, "%")

# WER
wer = jiwer.wer(ground_truth, prediction)
print("WER:", wer * 100, "%")
```

**আউটপুট**:

```
CER: 25.0 %  
WER: 50.0 %
```

------

### **সারসংক্ষেপ**

- **CER**: অক্ষর-লেভেল ভুল (বাংলা/OCR-এ কাজে লাগে)।
- **WER**: শব্দ-লেভেল ভুল (ইংরেজি ASR-এ কাজে লাগে)।
- **বাংলা ASR**-এ **CER বেশি ব্যবহৃত**, কারণ বাংলা **মর্ফোলজিক্যালি রিচ** (একটি শব্দে অনেক অক্ষর)।

---

## 3. **BLEU (Bilingual Evaluation Understudy)**

### ✅ মূল ধারণা:

BLEU মূলত একটি *n-gram precision-based* metric। এটা মেশিন-জনিত output (যেমন ASR বা MT এর ফলাফল) কে একটি human reference এর সঙ্গে তুলনা করে।

### ✅ গণনার ধাপ:

- n-gram match (1-gram, 2-gram, …)
- Brevity Penalty (output ছোট হলে penalize করে)

### ✅ সূত্র:

![image-20250723170907805](/home/nsl34/.config/Typora/typora-user-images/image-20250723170907805.png)

- যেখানে:

  - **BP (Brevity Penalty)**: যদি প্রেডিকশন রেফারেন্স থেকে ছোট হয়, তাহলে স্কোর কমে যায়।
  - pn*p**n*: n-gram প্রিসিশন (১-গ্রাম, ২-গ্রাম,... ইত্যাদি)।
  - **উদাহরণ**:
    - **রেফারেন্স**: "আমি বাংলায় গান গাই"
    - **প্রেডিকশন**: "আমি বাংলা গান গাই"
    - **BLEU** (২-গ্রাম): ~০.৮৫ (যত বেশি, তত ভালো)

  **কখন ব্যবহার করব?**

  - **মেশিন ট্রান্সলেশন (Google Translate, ChatGPT)** বা **টেক্সট জেনারেশন** মডেলের একুরেসি বুঝতে।

------

### 🎧 BLEU in ASR:

- **ASR hypotheses vs Reference transcription**
- Limited usage কারণ ASR output সম্পূর্ণ একই structure এ না-ও হতে পারে।

📌 **দুর্বলতা:**
 ASR output-এ একই শব্দ একটু অন্যভাবে বললেও BLEU penalize করে, যেটা **semantic meaning** ধরে না।

------

### 🗣️ BLEU in TTS (ব্যতিক্রমভাবে):

TTS-এ BLEU মূলত **Text-to-Speech-to-Text** round-trip evaluation-এ ব্যবহৃত হয়:

- Text → Speech (TTS)
- Speech → Text (ASR)
- তারপর Compare original text vs ASR-generated text → Apply BLEU

📌 TTS → ASR → BLEU
 এটা ব্যবহার হয় model এর **intelligibility ও naturalness** বোঝার জন্য।

### BLEU এর Limitations ও Improvements

- **Brevity Penalty:** খুব ছোট বা সংক্ষিপ্ত output কে punish করে।
- **N-gram Matching:** শুধু surface form দেখে, meaning বুঝে না।
- **Recent improvements:** METEOR, CIDEr, BERTScore — এগুলো semantic similarity দেখার জন্য।

------

## 4. **ROUGE (Recall-Oriented Understudy for Gisting Evaluation)**

### ✅ মূল ব্যবহার:

মূলত **summarization বা generative task **(**ডকুমেন্ট জেনারেশন** মডেলের পারফরম্যান্স মাপে) এ ব্যবহৃত হয়। এটি **রিকল-ভিত্তিক**, অর্থাৎ **রেফারেন্স টেক্সটের কতটা কভার করা হলো** সেটা দেখে।

**প্রধান ধরন**:

- **ROUGE-N**: n-gram মিল (যেমন: ROUGE-1, ROUGE-2)
- **ROUGE-L**: Longest Common Subsequence (LCS)
- **উদাহরণ**:
  - **রেফারেন্স**: "বাংলাদেশ একটি সুন্দর দেশ"
  - **প্রেডিকশন**: "বাংলাদেশ সুন্দর"
  - **ROUGE-1 (Recall)** = মিলে যাওয়া শব্দরেফারেন্সের শব্দ=24=0.5রেফারেন্সের শব্দমিলে যাওয়া শব্দ=42=0.5

**কখন ব্যবহার করব?**

- **সামারাইজেশন মডেল (যেমন: ChatGPT, BART)** বা **নিউজ হেডলাইন জেনারেশন**-এ।

------

### 🎧 ROUGE in ASR:

- তেমন বেশি ব্যবহৃত হয় না কারণ ASR usually precision-focused।
- তবে ROUGE useful যদি **keyword বা idea recall** measure করতে হয়।

------

### 🗣️ ROUGE in TTS:

TTS-এ ব্যবহার হয় না সরাসরি, তবে **indirect evaluation** এর ক্ষেত্রে helpful হতে পারে (e.g., TTS → ASR → Compare ROUGE)

------

## 5. **Perplexity (PP)**

### ✅ মূল উদ্দেশ্য:

**Perplexity** হলো **ল্যাঙ্গুয়েজ মডেলের (যেমন: GPT, BERT)** দক্ষতা পরিমাপের মেট্রিক। Language model কতটা confident, সেটা পরিমাপ করে। Perplexity কম মানে model ভালোভাবে ভবিষ্যদ্বাণী করতে পারছে।

![image-20250723171249349](/home/nsl34/.config/Typora/typora-user-images/image-20250723171249349.png)

- **উদাহরণ**:

  - একটি মডেল যদি **পরবর্তী শব্দ** ভবিষ্যদ্বাণী করতে **অল্প অনিশ্চয়তা** দেখায়, তাহলে এর পারপ্লেক্সিটি **কম** (যেমন: ২০)

  - খারাপ মডেলের পারপ্লেক্সিটি **বেশি** (যেমন: ১০০+)

- **কখন ব্যবহার করব?**
  - **ল্যাঙ্গুয়েজ মডেল (GPT, BERT, T5)**-এর **প্রেডিকশন একুরেসি** বুঝতে।

---

### 🎧 Perplexity in ASR:

- **LM scoring in ASR decoding**
- ASR-এর **beam search** এ কোন hypothesized output রাখব— সেটা নির্ধারণে language model এর perplexity কাজ করে।

📌 **Lower Perplexity → Better LM → Better Transcription**

------

### 🗣️ Perplexity in TTS:

TTS-এর Text frontend (prosody modeling, linguistic features) evaluate করতে কিছু ক্ষেত্রে LM perplexity ব্যবহার হতে পারে।

**উদাহরণ: **কতটা natural বা grammatical একটা sentence— সেটা মাপতে।

### Perplexity deeper understanding

- Perplexity = exponent of cross-entropy
- Low perplexity means model predicts test set better
- ইন্টারভিউতে “Why Perplexity is exponent of cross-entropy?” এর মতো প্রশ্ন আসতে পারে।

### **Perplexity কেন Cross-Entropy-র এক্সপোনেন্ট?** 

Perplexity-কে **Cross-Entropy-র এক্সপোনেন্ট** হিসেবে ডিফাইন করা হয়, কারণ এটি **মডেলের কনফিউশন (অনিশ্চয়তা)** কে একটি **সহজে বোঝার স্কেলে** প্রকাশ করে।

### ক্রস-এনট্রপি কী :  ক্রস-এনট্রপি হলো একটি লস ফাংশন যা বলে, "মডেল কতটা ভুল প্রেডিক্ট করছে?"

### **Q: পারপ্লেক্সিটি 1.0 হলে কী হয়?**

পারপ্লেক্সিটি=1.0 মানে **মডেল ১০০% সঠিক** (ক্রস-এনট্রপি=0)। এটি শুধু তখনই সম্ভব যখন মডেল **নিখুঁতভাবে** শব্দ প্রেডিক্ট করে।

✅ **কম পারপ্লেক্সিটি → ভালো মডেল** (কম কনফিউশন)।

### **Q: পারপ্লেক্সিটি 100 হলে কী বুঝব?**

এটি **খুব খারাপ** মডেল। মানে, মডেল **প্রতিটি শব্দের জন্য ~১০০টি সমান সম্ভাব্য অপশন**-এ কনফিউজড ছিল (যেমন: র্যান্ডম গেসিং)।

------

### **সারসংক্ষেপ (Summary)**:

| **মেট্রিক**     | **ব্যবহার**                    | **যেখানে কাজে লাগে**      |
| :------------- | :---------------------------- | :------------------------ |
| **CER**        | ক্যারেক্টার-লেভেল ভুল পরিমাপ     | OCR, ASR (স্পিচ টু টেক্সট)   |
| **WER**        | শব্দ-লেভেল ভুল পরিমাপ           | ASR, ট্রান্সক্রিপশন          |
| **BLEU**       | মেশিন ট্রান্সলেশনের গুণমান       | Google Translate, DeepL   |
| **ROUGE**      | টেক্সট সামারাইজেশন বা জেনারেশন | ChatGPT, সামারাইজেশন মডেল |
| **Perplexity** | ল্যাঙ্গুয়েজ মডেলের দক্ষতা         | GPT, BERT, Llama          |

এই মেট্রিক্সগুলো **NLP রিসার্চ, AI মডেল ইভ্যালুয়েশন** এবং **ইন্ডাস্ট্রি অ্যাপ্লিকেশন**-এ অত্যন্ত গুরুত্বপূর্ণ!

------

## 6. **Precision**, Recall, F1 Score

**Precision, Recall, F1 Score** – এই মেট্রিক্সগুলো মূলত **Classification Model**-এর পারফরম্যান্স মাপার জন্য ব্যবহৃত হয়, বিশেষ করে যখন **Class Imbalance** (অসম শ্রেণী বণ্টন) থাকে। 

| Metric    | Formula             | Use Case          |
| --------- | ------------------- | ----------------- |
| Precision | TP / (TP + FP)      | Spam Filter       |
| Recall    | TP / (TP + FN)      | Medical Diagnosis |
| F1 Score  | 2 * P * R / (P + R) | Balanced eval     |

### ১. **Precision (প্রিসিশন / নির্ভুলতা)**

**Precision** হলো **সঠিকভাবে শনাক্ত করা Positive Prediction**-এর অনুপাত।

- **উদাহরণ**: যদি একটি মডেল **১০০টি** ইমেইলের মধ্যে **২০টি**-কে স্প্যাম বলে চিহ্নিত করে, কিন্তু এর মধ্যে **১৫টি** সত্যিই স্প্যাম এবং **৫টি** স্প্যাম নয়, 

  তাহলে **Precision** = 15 / (15+5)  = 0.75 বা **75%**।

- **মানে**: মডেল যেগুলোকে **স্প্যাম** বলেছে, তার **৭৫%** সত্যিই স্প্যাম।

------

### ২. **Recall (রিকল / সম্প্রাপ্তি)**

**Recall** হলো **মোট সত্যিকারের Positive**-এর কতটা সঠিকভাবে শনাক্ত করা হয়েছে।

- **উদাহরণ**: যদি ডেটাসেটে **মোট ৩০টি** স্প্যাম ইমেইল থাকে এবং মডেল **১৫টি**-কেই শুধু শনাক্ত করে, 

  তাহলে **Recall** = 15 / (15+15)  = 0.50 বা **50%**।

- **মানে**: মডেল **অর্ধেক স্প্যামই মিস** করেছে।

------

### ৩. **F1 Score**

**F1 Score** হলো **Precision** এবং **Recall**-এর **Harmonic Mean** (সামঞ্জস্যপূর্ণ গড়)। এটি একটি ভারসাম্যপূর্ণ মেট্রিক যখন Precision ও Recall উভয়ই গুরুত্বপূর্ণ।

- **উদাহরণ**: যদি Precision = **0.75** এবং Recall = **0.50**, 

  তাহলে **F1 Score** = 2× (0.75×0.50) / (0.75+0.50)   = 0.60 বা **60%**।

- **মানে**: Precision ও Recall-এর **সামগ্রিক ভারসাম্য** দেখায়।

### **কোন মেট্রিক কখন গুরুত্বপূর্ণ?**

- **Precision** গুরুত্বপূর্ণ যখন **False Positive (FP)** এড়ানো জরুরি।
  *উদাহরণ*: **স্প্যাম ডিটেকশনে** যেখানে ভালো ইমেইলকে স্প্যাম বলা ক্ষতিকর।
- **Recall** গুরুত্বপূর্ণ যখন **False Negative (FN)** কমাতে চাই।
  *উদাহরণ*: **ক্যান্সার ডায়াগনোসিসে** যেখানে রোগীকে সুস্থ বলা বিপজ্জনক।
- **F1 Score** গুরুত্বপূর্ণ যখন **Class Imbalance** থাকে এবং Precision ও Recall উভয়ই বিবেচনা করতে হয়।

------

### **সরল বাংলায় সারাংশ**:

- **Precision**: "যেগুলোকে পজিটিভ বলেছি, তার কতটা সত্যিই পজিটিভ?"
- **Recall**: "যতগুলো পজিটিভ আছে, তার কতটা শনাক্ত করতে পেরেছি?"
- **F1 Score**: Precision ও Recall-এর সমন্বিত স্কোর।

------

## Precision, Recall, F1 এর Macro, Micro এবং Weighted Average

**Precision, Recall, এবং F1 Score** ক্লাসিফিকেশন মডেলের পারফরম্যান্স মূল্যায়নের জন্য ব্যবহৃত হয়। কিন্তু **মাল্টি-ক্লাস প্রোব্লেমে (Multi-class Classification)** এই মেট্রিক্সগুলোকে **Macro, Micro, এবং Weighted** ভাবে ক্যালকুলেট করা যায়। 

- **Macro:** Class গুলোর average (class imbalance-ignore)
- **Micro:** Overall metrics (class imbalance consider)
- **Weighted:** Class size অনুযায়ী weighted average

## **a. Macro Average (ম্যাক্রো এভারেজ)**

### **বৈশিষ্ট্য:**

- প্রতিটি ক্লাসকে **সমান গুরুত্ব** দেওয়া হয় (ক্লাস ইমব্যালান্সকে **ইগনোর** করে)।
- প্রতিটি ক্লাসের Precision/Recall/F1 আলাদাভাবে ক্যালকুলেট করে তার **সাধারণ গড় (Average)** নেওয়া হয়।

### **ফর্মুলা (Precision এর জন্য):**

Macro Precision=PrecisionClass 1+PrecisionClass 2+⋯+PrecisionClass NNMacro Precision=*N*PrecisionClass 1+PrecisionClass 2+⋯+PrecisionClass N

### **কখন ব্যবহার করব?**

- যখন **সব ক্লাস সমান গুরুত্বপূর্ণ**, যেমন: **সিমেট্রিক ডেটাসেট** (যেখানে প্রতিটি ক্লাসের ডেটা প্রায় সমান)।
- **ইউস কেস**: ইমোশন ডিটেকশন (Happy, Sad, Angry ক্লাসগুলোর গুরুত্ব সমান)।

### **সীমাবদ্ধতা:**

- **ক্লাস ইমব্যালান্স থাকলে ভুল রিপোর্ট দিতে পারে** (যেমন: ৯৫% ক্লাস ০, ৫% ক্লাস ১)।

------

## **b. Micro Average (মাইক্রো এভারেজ)**

### **বৈশিষ্ট্য:**

- **সব ক্লাসকে একসাথে মিলিয়ে** Overall Precision/Recall/F1 ক্যালকুলেট করে।
- **ক্লাস ইমব্যালান্সকে কনসিডার করে** (বড় ক্লাস বেশি প্রভাবিত করে)।

### **ফর্মুলা (Precision এর জন্য):**

Micro Precision=∑True Positives (TP)∑True Positives (TP)+∑False Positives (FP)Micro Precision=∑True Positives (TP)+∑False Positives (FP)∑True Positives (TP)

### **কখন ব্যবহার করব?**

- যখন **সব ক্লাসকে একসাথে বিবেচনা** করতে চাই, যেমন: **স্প্যাম vs নন-স্প্যাম** (যেখানে FP/FN সমানভাবে গুরুত্বপূর্ণ)।
- **ইউস কেস**: মাল্টি-ক্লাস প্রোব্লেমে যেখানে **সব ক্লাসের ভুল সমানভাবে খারাপ**।

### **সীমাবদ্ধতা:**

- **ছোট ক্লাসের পারফরম্যান্স লুকিয়ে যায়** (বড় ক্লাস ডোমিনেট করে)।

------

## **c. Weighted Average (ওয়েটেড এভারেজ)**

### **বৈশিষ্ট্য:**

- প্রতিটি ক্লাসের Precision/Recall/F1 কে **সেই ক্লাসের ডেটা সংখ্যা (Support) দিয়ে ওজন** দেওয়া হয়।
- **ক্লাস ইমব্যালান্সকে ম্যানেজ করে** (বেশি ডেটা থাকলে বেশি প্রভাব)।

### **ফর্মুলা (Precision এর জন্য):**

Weighted Precision=∑(PrecisionClass i×SupportClass iTotal Samples)Weighted Precision=∑(PrecisionClass i×Total SamplesSupportClass i)

### **কখন ব্যবহার করব?**

- যখন **ক্লাস ইমব্যালান্স আছে** এবং **বড় ক্লাস বেশি গুরুত্বপূর্ণ**, যেমন: **ফ্রাড ডিটেকশন** (যেখানে ৯৫% নন-ফ্রাড, ৫% ফ্রাড)।
- **ইউস কেস**: মেডিকেল ডায়াগনোসিস (রেয়ার ক্লাসের চেয়ে কমন ক্লাস বেশি গুরুত্বপূর্ণ)।

### **সীমাবদ্ধতা:**

- **ছোট ক্লাসের পারফরম্যান্স কম প্রভাব ফেলে**।

------

## **📊 তুলনামূলক সারাংশ (Macro vs Micro vs Weighted)**

| **মেট্রিক**   | **গুরুত্ব**           | **ক্লাস ইমব্যালান্স** | **ইউস কেস**                   |
| :----------- | :----------------- | :----------------- | :---------------------------- |
| **Macro**    | সব ক্লাস সমান       | ইগনোর করে          | ইমোশন ডিটেকশন, বালান্সড ডেটা   |
| **Micro**    | Overall পারফরম্যান্স | কনসিডার করে        | স্প্যাম vs নন-স্প্যাম             |
| **Weighted** | ক্লাস সাইজ অনুযায়ী   | কনসিডার করে        | ফ্রাড ডিটেকশন, ইমব্যালান্সড ডেটা |

## Q&A Section

### **১. Precision vs Recall – পার্থক্য কী?**

- **Precision**:
  - "মডেল যেগুলোকে **পজিটিভ** বলেছে, তার কতটা **সত্যিই পজিটিভ**?"
  - **ফোকাস**: False Positive (FP) কমাতে চায়।
  - **যেখানে গুরুত্বপূর্ণ**: স্প্যাম ডিটেকশন, ফ্রড ডিটেকশন।
- **Recall**:
  - "**অসুস্থ রোগী/স্প্যাম**-এর মধ্যে **কতটা শনাক্ত** করতে পেরেছে?"
  - **ফোকাস**: False Negative (FN) কমাতে চায়।
  - **যেখানে গুরুত্বপূর্ণ**: ক্যান্সার ডায়াগনোসিস, মিসিং কেস এনালাইসিস।

✅ **ইন্টারভিউ টিপ**:

> *"Precision হলো 'আমি যা বলছি, তা কতটা সঠিক?' আর Recall হলো 'যেগুলো সত্যি, তা কতটা ধরতে পেরেছি?'"*

------

### **Q. F1 Score কেন ব্যবহার করব?**

Precision ও Recall-এর **সামঞ্জস্য** বোঝার জন্য।

**যেখানে কাজে লাগে**:

- ক্লাস ইমব্যালান্স ডেটাতে (যেমন: ৯৫% নেগেটিভ, ৫% পজিটিভ)।
- Example: **ক্রেডিট কার্ড ফ্রাড** ডিটেকশনে (ফ্রাড খুব কম, কিন্তু গুরুত্বপূর্ণ)।

### **Q: Macro vs Weighted কোনটা বেটার?**

_"ডিপেন্ডস on প্রোব্লেম!

- যদি সব ক্লাস সমান গুরুত্বপূর্ণ হয় → **Macro** (যেমন: ইমোশন ক্লাসিফিকেশন)।

- যদি বড় ক্লাস বেশি গুরুত্বপূর্ণ হয় → **Weighted** (যেমন: ফ্রাড ডিটেকশন)।"_

### **Q: Micro Precision কখন ব্যবহার করব?**

*"যখন FP/FN সব ক্লাসে সমানভাবে খারাপ, যেমন: **মাল্টি-লেবেল টেক্সট ক্লাসিফিকেশন**।"*

------

### **৩. CER vs WER – পার্থক্য কী?**

| **মেট্রিক** | **লেভেল**        | **ব্যবহার**                   |
| :--------- | :--------------- | :--------------------------- |
| **CER**    | Character (অক্ষর) | OCR, Handwriting Recognition |
| **WER**    | Word (শব্দ)       | Speech-to-Text (ASR)         |

✅ **ইন্টারভিউ টিপ**:

> *"CER ক্যারেক্টার ভুল গণনা করে, WER পুরো শব্দের ভুল দেখে।"*

------

### **৪. BLEU vs ROUGE – পার্থক্য কী?**

| **মেট্রিক** | **ফোকাস**                | **ব্যবহার**                                |
| :--------- | :----------------------- | :---------------------------------------- |
| **BLEU**   | Precision (n-gram মিল)   | মেশিন ট্রান্সলেশন (যেমন: Google Translate)  |
| **ROUGE**  | Recall (রেফারেন্স কভারেজ) | টেক্সট সামারাইজেশন (যেমন: ChatGPT সংক্ষেপণ) |

✅ **ইন্টারভিউ টিপ**:

> *"BLEU জিজ্ঞাসা করে 'তোমার আউটপুট কতটা রেফারেন্সের মতো?' আর ROUGE জিজ্ঞাসা করে 'রেফারেন্সের কতটা তুমি কভার করলে?'"*

------

### **৫. Perplexity কী? কম/বেশি মানে কী?**

- **ডেফিনিশন**: ল্যাঙ্গুয়েজ মডেলের **প্রেডিকশন অনিশ্চয়তা**।
- **ইন্টারপ্রিটেশন**:
  - **কম পারপ্লেক্সিটি (যেমন: ২০)** → মডেল **নিশ্চিত**।
  - **বেশি পারপ্লেক্সিটি (যেমন: ১০০+)** → মডেল **কনফিউজড**।
- **যেখানে ব্যবহার**: GPT, BERT, Llama মডেলের এভালুয়েশন।

**Q1:** WER এবং CER এর মধ্যে পার্থক্য কী?
 **A:** WER শব্দ ভিত্তিক, আর CER অক্ষর ভিত্তিক। CER ছোট অক্ষরের ভুল ধরার জন্য ভালো, WER শব্দভিত্তিক ভুল ধরার জন্য।

**Q2:** BLEU স্কোর কি সবসময় ভালো মানে হয়?
 **A:** না, BLEU শুধুমাত্র শব্দগত মিল মাপে, সেমান্টিক মিল না। তাই ভালো BLEU না থাকলেও আর্দশ মান থাকতে পারে।

**Q3:** Perplexity কীভাবে interpret করবেন?
 **A:** Perplexity যত কম, মডেল তত ভালো কারণ সে prediction এ কম confused।

**Q4:** Precision ও Recall এর মধ্যে trade-off কেন হয়?
 **A:** Precision বাড়াতে গেলে strict filter লাগে, যা Recall কমাতে পারে। Recall বাড়াতে গেলে বেশি catch করতে হয়, FP বাড়ে তাই Precision কমে।

**Q5:** F1 Score কেন ব্যবহার করা হয়?
 **A:** Precision ও Recall দুটোই গুরুত্বপূর্ণ হলে, F1 Score দিয়ে ব্যালেন্সড পারফরম্যান্স দেখা হয়।

------

## Scenario Based Questions with Model Answers

**ইন্টারভিউয়ার**: *"আপনি একটি **স্প্যাম ডিটেকশন মডেল** বানিয়েছেন। Precision 90%, Recall 60%। কী সমস্যা হতে পারে?"*

> _"মডেলটি **False Positive (FP)** কমাচ্ছে (Precision উচ্চ), কিন্তু **অনেক স্প্যাম মিস** করছে (Recall কম)। সম্ভাব্য কারণ:
>
> - **ক্লাস ইমব্যালান্স** (স্প্যাম খুব কম)।
> - **থ্রেশহোল্ড** বেশি স্ট্রিক্ট।
>   **সলিউশন**: Recall বাড়াতে **থ্রেশহোল্ড কমাবো**, বা **ডেটা অগমেন্টেশন** করব।"_

------

**ইন্টারভিউয়ার**: *"ASR মডেলের WER 25%। এটা ভালো নাকি খারাপ?"*

> _"ডিপেন্ডস on **অ্যাপ্লিকেশন**:
>
> - **ভয়েস অ্যাসিস্ট্যান্ট (Google Assistant)**: 25% **খারাপ** (ব্যবহারকারী রাগ করবে!)।
> - **মেডিকেল ট্রান্সক্রিপশন**: 25% **অগ্রহণযোগ্য** (জীবন-মরণ বিষয়)।
>   **ইম্প্রুভমেন্ট**: ডেটা বাড়ানো, Acoustic Model ফাইন-টিউন করা।"_

**Scenario 1:** ASR মডেলের accuracy মাপতে WER বেশি নাকি CER?
 **Answer:** WER বেশি ব্যবহৃত কারণ ASR এ শব্দের গুরুত্ব বেশি। তবে বাংলা OCR বা ভাঙা শব্দ হলে CER দরকার হতে পারে।

**Scenario 2:** Machine Translation মডেলের output এর quality judge করতে কোন metrics ব্যবহার করবেন?
 **Answer:** BLEU ও ROUGE metrics ব্যবহার করতে পারেন। BLEU শব্দগত মিল দেখে, ROUGE recall গুরুত্ব দেয়।

**Scenario 3:** Spam email detection এ যদি Precision বেশি আর Recall কম হয়, এর মানে কী?
 **Answer:** মডেল খুব সতর্ক, কম ভুল positive দেয় (spam), কিন্তু অনেক spam মিস করছে।

**Scenario 4:** যদি আপনার model এর Perplexity অনেক বেশি হয়, আপনি কী করবেন?
 **Answer:** Model কে আরও train করব, ডেটাসেট বাড়াব, বা better architecture ও hyperparameter tuning করব।

------

## Mock Interview Questions & Answers

**1. WER কেন ASR এ গুরুত্বপূর্ণ?**
WER (Word Error Rate) ASR সিস্টেমের পারফরম্যান্স মাপার সবচেয়ে জনপ্রিয় মেট্রিক কারণ এটি পুরো শব্দের ভিত্তিতে ভুল ধরতে পারে — যেমন শব্দের ভুল, বাদ পড়া বা অতিরিক্ত শব্দ যোগ হওয়া। ASR-এর কাজ হলো স্পিচ থেকে সঠিক শব্দ বের করা, তাই শব্দভিত্তিক মেট্রিক সবচেয়ে প্রাসঙ্গিক।

------

**2. BLEU এবং ROUGE metrics এর পার্থক্য বলুন।**
BLEU মূলত মেশিন ট্রান্সলেশনে ব্যবহৃত হয়, যা candidate ও reference sentence এর **precision-based n-gram matching** করে। আর ROUGE মূলত summarization এর জন্য, যা **recall-based n-gram matching** করে। BLEU দেখে মডেল output এ কতটা মিল আছে, আর ROUGE দেখে reference এর কতটা অংশ মডেল ধরতে পেরেছে।

------

**3. Precision ও Recall কখন বেশি গুরুত্বপূর্ণ?**

- Precision বেশি গুরুত্বপূর্ণ যখন false positive কমানো প্রয়োজন, যেমন স্প্যাম ফিল্টারিং বা মেডিক্যাল টেস্ট (যেখানে ভুল positive মারাত্মক)।
- Recall বেশি গুরুত্বপূর্ণ যখন false negative কমানো প্রয়োজন, যেমন রোগ শনাক্তকরণ বা ফায়ার এলার্ম সিস্টেম।

------

**4. F1 Score কিভাবে ব্যালেন্স তৈরি করে?**
F1 Score হলো Precision ও Recall এর হারমোনিক মীন, যা দুটোর মধ্যকার trade-off ব্যালেন্স করে। অর্থাৎ যদি Precision বেশি কিন্তু Recall কম হয় বা উল্টো হয়, F1 Score সেই দুইয়ের মধ্যে সামঞ্জস্যপূর্ণ মান দেয়।

------

**5. Perplexity কমানোর জন্য আপনি কি করবেন?**
 Perplexity কমাতে ভালো কোয়ালিটির ডেটাসেট ব্যবহার করব, মডেল আর্কিটেকচার উন্নত করব, যথাযথ hyperparameter tuning করব, এবং প্রয়োজনে বেশি training করব যাতে মডেল ভাষার distribution ভালোভাবে শিখতে পারে।

------

**6. CER কখন WER এর চেয়ে ভালো?**
CER ভালো হয় যখন ছোট অক্ষর ভিত্তিক ভুল ধরতে হয় বা শব্দ ঠিকঠাক না থাকার কারণে WER ব্যবহার কঠিন হয়, যেমন OCR, বিশেষ করে বাংলা বা চাইনিজের মত ভাষায় যেখানে শব্দ বিভাজন কঠিন।

------

**7. একটি example দিন যখন BLEU স্কোর misleading হতে পারে।**
যদি মডেল output আর reference শব্দগতভাবে মিল না থাকলেও অর্থগত মিল থাকে, BLEU স্কোর কম হবে। যেমন:
 Reference: "He is a good boy."
 Candidate: "He is a nice child."
 দুটি বাক্যের অর্থ কাছাকাছি হলেও BLEU কম হবে কারণ শব্দ মিল কম।

------

**8. How does ROUGE-L differ from ROUGE-N?**
ROUGE-N নির্দিষ্ট n-gram (যেমন unigram, bigram) overlap দেখে, কিন্তু ROUGE-L **Longest Common Subsequence (LCS)** ব্যবহার করে, যা বাক্যের শব্দের ক্রম বজায় রেখে মিল ধরে। তাই ROUGE-L বাক্যের সিমিলারিটি আরও সঠিকভাবে বুঝতে সাহায্য করে।

------

**9. In classification, how would you handle imbalanced data using these metrics?**
 Imbalanced data হলে accuracy misleading হতে পারে। তাই Precision, Recall ও F1 Score বেশি গুরুত্বপূর্ণ। এছাড়া class-wise metrics (macro/micro averaged F1) ও confusion matrix বিশ্লেষণ দরকার। প্রয়োজনে SMOTE, class weighting বা balanced batch ব্যবহার করা হয়।

------

**10. কিভাবে আপনি ASR মডেল evaluation করবেন?**
সাধারণত WER দিয়ে evaluation করব। সাথে CER ও sentence error rate (SER) ব্যবহার করতে পারি। প্রয়োজনে manual qualitative review করব, noise level অনুযায়ী performance চেক করব, এবং বিভিন্ন স্পিকার বা environment এ টেস্ট করব।

------

------

## ৬. Real-world scenarios & trade-offs

- Example: Spam detection, medical diagnosis ইত্যাদি ক্ষেত্রে Precision vs Recall balance রাখা।
- Evaluation metrics ছাড়াও user experience, latency ও computational cost বিবেচনা করা।

------

## ৭. Metrics Calculations & Implementations

- কিভাবে Python এ CER, WER, BLEU, Precision ইত্যাদি হিসেব করবেন।
- কোন লাইব্রেরি (e.g. jiwer for WER, nltk/ sacrebleu for BLEU) ব্যবহার হয়।

------

## ৮. Metrics interpretation & debugging

- কখন metrics খারাপ হলে মডেল কি ধরনের ভুল করছে?
- মেট্রিক্স থেকে মডেল improvement ideas বের করা।

------

## মক ইন্টারভিউ প্রশ্ন-উত্তর (Mock Interview Q&A)

------

### Q2: CER এর সাথে WER এর পার্থক্য কী? কখন CER ব্যবহার করবেন?

CER Character Error Rate, যা অক্ষর ভিত্তিক ভুল গণনা করে। WER শব্দ ভিত্তিক।
 CER বেশি উপযোগী যখন শব্দ বিভাজন কঠিন হয়, যেমন বাংলা OCR বা ASR যেখানে শব্দ boundary অস্পষ্ট।

------

### Q3: BLEU স্কোর কী? এটি কীভাবে কাজ করে?

BLEU হলো একটি automatic evaluation metric, যা মডেলের output ও reference sentence এর n-gram মিল দেখে। BLEU precision ভিত্তিক, অর্থাৎ মডেল কতটা সঠিক শব্দ ব্যবহার করেছে তা মাপে। কম ক্ষুদ্র বাক্যের জন্য brevity penalty দেয়।

------

### Q4: ROUGE এবং BLEU এর মধ্যে প্রধান পার্থক্য কী?

BLEU precision ও শব্দগত মিল দেখে, ROUGE recall ভিত্তিক এবং মূলত summarization এর জন্য ব্যবহৃত হয়। ROUGE-L longest common subsequence এর ওপর ভিত্তি করে কাজ করে।

------

### Q5: Precision এবং Recall এর মধ্যে trade-off এর উদাহরণ দিন।

স্প্যাম ইমেইল ফিল্টারে বেশি Precision মানে কম ভুল স্প্যাম রিপোর্ট হবে কিন্তু কিছু স্প্যাম মিস হতে পারে (কম Recall)। বেশি Recall মানে অনেক স্প্যাম ধরবে কিন্তু ভুল ইমেইল স্প্যাম হতে পারে (কম Precision)।

------

### Q6: F1 Score কেন ব্যবহার করা হয়?

F1 Score Precision ও Recall এর হারমোনিক mean, যা দুইটির মধ্যে ব্যালান্স বজায় রাখে। যখন দুটোই গুরুত্বপূর্ণ এবং trade-off থাকে তখন F1 ভালো মান দেয়।

------

### Q7: Perplexity কী এবং language model এ এর গুরুত্ব কী?

Perplexity হলো language model এর prediction uncertainty measure। কম Perplexity মানে মডেল test data ভালো পূর্বাভাস দিচ্ছে। এটা cross-entropy এর exponent।

------

### Q8: যদি একটি ASR মডেলের WER অনেক বেশি হয়, আপনি কী করবেন?

ডেটাসেটের গুণগত মান পরীক্ষা করব, noise level কমাব, acoustic model ও language model উন্নত করব, আরও ডেটা যোগ করব এবং hyperparameter tuning করব।

------

### Q9: BLEU স্কোর ভাল হলেও মডেল output খারাপ হতে পারে কেন?

BLEU শুধু শব্দগত মিল দেখে, তাই অর্থগত বা context মিল না থাকলেও শব্দগুলো যদি মিলে তবে স্কোর ভালো আসতে পারে। সুতরাং semantic mismatch থাকলে BLEU প্রতিফলিত করতে পারে না।

------

### Q10: Multi-class classification এ Precision, Recall, F1 কিভাবে অ্যাপ্লাই করবেন?

ম্যাক্রো, মাইক্রো এবং weighted average হিসেব করতে হবে যাতে imbalance বা বিভিন্ন class এর অবদান বুঝতে পারি। মডেল পারফরম্যান্স ক্লাস অনুযায়ী বিশ্লেষণ করা জরুরি।

------

### Q11: CER এবং WER কিভাবে real-world ASR evaluation এ complementary হতে পারে?

WER শব্দভিত্তিক ভুল ধরলেও, CER অক্ষরভিত্তিক ছোট ভুল ধরতে পারে। তাই শব্দ boundary অস্পষ্ট বা শব্দে ভিন্নতা বেশি এমন ভাষায় CER সাহায্য করে।

------

### Q12: ROUGE-L কেন Summarization এ বেশি ব্যবহৃত?

ROUGE-L longest common subsequence দেখে, যা বাক্যের ধারাবাহিকতা ধরে রাখে। ফলে summary এর শব্দের ক্রমও বিবেচনা করা হয়, তাই summarization এর জন্য উপযোগী।

------

### Q13: Precision, Recall কম এবং F1 Score বেশি হওয়া সম্ভব?

না, কারণ F1 হল Precision ও Recall এর হারমোনিক mean, তাই F1 Score কখনো দুইটির চেয়ে বেশি হতে পারে না।

------

### Q14: Perplexity কমাতে কী কী প্রযুক্তি ব্যবহার করা যায়?

বৃহৎ ও বৈচিত্র্যময় ডেটাসেট, ভালো ট্রেনিং, উন্নত আর্কিটেকচার (যেমন Transformer), এবং ভোকাবুলারি অপ্টিমাইজেশন।

------

### Q15: Evaluation metrics কবে যথেষ্ট নয়?

যখন metrics কেবল সংখ্যাগত মিল দেখে, কিন্তু বাস্তব ব্যবহার বা ইউজার এক্সপেরিয়েন্স বিবেচনা করে না, যেমন chatbot বা conversational AI তে।