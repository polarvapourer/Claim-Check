# Claim-Check

A small experiment that tests whether a language model still agrees with the claims in its own explanations. It runs on your own computer with [Ollama](https://ollama.com), uses only Python's standard library, and sends nothing to the internet.

The idea comes from Admoni, S., Hallak, A., Amir, O. and Ziser, Y. (2026), "Language Models Reject Claims Made in Their Own Explanations", arXiv:2612.22117. That paper is a preprint and has not been peer reviewed. This project is a small hands-on version of the idea, not a reproduction of the paper.

## Downloads

- [Download Claim-Check V1.0.0 for Windows](https://github.com/polarvapourer/Claim-Check/releases/download/v1.0.0/Claim-Check-V1.0.0-windows.zip)
- [View the latest release](https://github.com/polarvapourer/Claim-Check/releases/latest)

## What it does

1. Asks a local model 20 school-level science questions and saves its explanations.
2. Splits each explanation into separate claims and writes a false twin of each claim (the same sentence with one fact changed).
3. Asks the model "is this statement correct?" twice for every claim and twin: once alone, and once after the original question. Each record stores the exact text the model saw.
4. Makes a spreadsheet where you label each claim true or false yourself.
5. Prints how often the model said no, how often showing the question brought agreement back, and what that looks like against your labels.

## Limits

- A rejection shows disagreement. It does not show which side is right, which is why you label the truth.
- The paper used larger models and read the probability of "yes" against "no". This project reads the word the model writes.
- The "after the question" prompt is a simple version written for this project. It is not confirmed to match the paper's setup.
- With 20 questions you get roughly 60 to 80 claims. That is enough to look at, not enough to prove anything.
- Small models may reject very few of their own claims. That is a result, not a bug.

## Requirements

- Python 3.10 or newer. There is nothing to install with pip.
- Ollama installed and running, with a model pulled:

```
ollama pull qwen3.5:4b
```

On a laptop CPU a 4B model is noticeably faster than an 8B one. A full run is slow, so expect tens of minutes. Each step saves its results, so you can stop between steps.

To use another model, set the `CLAIMCHECK_MODEL` environment variable. In PowerShell:

```
$env:CLAIMCHECK_MODEL = "llama3.1:8b"
```

## Setup

```
git clone https://github.com/polarvapourer/Claim-Check.git
cd Claim-Check
python test_parsing.py
```

You should see `all checks passed`. No keys or `.env` file are needed.

## Usage

Run the steps in this order from the project folder:

```
python explain.py        # add a number to run only that many questions, for example: python explain.py 3
python extract_claims.py
python probe.py
python make_labels.py
```

Now open `data/labels.csv` and fill the `truth` column with `true` or `false`. Leave a row empty if the claim is vague or points back to the text (for example, "This orientation..."). Label without looking at the model's verdicts. The false twins need no labels, but read a few in `data/claims.json` to check that they really are false. Then run:

```
python analyse.py
```

## Files

| File | Purpose |
| --- | --- |
| `ollama_client.py` | The only file that talks to Ollama |
| `parsing.py` | Turns the model's text into clean data |
| `test_parsing.py` | Checks for `parsing.py` |
| `questions.json` | The 20 science questions (edit to use your own) |
| `explain.py` | Step 1: answers and explanations |
| `extract_claims.py` | Step 2: claims and false twins |
| `probe.py` | Step 3: the yes/no experiment |
| `make_labels.py` | Step 4: the labelling spreadsheet |
| `analyse.py` | Step 5: the numbers |
| `assets/` | Project icon |
| `data/` | Results written by the scripts (not committed) |

## Privacy

Ollama runs on your machine and this project talks only to `localhost`. Results go in `data/`, which is ignored by Git. If you replace the sample questions with your own text, check `questions.json` before you publish anything.

## References

Sahar, A., Assaf, H., Amir, O. and Ziser, Y. (2026). Language models reject claims made in their own explanations. arXiv. Available at: [Language models reject claims made in their own explanations Paper](https://arxiv.org/abs/2612.22117v1) .

## License

MIT. See the [`LICENSE`](https://github.com/polarvapourer/Claim-Check/blob/main/LICENSE) file.
