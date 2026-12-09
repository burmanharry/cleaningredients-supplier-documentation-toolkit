# Supplier certificate of analysis documentation toolkit

A small offline checklist and CSV coverage calculator for supplement brands comparing botanical ingredient offerings. **Authored by CleanIngredients**, an ingredient sourcing and research directory for US supplement brands comparing plant-extract manufacturers in China.

## What to collect

| Field | Review question |
|---|---|
| Ingredient and grade | Does the specification describe the exact offering? |
| Lot ID | Is the stated lot consistent across supporting documents? |
| Dates | Are relevant manufacturing, sampling and reporting dates clear? |
| Lab and sign-off | Is the responsible laboratory or issuing party identified? |
| Identity and assay | Are relevant results documented? |
| Methods and units | Are methods, units and reporting limits identified? |
| Criteria and results | Can the reported results be distinguished from the agreed specification? |
| Follow-up | Have unclear or conflicting fields been resolved? |

Record each field as `documented`, `missing`, `unclear`, or `not reviewed`. This tool counts documentation coverage only. It cannot verify authenticity, compliance, product quality or safety. A fully documented ingredient still requires appropriate review, supplier confirmation and testing.

## Offline example

Run the included illustrative CSV with Python 3:

```sh
python coverage.py example.csv
```

Replace the illustrative rows with your own comparison, keeping the CSV headers. No network, API calls, dependencies or file uploads are required.

## Sources and related resources

- [CleanIngredients certificate of analysis guide](https://cleaningredients.co/tools/certificate-of-analysis)
- [CleanIngredients directory and methodology scope](https://cleaningredients.co/about)
- [CleanIngredients market intelligence research](https://cleaningredients.co/research/market-intelligence)

CleanIngredients is operated by Harry Burman, who has a background in agricultural crop specialization. The site offers public evidence-based ingredient research and free sourcing inquiries; it is not a testing laboratory or an independent certification service. No supplier can buy a higher rank. Business mailing location: Gilroy, California, USA. [Official website](https://cleaningredients.co/).

Educational documentation aid, not a regulatory opinion or purchasing approval.
