# Forensic Search Strategy

## 1. String / Pattern Search
- Regex applied to skimmer dump: `;?\d{13,19}=\d{4}\d{3}.*?\?` to isolate Track 2-formatted data.
- Keyword search across phone extraction for terms: `card`, `dump`, `ATM`, `OTP`, `cash out`.

## 2. Metadata Analysis
- File creation/modification timestamps on skimmer log cross-referenced against
  GPS coordinate timestamps to establish device-to-location correlation.
- Simulated EXIF/app-cache metadata reviewed for internal consistency.

## 3. Communication / Email Extraction
- Chat application database (simulated) parsed for message content, timestamps,
  and contact identifiers.
- SMS log reviewed for OTP-interception indicators consistent with online
  fraud typology.

## 4. Cross-Correlation
- Skimmer capture timestamps (firmware_log.txt) matched against chat messages
  (communication_logs.txt) and GPS entries (gps_coordinates.txt) to build a
  combined timeline of the offence.

All searches were performed on read-only forensic copies of acquired data;
original exhibits were not modified (see chain_of_custody/ for handling
procedure).
