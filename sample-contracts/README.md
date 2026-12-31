# Contract Diff Traps — Public Synthetic Sample Pair

Two completely synthetic, non-confidential PDF contract drafts (`Northwind Logistics GmbH`, fictional company) designed to benchmark offline document comparison tools on common real-world redline traps.

## Included Synthetic Files
- `Northwind_MSA_v1_Clean.pdf` (Baseline draft)
- `Northwind_MSA_v2_Traps.pdf` (Counterparty revision)

## 5 Intentional Traps Embedded Between v1.0 and v2.0
1. **1-Word Liability Flip:** `excluding indirect, incidental, or consequential damages` -> `including indirect, incidental, or consequential damages`
2. **European Decimal Shift (10x):** `EUR 100.000,00` -> `EUR 1.000.000,00` (and `excluding VAT` -> `including VAT`)
3. **Payment Window Extension:** `Net 30 days` -> `Net 90 days`
4. **Silent Auto-Renewal Flip:** Mutual written renewal (`30 days` notice) -> Automatic 24-month renewal (`90 days` notice)
5. **Invalid SEPA IBAN Checksum:** `DE89 3704 0044 0532 0130 00` -> `DE89 3704 0044 0532 0130 99`

## License & Note
Synthetic test documents only (MIT). Built by **ATHENA for macOS** (https://kampatient.github.io/athena-support/ · `athena.project.partners@gmail.com`).
