# Customer Support Assistant

Reads a customer's banking message and works out what they need, such as `lost_or_stolen_card` or `card_arrival`. If it isn't sure, it passes the message to a human.

**[Try the live demo](https://pramod-customer-support.streamlit.app/)** (if it's asleep, click the button to wake it up)

## Results so far

| Model | Accuracy | Macro F1 | Mistakes |
|---|---|---|---|
| TF-IDF + logistic regression (baseline) | 87.8% | 87.8% | 376 |
| **Fine-tuned DistilBERT** | **93.4%** | **93.3%** | **204** |

Both were measured on the same 3,076 test messages, which neither model saw in training. DistilBERT makes 46% fewer mistakes.

**With the "not sure" rule**, messages go to a human when the model is less than 90% sure:

| | Without the rule | With the rule |
|---|---|---|
| Accuracy on answered messages | 93.4% | **97.4%** |
| Wrong answers | 204 | **73** |
| Banking messages answered | 100% | 90.2% |
| Off-topic messages caught | 0 of 1,000 | **938 of 1,000** |

## Progress

- [x] **Stage 1:** simple baseline model
- [x] **Stage 2:** fine-tune DistilBERT and compare it with the baseline
- [x] **Stage 3:** send unclear messages to a human instead of guessing
- [x] **Stage 4:** online demo
- [ ] **Stage 5:** summarise long support chats

## What I found in stage 1

- Most mix-ups are between similar categories, such as `why_verify_identity` and `verify_my_identity`.
- The model always picks a category. "What is the weather today?" comes back as `card_not_working`, which is the problem stage 3 deals with.

## What I found in stage 2

- DistilBERT was trained for 5 epochs, which took about 5 minutes on a free Colab T4 GPU.
- It was 97% to 100% sure on four real banking questions, but only 53% sure on "What is the weather today?". Stage 3 tests this on many more messages.

## What I found in stage 3

- The model was 98% sure on average when right, but 75% when wrong, so its doubt is a useful signal.
- I chose the 90% limit on validation data, then checked it once on the test data.
- The rule isn't perfect. Off-topic messages that share a word with a banking category can still get through: "is android better than iphone" came back as `apple_pay_or_google_pay` with 98% confidence.

## Data

[Banking77](https://huggingface.co/datasets/mteb/banking77): 9,993 training messages and 3,076 test messages in 77 categories. Some categories have far fewer examples than others, from 35 to 187, so I report macro F1 as well as accuracy.

[CLINC150](https://huggingface.co/datasets/clinc/clinc_oos): its out-of-scope messages are the off-topic examples, 100 for choosing the limit and 1,000 for the final check.

## Run it

Open a notebook in Google Colab and choose **Runtime → Run all**.

| Notebook | What it does | Needs a GPU |
|---|---|---|
| [`01_baseline.ipynb`](01_baseline.ipynb) | Baseline model | No |
| [`02_finetune.ipynb`](02_finetune.ipynb) | Fine-tunes DistilBERT, and saves it to your Google Drive | Yes |
| [`03_not_sure.ipynb`](03_not_sure.ipynb) | Adds and tests the "not sure" rule, using the model saved by notebook 2 | No |

To run the demo on your own computer:

```
pip install -r requirements.txt
streamlit run app.py
```

It downloads the [fine-tuned model](https://huggingface.co/uppoorpramod123/banking-support-classifier) from Hugging Face the first time. The demo only shows that a message would go to a human; it doesn't contact anyone.
