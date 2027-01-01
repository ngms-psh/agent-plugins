# Messages

Whole sentences in a UI: errors, confirmations, empty states, progress and notifications. The patterns are how iOS and Android write them. Look up the sentence closest to yours with `lookup.py --contains` before you write a new one.

## Errors

Say what did not happen, then what to do. Nothing else.

| Situation | Write | Not |
| --- | --- | --- |
| Something failed | Couldn't save. Try again. | Oops! An unexpected error occurred while saving your changes. |
| No contact | Can't connect. Check your internet connection and try again. | A network exception was encountered. |
| A field is wrong | Use at least 8 characters. | Invalid input. |
| Something must come first | Add a payment method to publish. | You are not allowed to publish. |

- An error about a field stands under that field. When something the person asked for fails, it is a pop-up: the title says what failed, such as "Unable to Save" (Danish: "Kan ikke gemme"), and the buttons are "Try Again" and "Cancel". Then leave "Try again." out of the text.
- It never stands as a loose line among settings.
- State a cause only when the code knows it. An invented cause sends people the wrong way.
- Say "try again" only when a new try can help. Otherwise name what will.
- No apology, no "oops", no exclamation mark and no "successfully". "Please" is not needed.
- Show a known requirement before the user types, not only when it goes wrong.
- What the user typed stays in the fields.

## Confirmations

- **Undo beats a question.** When an action can be taken back, do it at once and offer "Undo".
- **Ask when it cannot be taken back**, when it touches other people, or when it deletes many things at once.

| Part | Write | Not |
| --- | --- | --- |
| Title | Delete "Summer 2026"? | Warning! |
| Text | This also deletes 4 comments. You can't undo this. | This is a destructive operation. |
| Buttons | Delete, Cancel | Yes, No |

"Are you sure you want to delete ...?" is common on phones and not wrong. The short question is easier to answer. The button repeats the verb of the title, so it can be answered without reading the text.

## Nothing to show

Say what is missing, and offer the next step when there is one: "No Results", "No contacts yet" with the button "Add". After a search or a filter, offer a way out: "Clear".

## Progress and result

| State | Write |
| --- | --- |
| Working | Saving… |
| Done | Saved |
| Failed | Pop-up: Unable to Save, with Try Again and Cancel |
| Some of it | 9 of 12 files uploaded. Try again with the other 3. |

The button that was pressed keeps its own word, with a spinner beside it. "Saving…" is for a status line. Use the same verb all the way. Leave "Saved" out when the user can see the result anyway.

## Notifications

The first words say what happened and to whom, because the rest may be cut: "Anna sent a photo". No greeting and no name of the app, which is shown already.

## Strings in code

- Write a whole sentence with placeholders. Sentences joined from pieces cannot be translated.
- Use the language's plural rules, not `+ "s"`.
- Format numbers, dates and times with the user's locale (`Intl` in the browser).

Several of these rules come from [better-writing](https://github.com/jakubkrehel/skills/tree/main/skills/better-writing) by Jakub Krehel (MIT), adjusted where the platforms do otherwise.
