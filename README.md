# Executive Email Discovery Pipeline

An end-to-end data pipeline to identify senior executives from a messy dataset, manually validate current employment, and generate two likely corporate email addresses per executive.

This project focuses on **accuracy, judgment, and reproducibility**, not blind automation.

---

## 📌 Problem Statement

Given a dirty list containing:
- Junior and senior roles mixed together
- Duplicate companies
- Missing and inconsistent data

The objective was to:
- Identify **50 valid senior executives**
- Confirm they **currently work at the company**
- Find the **correct company website**
- Generate **two likely email addresses** per executive
- Ensure the final output is **maximally accurate**

---

## 🧠 Approach & Design Philosophy

- Automation is used where it is reliable
- Manual validation is used where accuracy matters
- Each step is isolated and reproducible
- No personal or sensitive data is exposed in this repository

---

## 🔄 Pipeline Overview

1. **Load & Clean Data**
   - Remove junk columns and empty rows
   - Standardize the dataset

2. **Filter Senior Executives**
   - Keep CMOs, VPs, C-suite and equivalent roles
   - Remove junior and irrelevant titles

3. **Prioritize & Deduplicate**
   - Rank executives by seniority
   - Deduplicate by company to avoid over-representation

4. **Manual Employment Validation**
   - Validate each executive via LinkedIn
   - Confirm current role and company
   - Mark incorrect entries as `dropped`

5. **Filter Dropped Entries**
   - Programmatically remove all invalid rows
   - Clean Excel formatting artifacts

6. **Email Inference**
   - Crawl company homepage, contact, and about pages
   - Detect real email patterns if available
   - Fall back to common corporate naming conventions
   - Generate **two likely emails per executive**

---

## 🛠 Tech Stack

- Python
- pandas
- requests
- BeautifulSoup
- CSV-based data workflow

---

## ▶️ Usage

Install dependencies:
Clone the repository
```bash
pip install pandas requests beautifulsoup4
```
run all 6 scripts (script 04 is manual verification)
## Walkthrough Video

A full end-to-end walkthrough of the process is available via Loom:
```
https://www.loom.com/share/56afc6473059481c811f4f05c84dc9ea
```
## Author

### Jayesh Kawale
