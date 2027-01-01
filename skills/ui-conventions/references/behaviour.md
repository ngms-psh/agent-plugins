# Behaviour people expect

## Getting back

- **One way back per page, at the top left.** It goes one step back, never to the start. The phone's or the browser's own Back does the same.
- No "Back", "Back to the list" or "Close" among the page's own buttons. Those buttons do something **to the thing** on the page, such as Share and Delete. Back does not.
- A page where something is edited has Cancel and Save. Cancel is then the way out, so that page has no Back as well.
- A pop-up or a sheet has one way to close it: "Cancel" when there is something to choose, otherwise "Done" or "OK".
- When a way back is added for all pages at once, remove the ones the pages already had.

[Apple](https://developer.apple.com/design/human-interface-guidelines/toolbars), [Google](https://developer.android.com/guide/navigation/principles) and [Microsoft](https://learn.microsoft.com/en-us/windows/apps/develop/ui/navigation/navigation-history-and-backwards-navigation) all have it at the top.

## Forms and saving

- Use **Save** when several fields belong together or a half-finished value does harm: an address, a login, a connection. Use **no button** when each choice stands alone: a switch, a volume, a theme. Do not mix the two in one group.
- Save is grey until every required field is valid **and** something differs from what is saved. It turns grey again after saving, and when the change is undone by hand.
- This is a choice. `better-accessibility` keeps Save active and shows the errors when it is pressed. A grey button cannot explain itself, so where Save is grey, the page must show what is missing: required fields are marked, and a field with a wrong value says so when the person leaves it. Where the user or the project wants an active Save, follow `better-accessibility` all the way.
- While it saves, the button keeps its word and shows a spinner beside it. A second press must not send twice.
- When it fails, the fields keep what was typed, and a pop-up says so. See "Errors".
- Never check a field at each key press. Once it is marked wrong, clear the mark as soon as it is right.
- Leaving with unsaved changes asks: "Discard changes?"

## Errors

Where an error is shown depends on what it is about. It never stands as a line between settings, because it is not a setting, and nobody can tell what it belongs to.

| What happened | Show it |
| --- | --- |
| What was typed in a field is wrong | Under that field, and mark the field |
| Something the person just asked for failed, such as Save | In a pop-up over the page, with "Try Again" and "Cancel" |
| Something is wrong as long as it lasts, such as no connection | As one line at the top of the page, gone by itself when it is over |
| One item in a list failed | On that item's row |

- Use a pop-up only when the person must know now or choose. It interrupts, so never use one for good news or for what they did not ask for.
- After the pop-up, the page is as it was, with everything typed still there and Save active.
- "OK" is the button only when there is nothing to choose.

This is what the systems do: [Apple](https://developer.apple.com/design/human-interface-guidelines/alerts) uses alerts for a problem with something to do about it, [Google](https://m1.material.io/patterns/errors.html) for an error that blocks what one is doing, and [Microsoft](https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/dialogs-and-flyouts/dialogs) shows errors about a field on the page and not in a dialog.

## Switches

- On and off take effect at once.
- A switch that controls a whole page is at the top. It is called "Use" and the name, and everything under it is grey and locked while it is off. What was set stays visible and comes back.
- A switch that controls one thing stands on its row and greys only what depends on it.
- If turning something on needs more information, ask for that first. Do not show "On" before it works.
- Something that is locked says why, in a few words.

## Passwords and keys

- A saved password shows as dots. Leaving it alone keeps it, and typing replaces it.
- A new key that can be seen only once says so, next to a Copy button.
- Never put a saved secret back in the page where it can be read.

## Status

- One word and a colour: "On" with a green dot. Never colour alone, because some people cannot see the difference.
- Show the real state, read again after a change, not the one you hope for.
- Things that take time say so: "Starting…", and how long when it is more than a few seconds.
- The button next to a status is the next step: "Off" has "Turn On".

## Deleting

- Delete stands apart from the other buttons, at the bottom of the page or behind a menu, and is red.
- What can be taken back happens at once and offers Undo, or goes to Recently Deleted.
- What cannot be taken back asks first, with the verb on the button: "Delete", not "Yes".

## Lists

- The row shows the name and the one thing one compares by. The rest is one tap in.
- The whole row can be tapped. Add is at the top right or as the last row, the same place everywhere.
- An empty list says what belongs there and offers Add.

## Touch

- Aim for 44 by 44 points for everything that can be tapped ([Apple](https://developer.apple.com/design/human-interface-guidelines/accessibility)).
