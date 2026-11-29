# Operation Phantom Swipe — Digital Forensics Assignment 1

Simulated early-phase investigation of a cross-border ATM skimming and
online credit card fraud ring, prepared for Assignment 1 (Unit 1:
Foundations of Digital Forensics).

**All data in this repository is simulated/synthetic**, generated for
academic purposes. No real individuals, accounts, or devices are
represented. Card numbers used are publicly documented payment-network
test numbers.

## Repository Structure

```
operation-phantom-swipe/
├── evidence/
│   ├── skimmer_device/          # Simulated skimmer dump, firmware log, device info
│   ├── phone_device/            # Simulated phone extraction: chats, GPS, app data
│   └── password_protected/      # vault.zip — password-protected evidence folder
├── artefacts/
│   ├── evidence_log.csv         # Extracted artefact log
│   └── search_strategy.md       # Forensic search methodology
├── chain_of_custody/
│   ├── chain_of_custody_form.md
│   └── hash_values.txt          # SHA-256 hashes of all evidence files
├── scripts/
│   ├── generate_hashes.py       # Generates SHA-256 hashes of evidence
│   ├── crack_password.py        # Dictionary-attack simulation on vault.zip
│   └── wordlist.txt
├── reports/
│   ├── legal_technical_report.docx   # Main 4–6 page report (Sub-Problem 5)
│   ├── cybercrime_taxonomy.md        # Sub-Problem 1
│   ├── cryptography_discussion.md    # Sub-Problem 4
│   ├── authorship_declaration.md
│   └── tool_output_password_crack.log
└── .github/workflows/validate.yml    # CI: validates repo structure
```

## Execution Guide

Requires Python 3.

1. **Generate/verify evidence hashes:**
   ```bash
   cd scripts
   python3 generate_hashes.py
   ```
   Output should match `chain_of_custody/hash_values.txt`.

2. **Run the password-cracking simulation:**
   ```bash
   cd scripts
   python3 crack_password.py
   ```
   This runs a dictionary attack against `evidence/password_protected/vault.zip`
   using `wordlist.txt`, mirroring a John the Ripper / hashcat workflow.

3. **Review the main report:**
   Open `reports/legal_technical_report.docx` for the full legal-technical
   writeup (crime summary, evidence handling justification, cross-border
   challenges, and SOP recommendations).

4. **CI validation:**
   The GitHub Action in `.github/workflows/validate.yml` runs automatically
   on push/PR and checks that all required directories and deliverable
   files are present, and that the hashing script executes cleanly.

## Tools Used

- Python 3 (`hashlib`, `zipfile`)
- Info-ZIP (`zip`) for creating the password-protected archive
- GitHub Actions (CI structure validation)

## Authorship

Prepared by **Dev** (Roll No. 2301730066). See `reports/authorship_declaration.md`.
