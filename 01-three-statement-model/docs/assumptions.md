# Model Assumptions & Methodology

**Entity:** Northstar Outdoor Gear Inc. *(Fictional Portfolio Case)*  
**Currency / Units:** USD ($ in thousands, unless otherwise noted)  
**Historical Period:** FY2023A–FY2025A  
**Forecast Period:** FY2026E–FY2030E (Base Case Active)

---

## 1. Modeling Conventions & Design Choices

- **Color Coding:** Blue text denotes hardcoded historical actuals or editable forecast inputs; black text denotes same-sheet formulas; green text denotes cross-sheet links.
- **No Circular References:** Interest expense is computed on **beginning-of-period** Long-Term Debt (`Beg Debt × Interest Rate`), and interest income is computed on **beginning-of-period** Cash.
- **Fiscal Year End:** December 31 (annual periodicity).
- **Convention on Days:** Working capital days use a 365-day year convention.

---

## 2. Income Statement Drivers (Base Case)

| Driver | FY2026E | FY2027E | FY2028E | FY2029E | FY2030E | Rationale |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Revenue Growth (%) | 10.0% | 9.0% | 8.0% | 7.0% | 6.0% | Gradual normalization from FY2025A growth as brand matures |
| Gross Margin (%) | 46.5% | 47.0% | 47.5% | 47.8% | 48.0% | Modest DTC channel mix shift and supply-chain scale |
| SG&A (% of Revenue) | 25.0% | 24.5% | 24.0% | 23.5% | 23.0% | Operating leverage on retail & corporate overhead |
| R&D (% of Revenue) | 4.5% | 4.5% | 4.5% | 4.3% | 4.0% | Steady investment in technical fabric & gear innovation |
| Effective Tax Rate (%) | 24.0% | 24.0% | 24.0% | 24.0% | 24.0% | Blended federal + state statutory assumption |

---

## 3. Working Capital Drivers (365-Day Convention)

| Driver | FY2026E–FY2030E | Calculation Basis |
| :--- | :---: | :--- |
| Days Sales Outstanding (DSO) | 42 days | `(AR / Revenue) × 365` |
| Days Inventory Outstanding (DIO) | 85 days | `(Inventory / COGS) × 365` |
| Days Payable Outstanding (DPO) | 48 days | `(AP / COGS) × 365` |
| Accrued Expenses (% of Revenue) | 5.0% | Linked to top-line scale |

---

## 4. Capital Expenditures & Depreciation

- **CapEx (% of Revenue):** 4.0% in FY2026E–FY2027E (warehouse & e-commerce upgrades), moderating to 3.5% in FY2028E–FY2030E (maintenance focus).
- **Depreciation (% of Beginning Gross PP&E):** 10.0% straight-line blended rate across all forecast years, reflecting an average ~10-year useful life across retail fixtures, tooling, and fulfillment equipment.

---

## 5. Debt, Interest & Capital Allocation

- **Interest Rate on Debt:** 5.5% fixed annual rate on beginning-of-period Long-Term Debt.
- **Interest Rate on Cash:** 2.0% annual yield on beginning-of-period Cash & Equivalents.
- **Mandatory Debt Repayment:** $3,000 thousand per year in FY2026E–FY2030E (no new debt issuances modeled in Base Case).
- **Dividend Payout Ratio:** 20.0% of Net Income annually (assuming positive earnings).

---

## 6. Reference Scenarios (Sensitivity Context)

| Metric | Bear Case | Base Case (Active) | Bull Case |
| :--- | :---: | :---: | :---: |
| Avg. Revenue Growth (FY26E–FY30E) | 4.0% | 8.0% | 12.0% |
| Terminal Gross Margin (FY30E) | 45.0% | 48.0% | 50.5% |
| Terminal SG&A (% of Rev) | 25.5% | 23.0% | 21.5% |
| CapEx (% of Rev) | 4.5% | 3.7% | 3.2% |

*To test Bear or Bull cases in the workbook, update the FY2026E–FY2030E blue-font driver rows on the `Assumptions` tab.*
