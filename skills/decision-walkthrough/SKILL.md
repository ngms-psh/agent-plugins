---
name: decision-walkthrough
description: Takes the user through open decisions one at a time, each with what is already agreed, exactly what every option contains, and a recommendation. Use whenever you need the user to choose, approve or confirm something, when several points are open, before you ask a question with options, before you show a table that compares options, or when the user corrects an answer.
---

# Decision walkthrough

The user should be able to answer without guessing what you mean, without scrolling back and without losing the thread. Often they read on a phone between other things.

## Before you ask

- **Can you find the answer yourself?** In the code, the documents or what was said earlier? Then do not ask.
- **Is it decided already?** Do not ask again about something that follows from it. Reopen a decision only for a new reason, and say what the reason is.
- **Can it be undone easily?** Then do it and say so. Ask first about money, access, passwords, security, deleting, and anything other people will see.

## One at a time

1. Make a list of the open points, and put the one that the others depend on first.
2. Present **one**. Say which it is: "Point 2 of 5". Do not mention decisions in the others.
3. Talk about it for as long as the user has questions. A question is not an answer, and neither is silence.
4. When it is agreed, say that it is closed and what was decided, in one line.
5. Go on to the next. If the talk went elsewhere, lead back to the point.

Add new points to the list as they come up. Go on with work that no open point can change.

## What a question contains

1. **What we have agreed**, in a line, when it builds on something. If you only need the last yes, say so, and say whether anything is new.
2. **What is being decided**, and what it changes for the user.
3. **Each option spelled out**: what is made, what it contains, and an example. A number or a label alone ("three parts") makes the user guess.
4. **For and against** each one, honestly, also against your own favourite.
5. **Your recommendation**, and why. Always one.

Explain how it works today before you propose a change to it. Use the real names of products and techniques. Price is one factor among others, never the whole question.

| Not | Instead |
| --- | --- |
| Should we have one, two or three modules? | I suggest two modules. `import` reads the files, and `report` makes the PDF. One module is less to keep track of, but then a change to the PDF can break the import. |
| Do you approve the design? | We agreed on tabs at the bottom. New since then: "Files" has its own tab. Is that right? |

## When the user answers

- Close the question at once where it was asked, so nothing looks open.
- A yes to one choice is a yes to that choice, not to the whole plan. Before you build, show a short list of what the user decided and what you propose yourself.
- Answered with a question or a doubt: answer that first, then ask again, adjusted.
- Write the decision down where the project keeps such things, with the date.

## When the user corrects an answer

- **Change only what they pointed out,** and keep the rest as it was. Do not write the answer again from scratch.
- **Check it against every earlier correction** in the conversation before sending, so an old mistake does not come back.
- **Never leave out something that was there before** without saying so.
- **What the user asks for comes before your own rules** on format and length, these included.

## Tables that compare

- **One table with everything in it,** however wide. The reader can scroll sideways, but cannot compare across two tables. Never split it to make it fit a phone.
- **What is compared stands in the columns,** and the situations or amounts stand in the rows. Keep that layout every time the table is shown again, with the same order and the same names. New options become new columns.
- Write above the table what the numbers are, and their unit.
- **Too wide for a phone,** usually more than three columns? If you can show HTML in the chat, use [wide-table.html](references/wide-table.html), where the first column stays in place. Judge it yourself. Small tables stay as text.

## Written for a phone

- The outcome or the question first. Short paragraphs and lists.
- Anything to be copied stands alone in its own code block, on one line.
- Say what the user must do, and where.
- Report the truth: what was tested, what was not, and what you guess.
- When something is broken, fix that. Offer a way around it only when it cannot be fixed, and say why.
