# agent-plugins

Skills that make the work of AI agents fit the people it is for.

Work in progress: skills, words and rules still change often.

## Install

In the folder of your project:

```bash
npx skills@latest add ngms-psh/agent-plugins
```

It asks which skills and which agent. To take them all for Claude Code without questions:

```bash
npx skills@latest add ngms-psh/agent-plugins --skill '*' -a claude-code -y
```

The skills are copied to your project. Commit them, and they work for everybody who uses it, in cloud sessions too. Add `-g` to have them in all projects on your own computer instead.

Update:

```bash
npx skills@latest update
```

### As a plugin that can update itself

In Claude Code:

```text
/plugin marketplace add ngms-psh/agent-plugins
/plugin install ngms-skills@ngms-psh
```

Turn on automatic updates once under `/plugin`, **Marketplaces**. Choose either this or `npx`, or you get every skill twice.

## Skills

| Skill | Use it for |
| --- | --- |
| [ui-terminology](skills/ui-terminology/SKILL.md) | What things are **called**. Every text in a UI gets the word that Apple, Google and Microsoft use, looked up in a copy of their own texts. |
| [ui-conventions](skills/ui-conventions/SKILL.md) | Where things **are** and how they **behave**, from what people come to do and how known systems solve it. |
| [decision-walkthrough](skills/decision-walkthrough/SKILL.md) | How the agent **asks** you: one decision at a time, every option spelled out, always a recommendation. |

They work beside the [Better skills](https://github.com/jakubkrehel/skills) for colour, type, layout, motion and accessibility, which win in a conflict. The exception is `better-writing`: use `ui-terminology` instead of it, not both.

They start by themselves when the task calls for them. Name one to be sure: "Use ui-conventions on the settings page."

`ui-terminology` needs `python3` and `curl`. The first time, it downloads 8 MB of texts to `~/.cache/ui-terminology`. Nothing you look up leaves your computer.

## Look a word up yourself

```bash
python3 skills/ui-terminology/scripts/lookup.py "Turn Off" "Disable"
python3 skills/ui-terminology/scripts/check.py path/to/page.html
```

## More

- [data](data/README.md): where the texts come from, who owns them, and how to update them
- Tests: `python3 -m unittest discover tests`

## License

[MIT](LICENSE) for the skills, scripts and word list. It does not cover the texts from Apple, Google and Microsoft in `data`. They belong to their owners, on the terms in [data](data/README.md).

## Thanks

To [better-writing](https://github.com/jakubkrehel/skills) by Jakub Krehel (MIT), for several of the rules about messages, and to [ux-localization](https://github.com/eGlu-dot-app/skills), [translate in Meru](https://github.com/zoidsh/meru/tree/main/.claude/skills/translate) and [lochness](https://github.com/ronyfadel/lochness), for the idea that a word needs evidence.
