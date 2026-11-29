# Cryptography Component - Discussion

## 1. Cracking Method Used
The password-protected vault folder (`evidence/password_protected/vault.zip`)
was cracked using a **dictionary attack**, implemented in
`scripts/crack_password.py`. This mirrors the workflow of tools like John
the Ripper (`fcrackzip`/`zip2john` + `john`) or hashcat, but uses Python's
built-in `zipfile` module so the exercise is reproducible without installing
external cracking utilities.

The wordlist (`scripts/wordlist.txt`) contained 10 candidate passwords,
including terms plausible for this scenario ("skimmer123", "cardclone",
"phantomswipe"). The correct password was recovered on the 4th attempt in
under a second, demonstrating how quickly a weak, guessable password falls
to a small, targeted wordlist.

In a real investigation using John the Ripper, the equivalent commands
would be:
```bash
zip2john vault.zip > vault.hash
john --wordlist=wordlist.txt vault.hash
john --show vault.hash
```

## 2. Ethical Implications: Brute-Forcing vs. Lawful Decryption Requests

**Brute-forcing / dictionary attacks**, while technically straightforward,
raise several concerns when applied to real evidence:
- They should only be performed on **lawfully seized** exhibits, under a
  valid warrant or legal authority, and with proper documentation in the
  chain of custody.
- Attempting to crack encryption without authorization — even with good
  intentions — can itself constitute unauthorized access under Section 66
  of the IT Act, 2000, or equivalent computer misuse statutes.
- Brute-force methods can be resource-intensive and, for strong passwords/
  strong encryption, computationally infeasible, potentially delaying
  investigations.

**Lawful decryption requests** (e.g., compelling a suspect to disclose a
password, or requesting assistance from the platform/device vendor) raise a
different set of issues:
- They may implicate the right against self-incrimination (Article 20(3) of
  the Indian Constitution), depending on jurisdiction and whether the
  password is treated as testimonial evidence.
- They depend on cooperation from third parties (vendors, foreign
  authorities in cross-border cases), which can be slow, especially absent
  a Mutual Legal Assistance Treaty (MLAT) process.
- They are generally preferred where feasible, as they avoid the legal
  ambiguity of unauthorized-access concerns and preserve the integrity of
  the original evidence.

**Recommendation:** Investigators should exhaust lawful, court-authorized
decryption avenues first; brute-forcing should be a documented, warrant-
backed fallback, performed only on a forensic copy (never the original
exhibit), with all attempts logged for evidentiary transparency.

## 3. Reflection on Password Strength in Criminal Scenarios
The password used in this simulation ("skimmer123") reflects a common
real-world pattern: individuals engaged in criminal activity often reuse
simple, memorable passwords tied to the scheme itself (e.g., referencing
tools or operation names), rather than using strong, random credentials.
This is consistent with broader password-strength research showing that
even security-conscious contexts frequently see weak, guessable passwords
in practice. From a forensic standpoint, this is advantageous — a targeted
wordlist informed by case-specific terminology (device names, operation
codenames, locations) is often far more effective than a purely random
brute-force approach.
