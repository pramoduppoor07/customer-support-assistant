# Customer Support Assistant

Reads a customer's banking message and works out what they need, such as `lost_or_stolen_card` or `card_arrival`.

## Results so far

| Model | Accuracy | Macro F1 | Mistakes |
|---|---|---|---|
| TF-IDF + logistic regression (baseline) | 87.8% | 87.8% | 376 |
| **Fine-tuned DistilBERT** | **93.4%** | **93.3%** | **204** |

Both were measured on the same 3,076 test messages, which neither model saw in training. DistilBERT makes 46% fewer mistakes.

## Progress

- [x] **Stage 1:** simple baseline model
- [x] **Stage 2:** fine-tune DistilBERT and compare it with the baseline
- [ ] **Stage 3:** send unclear messages to a human instead of guessing
- [ ] **Stage 4:** online demo
- [ ] **Stage 5:** summarise long support chats

## What I found in stage 1

- Most mix-ups are between similar categories, such as `why_verify_identity` and `verify_my_identity`.
- The model always picks a category. "What is the weather today?" comes back as `card_not_working`, which is the problem stage 3 will fix.

## What I found in stage 2

- DistilBERT was trained for 5 epochs, which took about 5 minutes on a free Colab T4 GPU.
- It was 97% to 100% sure on four real banking questions, but only 53% sure on "What is the weather today?". Stage 3 will test this on many more messages.

## Data

[Banking77](https://huggingface.co/datasets/mteb/banking77): 9,993 training messages and 3,076 test messages in 77 categories. Some categories have far fewer examples than others, from 35 to 187, so I report macro F1 as well as accuracy.

## Run it

Open a notebook in Google Colab and choose **Runtime → Run all**.

| Notebook | What it does | Needs a GPU |
|---|---|---|
| [`01_baseline.ipynb`](01_baseline.ipynb) | Baseline model | No |
| [`02_finetune.ipynb`](02_finetune.ipynb) | Fine-tunes DistilBERT, and saves it to your Google Drive | Yes |
