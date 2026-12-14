# csv-anonymizer

CSV fuzzer/anonymizer

- Source: https://github.com/fabriziosalmi/csv-anonymizer
- Site: https://fabriziosalmi.github.io/csv-anonymizer/
- Language: JavaScript
- License: AGPL-3.0
- Topics: anonymizer, csv, csv-export, data-anonymization, fuzzer

Anonymize your CSV files directly in your browser with this static web application. Preserve valuable data structure while intelligently fuzzing or redacting sensitive information to protect privacy.

## ✨ Key Features

*   **🔒 Client-Side Privacy:** Your data remains completely private. All CSV processing and anonymization happens directly within your web browser, ensuring no data is transmitted to any server.
*   **🗂️ Structure Preserved:**  Maintain the integrity of your CSV files. The anonymizer intelligently modifies data *within* the existing structure, keeping columns and formatting consistent.
*   **🤩 Type-Aware Fuzzing & Redaction:**  Go beyond simple string replacement. This tool understands different data types (Sensitive Identifiers, Numbers, Dates, Emails, URLs, YouTube URLs, Geographic Coordinates, Addresses, IDs, and general Strings) and applies appropriate anonymization techniques to each.
*   **🛑 Sensitive Identifiers Are Always Redacted:** Columns detected as national identifiers, tax codes, bank accounts or card numbers are replaced with `REDACTED` at every preset, and cannot be fuzzed instead. See How columns are typed.
*   **🛠️ Highly Configurable Anonymization:**
    *   **Presets for Convenience:** Choose from "Mild," "Moderate," or "Aggressive" presets for quick and easy anonymization levels.
    *   **Advanced Customization:** Unlock granular control with the "Advanced Fuzzing Configuration" panel. Fine-tune redaction and fuzzing parameters for each data type to meet your specific anonymization requirements.
*   **🛡️ Static & Serverless Application:**  Benefit from a secure and reliable tool.

[Cut here. The rest is in the README at the source.]
