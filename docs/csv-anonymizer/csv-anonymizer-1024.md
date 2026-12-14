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
*   **🛡️ Static & Serverless Application:**  Benefit from a secure and reliable tool. As a static web application, it operates entirely in your browser without relying on any backend server, eliminating data transmission and server-side vulnerabilities.
*   **🚀 Fast and Efficient:**  Experience quick anonymization directly in your browser, without delays associated with uploading and downloading data to external servers.

## 🔎 How columns are typed

Anonymization is chosen per column, from the column header, falling back to the value when the header says nothing useful.

Headers are split into words and matched on whole words, not on substrings. This matters: matching `id` as a substring types `provider`, `video_title` and `width` as identifiers, `date` inside `candidate` types it as a date, and `lat` inside `plate_number` types it as a latitude, which means non-numeric values are handed to a coordinate fuzzer that returns them **unchanged**.

Recognised categories, in the order they are tried:

| Category | Matched on headers such as | What happens to the value |
|---|---|---|
| **Sensitive identifier** | `ssn`, `iban`, `vat`, `passport`, `cvv`, `codice_fiscale`, `partita_iva`, `tax_id`, `national_id`, `credit_card`, `card_number`, `bank_account`, `driver_license` | Always `REDACTED`, at every preset |
| Email | `email`, `mail`, `pec` | Replaced with a synthetic address |
| URL / YouTube URL | `url`, `link`, `website`, `permalink` | Structure preserved, identifiers replaced |
| Phone | `phone`, `tel`, `mobile`, `fax`, `telefono` | Always `REDACTED` |
| Date | `date`, `year`, `dob`, `data`, `nascita` | Shifted by a random number of days |
| Latitude / Longitude | `latitude`, `lat`, `lng`, `lon` | Perturbed numerically |
| Address | `address`, `street`, `indirizzo`, `via` | Lightly fuzzed |
| Identifier | `id`, `code`, `number`, `serial`, `sku`, `codice` | Redacted or length-preserving fuzz, per preset |
| Currency | `price`, `amount`, `total`, `importo`, `prezzo` | Perturbed numerically |
| String | anything else | Redacted or fuzzed, per preset |

Common Italian, Spanish, French and German header words are recognised alongside the English ones.

[Cut here. The rest is in the README at the source.]
