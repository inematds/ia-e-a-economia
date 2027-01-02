# Fact or Guess · AI and the Economy

[![Fact or Guess](guia/assets/banner-en.jpg)](https://inematds.github.io/ia-e-a-economia/guia/en/)

[Português](README.md) · [English](README.en.md) · [Español](README.es.md)

## What it is

You read that AI is going to change jobs, but you want to know where that claim comes from. Fact or Guess is a free kit with indicators on employment, AI use, productivity, and income. For each figure, you can see the source, the time period, who was counted, and what the evidence can support. The worksheet helps you check a claim in a few steps. Just open it in your browser.

🎬 Video (in Portuguese): [Will AI take jobs? Separate tasks from jobs before you believe it](https://www.youtube.com/watch?v=I-Ou-apPYCQ)

🎬 Short (in Portuguese): [Check the numbers on AI before you believe them](https://www.youtube.com/watch?v=rnZA9WZfNEw)

🎬 Short (in Portuguese): [15% more of what? What the AI study really measured](https://www.youtube.com/watch?v=uM8MEq5eIK4)

🎬 Short (in Portuguese): [Will 1 in 4 lose their job to AI? What the number measures](https://www.youtube.com/watch?v=iWEzgGdGvuc)

[Open the guide](https://inematds.github.io/ia-e-a-economia/guia/en/) · [Use the dashboard](https://inematds.github.io/ia-e-a-economia/kit/) · [Fill out the worksheet](https://inematds.github.io/ia-e-a-economia/kit/folha.html) · [Build it from scratch](PLAYBOOK.en.md)

## Ask your AI

Copy the [prompt](PEDIDO.en.md) if you’d like help checking a claim. You can also fill out the worksheet on your own.

## How much it costs

Nothing: the guide and the kit are free, and the dashboard and worksheet work in your browser with no AI and no usage fees. Only if you want help from your AI to check a claim do you use the account you already have with it. If it's a paid plan, check the price on the official website.

- **🧠 AI:** Optional. With the kit's ready-made prompt, it helps you find the source, classify the claim, and suggest a conclusion. This uses up your plan's limit.
- **⚙️ Software, no AI:** The dashboard, the filters, and the worksheet run in your browser, even offline. The generator and the tests run in Python on your computer. None of this uses AI.

## What’s in the kit

Use this kit to see what the numbers on AI and the economy can support.

- **Local dashboard.** Filter six indicators by topic and open the original sources as needed.
- **Fact or Guess worksheet.** Record a claim, classify the evidence, and print the completed worksheet.
- **Editable data.** Use the JSON file to correct, update, or adapt the indicators.
- **Playbook.** Rebuild the dashboard for a different topic.
- **Tests.** Check that the files are consistent, the sources are documented, and the dashboard builds correctly.

## Technical setup

Open `kit/index.html` and `kit/folha.html` in your browser. Both pages work offline. To rebuild the dashboard, use Python 3.10 or later. It only requires the standard library.

```bash
git clone https://github.com/inematds/ia-e-a-economia
cd ia-e-a-economia
python3 kit/gerar.py
python3 -m unittest discover -s testes
```

The data is in `kit/dados.json`. The generator validates the fields and inserts the cards into the HTML in `kit/modelo.html`. Links open only when you click them. Your worksheet entries stay in memory until you leave the page. Print the worksheet or save it as a PDF to keep a copy.

## The process from start to finish

| Step | Action | Who does it |
|---|---|---|
| 1 | Open the links in `kit/dados.json` and check the figure, time period, and population covered | You |
| 2 | Edit the JSON with the updated figure and explain what the source covers | You |
| 3 | Run `python3 kit/gerar.py` | Script |
| 4 | Run `python3 -m unittest discover -s testes` | Script |
| 5 | Open `kit/index.html` and `kit/folha.html`, try the filters, and fill out a sample worksheet | You |
| 6 | Use `git commit` and `git push` to publish to your GitHub Pages site if you wish | You |

**Three ways to explore the project.** Follow the learning path in the guide, build the dashboard with the [Playbook](PLAYBOOK.en.md), or use the working kit in [kit/](kit/).

## Sources and how to read the data

The ILO’s exposure estimates describe which tasks generative AI could affect. In the OECD and IBGE data, AI use refers to the businesses covered by each survey. The customer support study measures productivity in a specific rollout. The labor income share is an aggregate measure. Each indicator links to its original source and provides context.

Open and free content from [INEMA.CLUB](https://inema.club). Code licensed under the MIT License.
