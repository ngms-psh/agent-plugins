---
name: ui-conventions
description: Decides where things belong in a user interface and how they behave, from what the person is trying to do and how well-known systems solve it. Use before designing or changing a menu, navigation, settings page, form or screen, also when the change is small, when something new needs a place, and when people cannot find something or a page has grown messy.
---

# UI conventions

People spend most of their time in other systems, so they expect yours to work the same way ([Jakob's Law](https://lawsofux.com/jakobs-law/)). They look for a thing where they would look on their phone. They do not know your data model, and they should not have to.

**Place things by what the person is about to do, never by how the data is stored.** This is decided before anything is drawn.

## Together with other skills

| Question | Skill |
| --- | --- |
| Where does it belong, and what do people expect it to do? | this one |
| What is it called, and what does the message say? | `ui-terminology` |
| How does it look and move, and can everybody use it? | The project's design skills, such as [`better-layout`, `better-colors`, `better-typography`, `better-ui`, `better-motion` and `better-accessibility`](https://github.com/jakubkrehel/skills) |

Use this one first, because there is no point in polishing a thing in the wrong place. Then start the design skills that fit the change, before you show a picture.

**When a design skill says something else, it wins**, unless the user has decided otherwise. The one known case is the grey Save button, see [references/behaviour.md](references/behaviour.md). Show the user any other conflict you find. Never settle it in silence.

## Steps

### 1. What is the system for?

Write two sentences: who it is for, and what it does for them. This is the **foundation**. It comes first in the UI and is never one row among others.

*Example: a system is built to help one person who never signs in. In the data model that person is a user like the rest. To everybody who opens the settings, that person is the reason the system exists, so they stand at the top of Settings, as your own name does on a phone, and not in the list of users.*

The foundation is often not a person. In a system for a greenhouse it is the greenhouse. A name belongs at the top only when it is the reader's own account, or the person the system exists for. Anybody else is found under "Users".

### 2. What do people come to do?

List the tasks as the person would say them, with how often and how much depends on it:

| I want to ... | How often | If it goes wrong |
| --- | --- | --- |
| see if it is running | every day | serious |
| change the phone number | once a year | serious |

Ask the user when you do not know the tasks. Do not derive them from the tables or the API.

### 3. What does each thing affect?

Before you propose a place, write for each setting what it affects **and what it does not**. Read it in the code or the documentation, never from its name:

| Setting | Affects | Does not affect |
| --- | --- | --- |
| Quiet hours | the doorbell's chime | alerts on the phone, other sounds |

Its home is **the narrowest place that covers everything it affects**. A group is a promise: a row under "Notifications" is read as true for all notifications. Quiet hours that silence only the doorbell stand with the doorbell, however much the name sounds like "Notifications".

- **What uses a thing is not part of it.** Three shops that take the same payment card each have their own page. The page for the card holds only the card.
- **If the right place does not exist, create it.** Never borrow a page because it is already there.

The table also shows when the name is wrong. If people must guess what a setting covers, let the place or the label tell them.

### 4. Where do known systems put it?

For each task, find two or three systems the person already uses that have the same task, and write down where it is there: the path, and what it stands next to. Use the phone's own Settings first, then well-known apps of the same kind. Look it up in their help pages or documentation. Say so when you rely on memory.

[references/placement.md](references/placement.md) has common things and their usual place.

**Before the first drawing, show the user real examples:** two to four pictures of the same kind of page or field in known systems, and the well-used component for it, such as the one in Apple's, Google's or Microsoft's design system. Give each a link, and one line on what you would take from it. Look at which kind of component they chose, not only where it stands: a table, a list, a stepper, a number field with its unit. Draw the page after that, built on what the examples share.

- Use an existing, well-used component, from the library the project has or from a known one. Write your own only when none fits, and say why. A new library is the user's choice: say what it costs in size, build steps, security and upkeep.
- Three variants you made up are not a comparison. They only show what you could think of.
- When you cannot get a picture, give the link, say what the page shows, and say that you have not seen it.

### 5. Make the structure as plain text

Write the menu as an indented list with names only, before any design:

- Each thing has **one home**. Needed in two places? One page with two ways in, never two copies.
- Group by task, and name a group by what is in it. A group called "General", "Other" or "Advanced" comes last and only when something truly fits nowhere else.
- Order by importance and frequency, not by alphabet or by the order it was built.
- What belongs to one task stays with that task. Settings hold what applies to everything and is changed rarely.
- 5 to 7 groups at the top and about 10 rows on a page is plenty. More than 15 rows need a subpage.
- Everything on a page about one thing concerns that thing.
- **A row that opens a page does not also have that page's fields further down.** The password for Wi-Fi is found behind "Wi-Fi", not under the whole list.
- **A page of settings holds only settings.** Errors and other messages are shown as [references/behaviour.md](references/behaviour.md) says under "Errors".
- **A row explains itself.** Somebody who sees it for the first time knows what it is and why it is there. A lone name or number needs a label, or it is in the wrong place. A phone number for alerts belongs under "Notifications", not under the person who has it.

**Then imagine ten more of the same kind**: ten more services, devices or users, each with its own settings. If a page would turn into a long mix of unrelated things, choose another structure now, while it is cheap. Plan the place for all of them, but build only what is needed today.

### 6. Test the structure

Take the tasks from step 2 and find each one in the plain list, using the names alone. Write the tasks **without the words in the menu**: "You have a new phone number", not "Change phone number".

A fresh agent that has not seen the reasoning can do a rough test: give it only the list and the tasks, and ask where it would look first. It is not a person. Say that it was a rough test, and recommend two or three real people when much depends on it.

Done when every task is found at the first try, or the exception is explained to the user.

### 7. Look at each finished page

Do this for every page you build **or change, also when the change is small**, such as a new word or a row removed. Open the page as it is shown, with what the frame around it adds: top bar, tabs, menu. The source of one page does not show that. List every control and what it does:

| Control | Does |
| --- | --- |
| ‹ Back, in the top bar | goes to the list |
| Share | shares the photo |
| Back to list, under Share | goes to the list |

- **Two controls that do the same: remove one.** Keep the one that is where known systems have it. Here the lower one goes.
- **A strange word can be a sign that the control should not be there.** Ask whether it is needed before you give it a better name.
- Every control left belongs to the task of the page.

**Then use the page, do not only look at it.** Do the whole task by tapping and typing, on the smallest phone and with as many entries as there can be in real life, such as 200 accounts and not the 3 in the test data. Take a picture after each tap: of the open list, with the keyboard up, while it loads, with no matches, after an error. A picture of the page at rest does not show what happens when somebody taps. If a tap reloads the page, moves what one was looking at, or gives a long list to scroll through, fix it before the user sees it.

### 8. Show it

**"It stays where it is" is a valid result.** A move needs evidence that people look elsewhere: a failed task in step 6, a known system that has it there, or the user's own words. That another group also sounds right is not evidence.

With every picture or proposal, write one line for each thing that is new or moved: what it affects, why it stands there, and what happens to the page when ten more come. Name the example it builds on. If you cannot write that line, you skipped step 3, 4 or 5, so go back before you show anything.

Show "Now" beside "Proposal", in one and the same state. For each thing that moves, say in one line which known system has it there. Defend only what **differs** from known systems: a departure needs a reason the person would agree with.

When the user says that a place is wrong, go back to step 3 and check what the thing affects. Do not offer the next group that sounds right.

Keep to small changes, unless the user asked for a fresh start.

## Behaviour people expect

Follow [references/behaviour.md](references/behaviour.md) for the way back, forms, errors, choosing from a list, switches, saving, passwords and deleting. In short:

- **One way back**, at the top left, and never another one among the page's buttons.
- **Save** is grey until every required field is valid and something has changed. Then it is clearly active.
- **A switch** works at once and has no Save.
- **A main switch that is off** makes everything under it grey.
- **A saved password** shows as dots, never as an empty field.
- **Nothing typed is lost** when saving fails.
- **Choosing from a list that can grow** is a field one types in, with the matches under it. Never a long list on the page.

## Signs that it grew instead of being designed

- The menu has the same names as the tables or the modules.
- The same thing can be changed in two places.
- Two buttons on a page do the same, such as two ways back.
- A page repeats in one box what another box says.
- The most important thing on the page is not at the top.
- A page holds settings for other things that only happen to use it.
- A setting stands in a group that is wider than what it affects.
- A group has one row, or a name that could hold anything.
- Something rarely used takes the most space.
