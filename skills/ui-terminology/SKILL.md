---
name: ui-terminology
description: Gives every text in a user interface the words that Apple, Google and Microsoft use, looked up and never invented. Use before writing, changing or reviewing a button, menu, heading, setting, status, error, confirmation, notification, empty state or form label, also when the text is only part of a larger UI task.
---

# UI terminology

People have learned the words of a UI from their phone and computer. A label they have not met before looks like a different function, and it shows that the text was made up. **Different is wrong, even when the meaning is right.** So look every label up, and choose the ordinary one.

`ui-conventions` decides where a thing goes and how it behaves. This skill decides what it is called. It writes the whole messages too, so it takes the place of `better-writing` where a project uses the other Better skills. When `better-interface` asks for the review of the writing, use this skill for it.

## Steps

Paths to `scripts/` and `references/` are in this skill's own folder.

1. **List the texts.** Every button, heading, menu item, setting, status and message that you write or change. In a UI that exists, run the check first:

   ```sh
   python3 scripts/check.py <files or folders>     # add --danish for a Danish UI
   ```

2. **Say what each one does**, in one plain sentence, before you think of a word. "Delete" destroys a thing. "Remove" takes it out of here, and it still exists. If another control on the same page, or in the bar above it, already does that, the answer is to remove the text and not to rename it.
3. **Find the word**, in this order, and stop at the first that answers:
   1. The project's own words in `docs/ui-terms.md`.
   2. [references/terms.tsv](references/terms.tsv): about 200 meanings with the word to use and the words to avoid, in English and Danish. Search it by meaning.
   3. The lookup, for everything else. Give it two or three candidates in one run:

      ```sh
      python3 scripts/lookup.py "Turn Off" "Disable" "Deactivate"
      python3 scripts/lookup.py --contains "screen time"    # words inside longer texts
      python3 scripts/lookup.py --meaning "stop access"     # when you lack the word
      python3 scripts/lookup.py --danish "Slå fra"          # start from Danish
      ```
4. **Choose:**
   - Meaning comes before count. Read where the text is used: a word from a video function can be wrong in an account.
   - Take the word that most sources share. One source is enough when the others have nothing.
   - When they disagree, follow the platform the UI runs on: Apple on iPhone and Mac, Google on Android, Microsoft on Windows. On the web, follow the device most of its readers use.
   - Call a service or a technology by its own name: Gmail, GitHub Issues, Wi-Fi, SIP.
   - For a thing that the sources do not know, build the label like the nearest one they have: "Leak Sensor" gives "Rain Sensor".
   - Never guess in silence. A label without a source is reported as **not found**.
5. **Read every screen as a whole** against the rules below. Write messages by [references/messages.md](references/messages.md). For a UI in Danish, read [references/danish.md](references/danish.md) too.
6. **Report** in a short table: before, after, and which sources use it. New texts have no "before". Put the ones that were not found last.

## Rules for labels

- **Short beats complete.** "Save", not "Save changes". Name the thing only when it is deleted, or when two buttons could be confused.
- **One word for one thing**, everywhere: in the menu, on the button, in the message and when you talk about it. Repetition is right in a UI, and synonyms confuse.
- **Leave out what is already understood.** Under the heading "Server" the status is "On", not "The server is on". A heading that only repeats the page's title goes.
- **A word beats a sentence.** An explanation that is not needed to decide goes behind an info button.
- **A button is a verb**: "Edit", "Add". "OK", "Done" and "Cancel" are words people know, so they are fine.
- **A setting is a noun**, and its value says the rest: "Auto-Lock", "5 minutes". Name a switch by what it does when it is on, never "Don't ...".
- **The switch for a whole page** is called "Use" and the name: "Use Bluetooth".
- **One way to use capitals** for each kind of element. Apple writes buttons in English with Title Case, Google and Microsoft with Sentence case. Danish always has Sentence case.
- **An icon without text** has a name for screen readers that says what it does: "Delete", not "Trash icon".
- **A link says where it goes**: "Read the billing guide", not "Click here".
- **A placeholder is an example** of what to type, such as "name@example.com". It never takes the place of the label.
- **No internal words**: no field names, class names, error codes or names of your own modules.

## The first time in a project

When `docs/ui-terms.md` does not exist, set the project up, and tell the user afterwards in one line what you added:

1. Create `docs/ui-terms.md` with the words that belong to this project, not ordinary ones such as "Save":

   ```md
   | Word | What it is | Not |
   | --- | --- | --- |
   | Board | A page of cards that several people share | Canvas, Wall |
   ```

2. Add this line to `AGENTS.md`, or to `CLAUDE.md` when that is the file the project has:

   ```md
   - UI text: look every label up with the `ui-terminology` skill before you write it. The project's own words are in `docs/ui-terms.md`.
   ```

Add a word to the list when the user decides one. What the user has decided wins over every source.

## When a source is missing

The scripts read a copy that is downloaded once (8 MB). If the download is refused, say so, use `references/terms.tsv` alone, and mark every other label as not looked up.
