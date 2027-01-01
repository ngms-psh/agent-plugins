# Sources

Copies of UI texts, for looking words up. Each source has its own folder, so one can be taken out without touching the rest: `lookup.py` goes on with the others.

Every `terms.tsv.gz` has five columns separated by tabs: English, Danish, number of places, where (at most three), meaning.

| Folder | What | From | Terms |
| --- | --- | --- | --- |
| `apple` | 173,734 pairs from iOS 26 | [applelocalization-data](https://github.com/kishikawakatsumi/applelocalization-data), November 2025 | The texts belong to Apple Inc. No licence to redistribute was found. |
| `google` | 11,502 pairs from 20 Android apps and system parts | [AOSP](https://github.com/aosp-mirror) and, for ten of them, [LineageOS](https://github.com/LineageOS), January 2027 | Copyright The Android Open Source Project and The LineageOS Project, [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changed: only the texts are kept, in another format. |
| `microsoft` | 40,338 terms with definitions | [Microsoft Terminology Collection](https://learn.microsoft.com/en-us/globalization/reference/microsoft-terminology), December 2026 | The texts belong to Microsoft Corporation. The download page names no licence to redistribute. |

This project is not connected to Apple, Google or Microsoft. Owners who want a source removed can open an issue.

## Update

Once a year, when a new major iOS is out:

1. Get the raw texts. [tools/fetch_sources.sh](../tools/fetch_sources.sh) does it, and finds the newest iOS in the Apple data.
2. It runs `tools/build_sources.py` for each source and then `tools/build_terms.py`, which prints the words to look at again.
3. Run `python3 -m unittest discover tests`.

applelocalization.com has newer texts, but asks not to be crawled. Use it by hand for single words.
