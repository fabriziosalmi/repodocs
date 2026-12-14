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

Common Italian, Spanish, French and German header words are recognised alongside the English ones. A value that is a **valid IBAN** (verified with the ISO 13616 mod-97 check) is treated as a sensitive identifier whatever the header says. The whole cell has to be the IBAN: one written inside a longer text is not detected.

If a column of yours is typed wrongly, rename the header to include one of the words above, or use the Advanced panel to redact the whole class it landed in.

## 🚀 How to Use

1.  **Access the CSV Anonymizer:**
    *   **Open Online:**  Simply navigate to [https://fabriziosalmi.github.io/csv-anonymizer/](https://fabriziosalmi.github.io/csv-anonymizer/) using your preferred web browser.
    *   **Use Offline (Local Execution):** For enhanced privacy or offline use, you can [download the application as a ZIP archive](https://github.com/fabriziosalmi/csv-anonymizer/archive/refs/heads/main.zip). Extract the `csv-anonymizer-main.zip` archive to a folder on your computer. Then, open the `index.html` file directly in your browser (e.g., by double-clicking the file, or using "File > Open" from your browser's menu).
2.  **Upload Your CSV File:** Locate the "Choose File" button within the application. Click it and select the `.csv` file from your local computer that you intend to anonymize. The tool accepts standard comma-separated CSV files.
3.  **Configure the Anonymization Process (Recommended):**
    *   **Select a Fuzzing Preset (Quick Setup):** For users seeking a fast and straightforward approach, use the "Fuzzing Preset" dropdown menu. Choose from three pre-defined levels:
        *   **Mild Anonymization:** Redacts sensitive identifiers and identifier-like columns, fuzzes everything else lightly. Use when data utility matters most.
        *   **Moderate Anonymization:** Everything Mild does, plus free-text columns are redacted rather than fuzzed. Numbers and dates are still perturbed rather than removed, so the shape of the data survives.
        *   **Aggressive Anonymization:** Everything is redacted, numbers and dates included. Nothing of the original values remains.
        *   **Custom:** Select "Custom" if you wish to manually configure all anonymization parameters.
    *   **Advanced Fuzzing Configuration (Granular Control):** For fine-grained control over the anonymization process, click the "Advanced Fuzzing Configuration (Optional)" button to expand the advanced settings panel. Here, you can customize:
        *   **Redact Numbers:** Check the "Redact Numbers" checkbox to replace all detected numerical values in your CSV with the text `REDACTED`. Uncheck to apply fuzzing to numbers instead.
        *   **Number Fuzz Factor:**  When number redaction is disabled, use the "Number Fuzz Factor" slider to control the intensity of number fuzzing. A higher value introduces larger variations to the original numbers.
        *   **Redact Dates:** Check "Redact Dates" to replace date values with `REDACTED`. Uncheck to enable date fuzzing.
        *   **Date Variation Range (Days):**  If date redaction is off, set the "Date Variation Range (Days)" to define the maximum number of days dates can be randomly varied by (both +/-).
        *   **Redact Strings (General):**  Enable "Redact Strings (General)" to replace all general string values with `REDACTED`. Uncheck to apply fuzzing to general strings.
        *   **String Fuzz Probability (General):** When general string redaction is disabled, use the "String Fuzz Probability (General)" slider to adjust the probability of fuzzing for general text strings. A higher probability means more characters in strings will be fuzzed (modified).
        *   **Redact Strings (Light):**  Check "Redact Strings (Light)" to redact values identified as "light strings" (e.g., IDs, codes) with `REDACTED`. Uncheck to apply light fuzzing to these strings.
        *   **String Fuzz Probability (Light):**  When light string redaction is off, use the "String Fuzz Probability (Light)" slider to control the fuzzing probability for light strings. Light fuzzing is designed to be less disruptive, suitable for IDs and codes where format preservation is desired.

[Cut here. The rest is in the README at the source.]
