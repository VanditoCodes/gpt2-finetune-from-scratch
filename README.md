# Fine-tuning GPT-2 on the SOLIDWORKS manual

Fine-tunes GPT-2 (124M) with LoRA on the text of the *Introducing SOLIDWORKS* manual as an exercise. 

## Data

The training text is Dassault Systèmes [Introducing SOLIDWORKS](https://files.solidworks.com/pdf/introsw.pdf) manual.

To recreate the data:

1. Download the PDF and extract its text into `sw_manual.txt`.
2. Run `txtfile_filter.py`, which removes lines containing only a page number and writes `sw_manual_filtered.txt`.

The filtered text is about 24.5k GPT-2 tokens. 80% used for training, 20% for validation.

## Fine-tuning

- **Model:** GPT-2 (124M parameters)
- **Method:** LoRA on the attention projection (`c_attn`), rank 8, alpha 16, dropout 0.1
- **Trainable parameters:** 294,912 (0.24% of the model)
- **Context length:** 512 tokens
- **Batch size:** 8
- **Learning rate:** 3e-3 (AdamW)

The notebook has two training loops:

- **Epoch-based:** the text is split into 512-token blocks, and training runs for 10 epochs. Validation loss went from 6.67 to 5.48.
- **Step-based:** random 512-token windows are sampled for 1,000 steps. Validation loss went from 8.97 to about 5.40 by step 700, then stopped improving while training loss kept falling (4.16 at step 900), so the model starts to overfit.

## Results

Sample output after training, for the prompt "A solidworks assembly can be created by":

> A solidworks assembly can be created by using the following methods:
>
> Using a "new" symbol.
>
> A new symbol must be created for every line of code that starts with a new line. ...

The model picks up the manual's structure (method lists, "See the sections ..." references), but the content drifts away from SOLIDWORKS.

## Run

```bash
pip install -r requirements.txt
```

Open `gpt2_finetune.ipynb` (written for Google Colab with a GPU) and upload `sw_manual_filtered.txt`.

## Future Work

- Compare against full fine-tuning and a larger GPT-2.
