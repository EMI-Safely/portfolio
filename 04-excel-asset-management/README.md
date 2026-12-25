# Equipment and Asset Management System in Excel

**Status:** Done (freelance)  |  **Date:** August 2026  |  **Type:** personal project

## Summary

IT asset and equipment register built for a mid-size office (**56 fictional assets** across 4 departments), covering servers, desktop towers (with linked peripherals), all-in-one PCs, work laptops, personal BYOD laptops, routers/switches/access points, and printers. Reporting is structured into **CEO, CFO, CTO, and IT Head** views using live Excel functions.

## Tools

Excel (`COUNTIFS`, `SUMIFS`, `INDEX/MATCH`, Data Validation, Charts)

## Key results

Tracks **56 total assets** (**$88,423** original CapEx, **$25,828** straight-line net book value as of August 31, 2026). Automatically flags **18 devices** for near-term replacement (**$38,500** estimated refresh budget) and **18 expired warranties**, separating company-owned equipment from zero-CapEx personal BYOD laptops.

![preview](images/preview.png)

## Files

- `workbook/` : `it_asset_management_system.xlsx` — **sample version with fictional mock data** built on the working model created for a real business *(never upload real client data)*
- `images/` : screenshots rendered directly from the workbook (`preview.png`, `register_preview.png`, `network_preview.png`)

> Client: confidential (mock data substituted on the production Excel template)

## Assumptions and limitations

- All company names, employees, IP addresses, hardware serials, purchase dates, and costs are **fictional mock data** modeled after a working freelance template built in **August 2026**.
- Depreciation uses straight-line useful life (`3` years laptops, `4` years desktops/AIO/printers, `5` years servers/routers/switches) anchored to `2026-08-31` in `Lists & Assumptions`.
- Personal laptops (`BYOD`) are assigned `$0` purchase cost, `$0` replacement cost, and `N/A (BYOD)` warranty status so they do not distort CFO CapEx totals.
- Refresh flag triggers automatically when `Age >= 4.0 years`, `OS = Windows 10 Pro` (EOL risk), or `Status = Retired`.

## What I learned

Structuring data entry so reporting stays simple: separating master inputs (`Asset Register`), child peripherals (`Peripherals & Links` via `INDEX/MATCH`), network topology (`Network & Printers`), and centralized parameters (`Lists & Assumptions`) lets CEO, CFO, CTO, and IT Head metrics update dynamically without breaking formulas. 
