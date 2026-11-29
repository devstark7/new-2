# Chain of Custody Form (Simulated)

**Case Name:** Operation Phantom Swipe
**Case Number (simulated):** DF-LAB1-2026-0417

| Field | Details |
|---|---|
| Exhibit 1 | ATM Skimmer Device (SKM-2026-0417) |
| Exhibit 2 | Suspect Smartphone (PHN-2026-0092) |
| Seizing Officer | Investigator A (simulated) |
| Date/Time of Seizure | 2026-06-02, 03:14 IST (Exhibit 1) / 06:30 IST (Exhibit 2) |
| Location of Seizure | ATM lobby, Sector 18, Noida / Suspect residence, Delhi NCR (simulated) |

## Custody Transfer Log

| # | Date/Time | Released By | Received By | Purpose | Item(s) | Signature (simulated) |
|---|---|---|---|---|---|---|
| 1 | 2026-06-02 03:20 | Seizing Officer (Investigator A) | Evidence Custodian | Initial logging into evidence store | Exhibit 1 | [signed] |
| 2 | 2026-06-02 06:45 | Seizing Officer (Investigator B) | Evidence Custodian | Initial logging into evidence store | Exhibit 2 | [signed] |
| 3 | 2026-06-02 09:30 | Evidence Custodian | Forensic Analyst (Investigator A) | Forensic imaging / data extraction | Exhibit 1 | [signed] |
| 4 | 2026-06-02 10:50 | Evidence Custodian | Forensic Analyst (Investigator B) | Logical extraction | Exhibit 2 | [signed] |
| 5 | 2026-06-02 12:15 | Forensic Analyst | Evidence Custodian | Return after imaging, exhibit resealed | Exhibit 1, Exhibit 2 | [signed] |

## Evidence Handling Procedures Applied

1. **Write Blockers:** A hardware write-blocker was used (simulated) when
   connecting the skimmer's storage medium to the forensic workstation, to
   ensure no data was written to the original exhibit during acquisition.
2. **Forensic Imaging:** A bit-for-bit image of the skimmer's storage was
   created; all analysis was performed on the image copy, never the original.
3. **Hashing:** SHA-256 hashes were generated immediately after acquisition
   and again before analysis to verify integrity (see `hash_values.txt`).
   Any mismatch would indicate evidence tampering or corruption.
4. **Sealed Storage:** Exhibits were placed in tamper-evident evidence bags,
   labelled with exhibit ID, and stored in a access-controlled evidence
   locker between transfers.
5. **Logical Extraction (Phone):** Standard mobile forensic extraction
   procedure (simulated) was used rather than physical extraction, to
   minimize risk of altering the device state; the extraction tool was run
   in read-only mode against the device.
6. **Documentation:** Every transfer of custody was logged with date, time,
   names, and purpose, per standard chain-of-custody requirements
   (aligned with Indian Evidence Act, Section 65B, requirements for
   electronic evidence certification).

## Justification

Maintaining an unbroken chain of custody with hash verification at each
handling step ensures the evidentiary integrity of digital exhibits and
supports their admissibility under Section 65B of the Indian Evidence Act,
1872, which requires a certificate attesting to the authenticity of
electronic records produced as evidence.
