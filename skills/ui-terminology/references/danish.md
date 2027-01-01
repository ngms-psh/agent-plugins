# Danish

Choose the word by what the control does, then take the Danish text that goes with it. Never translate the English word yourself: "Recently Deleted" is "Slettet for nylig", and "Done" is "OK".

The column `danish` in [terms.tsv](terms.tsv) is the word to use. The last three columns show what each source writes.

## Form

- **Sentence case, always**: "Slå notifikationer fra", never "Slå Notifikationer Fra", also when the English text has capitals.
- **A button is an imperative**: "Gem", "Rediger", "Opret". Microsoft's list has dictionary forms, so "gemme" means the button "Gem".
- **No accent on the imperative**: "Kopier", "Sorter". Apple and Google differ here, so keep to one way.
- **One compound word**: "Softwareopdatering", not "Software opdatering".
- **Say "du"**, never "De". Leave it out where you can.
- English words that Danes use are fine when the sources use them, or the user prefers them: "Link", "Upload", "Wi-Fi". Do not invent a Danish word for them.
- "Til" and "Fra" are the states of a setting. "Tændt" and "Slukket" are for things that have power, such as a lamp or a server.

## Numbers and units

- **After "hver" the unit is singular**, whatever the number: "hver 24. time", "hver 2. dag", never "hver 24 timer". The number has a full stop.
- **A field for a number with its unit inside** has no room for that full stop: the label is "Hent forbrug hver", and the field holds "24" and "time".
- **Anywhere else, a unit beside a field** that takes both 1 and more is written "dag(e)" or "time(r)", so that nothing changes while somebody types. Text that is made when the page loads follows the number: "1 dag", "2 dage".

## Messages

| Situation | Write | Not |
| --- | --- | --- |
| Something failed | Kunne ikke gemme. Prøv igen. | Ups! Der opstod desværre en uventet fejl. |
| No contact | Kan ikke oprette forbindelse. Kontroller internetforbindelsen, og prøv igen. | Forbindelsen til serveren kunne desværre ikke etableres. |
| It may pass | Prøv igen senere. | Forsøg venligst igen på et senere tidspunkt. |
| Delete one thing | Slet "Sommer 2026"? | Er du helt sikker på, at du ønsker at slette? |
| It is final | Denne handling kan ikke fortrydes. | Bemærk, at dette er permanent og irreversibelt. |
| Nothing found | Ingen resultater | Din søgning gav desværre ingen resultater. |
| Working | Gemmer… | Gemmer dine ændringer, vent venligst |
| Write here | Skriv adgangskode | Indtast venligst dit kodeord her |

- iOS begins hundreds of errors with "Kunne ikke" (it was tried) or "Kan ikke" (it is not possible now).
- "venligst", "desværre" and "Ups" are almost never there. Leave them out.
- Android asks "Vil du slette ...?". Both are natural. Use one of them in the whole UI.

## Words that are easily wrong

| Write | For | Not |
| --- | --- | --- |
| Slet | it is gone | Fjern, when it is destroyed |
| Fjern | it leaves this place and still exists | Slet |
| Log ind, Log ud | sign in and out | Log på and Log af, outside Windows |
| Skift adgangskode | change password | Rediger adgangskode |
| Brugere | people with access | Personer, Kontakter |
| Kontakter | the address book | Brugere |
| Hent | download | Download is fine on Android |
