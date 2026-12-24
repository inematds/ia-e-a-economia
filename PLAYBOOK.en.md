# Build your own evidence dashboard

With Fact or Guess, you’ll build an offline dashboard with figures you can review whenever the source changes. You can follow the same process for any topic with publicly available data.

```text
Original sources → dados.json → Python generator → HTML dashboard
                        ↓                                ↓
                    validation                   fact-check worksheet
```

## Before you start

You’ll need Python 3.10 or later, Git, a browser, and an empty folder. The Python code uses only the standard library. The dashboard is free, and you can use the files offline. You’ll need an internet connection to consult the sources. Review the steps and tests in the original copy before replacing the data.

## Final directory structure

```text
kit/
  dados.json     Indicators, dates, sources, and limitations.
  gerar.py       Validates the data and builds the cards.
  modelo.html    Page structure and styles, with a built-in filter.
  index.html     Generated dashboard you can open directly.
  folha.html     Fact-check worksheet you can fill out and print.
testes/
  test_kit.py    Checks the data and the generated page.
```

## 1. Start with the data

From the empty folder, create the directory structure and copy the official sample data series. Use the implementation files in `referencia/` to compare your work at each step.

```bash
git clone https://github.com/inematds/ia-e-a-economia referencia
mkdir -p meu-painel/kit meu-painel/testes
cp referencia/kit/dados.json meu-painel/kit/
cd meu-painel
python3 -m json.tool kit/dados.json > /dev/null
```

The last command should exit with code 0. In `dados.json`, each entry has a stable key, a topic, a measure, and fields that help readers interpret it. If you change the measure, record the period and source in the same entry.

## 2. Define the indicators

Open `kit/dados.json` in your editor. Record the value, its unit, the period, and the type of evidence. In `recorte`, explain where the figure was measured and which population it covers. In `limite`, write a tempting conclusion that the figure alone cannot support. Use the HTTPS URL of the original page or document.

If you’d like help from an agent, paste this into a conversation:

> Read my kit/dados.json file and open each cited document. Verify the figure, period, unit, population, and published methodology. Return a table of discrepancies and include the pages or sections you checked. Keep estimates separate from measurements. Ask for my approval before editing.

The example uses four topics. To change the subject, update the topics in `kit/gerar.py` and the buttons in `kit/modelo.html`. Update the tests to reflect the new set of indicators and keep the checks for each value. State the limitations clearly and use consistent definitions across comparisons.

## 3. Validate the source before generating the dashboard

Create `kit/gerar.py`. Read the list with `json.loads` and check that each entry includes a value, date, source, description of the group, and limitation. If you’re using the original filters, accept only Exposição, Adoção, Produtividade, and Renda. Use `urlsplit` to reject URLs that do not use HTTPS. Use a set of IDs to catch duplicates. Add one check at a time and compare your code with the `validar` function in `../referencia/kit/gerar.py`.

To check your progress, run the validation on the sample data and print the record count in Portuguese. `python3 kit/gerar.py` should count six records. Temporarily replace one record’s URL with `sem-fonte`. The validation should identify the invalid record. Restore the original link.

## 4. Connect the data to the page and test the filter

Create `kit/modelo.html`. Add a container for the cards and put the `<!-- indicadores -->` marker inside it. For each record, build an `article` element with `data-tema`, a title, a value, the scope, the limitation, and a link to the source. Escape the text with `html.escape` before inserting it. Use the `montar` function in `../referencia/kit/gerar.py` as a reference. When generating the page, replace the marker with the cards and write the result to `kit/index.html`.

Add a button for each topic, following the `nav#filtros` section in `../referencia/kit/modelo.html`. Have each button call the function that sets `hidden` on cards that do not match the selected topic. Update `aria-pressed` and the text showing how many cards are visible. Open `kit/index.html`. With the sample data, Todos shows six cards and Adoção shows two.

## 5. Create the worksheet and rerun the tests

In `kit/folha.html`, add five fields for the claim, source, scope, classification, and conclusion. Associate each label with its field using `for` and add a button that calls `window.print()`. Check one example before moving on. Fill in the fields and open the print preview. Compare your work with the examples in `../referencia/kit/folha.html`.

Adapt `../referencia/testes/test_kit.py` to your implementation. Check that valid records render correctly, that records with a missing source or limitation are rejected, that duplicate IDs are caught, and that values are escaped. If you reproduced the reference generator, these commands copy the compatible test suite and run it:

```bash
cp ../referencia/testes/test_kit.py testes/
python3 kit/gerar.py
python3 -m unittest discover -s testes
```

With the sample data, the generator reports six records in Portuguese, and the suite finishes with seven tests and `OK`.

## Update routine

Use the publication dates of the data series to decide when to check the sources again. No timer is needed. On your next update, compare the reporting periods and methodology, update the figures, and repeat steps 3 through 5. Keep the test output as a basic record of the update.

## If a test fails

If you can’t reproduce the dashboard, regenerate it and check the HTML diff. If validation flags an invalid source, open the official publication and correct the URL. If a value check fails after an intentional update, verify the source and update the expected value. If the scope has changed, record where the figures stopped being comparable.

## Adapt it to another topic

Replace the indicators with a set you work with. Keep the worksheet. Its final field asks you to rewrite the claim to reflect the evidence you found.
