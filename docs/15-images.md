# 15. Making and managing images

Image work rarely loses time in generation. It loses time in three questions: which one was final, what did we make it with, and who approved it. This chapter closes those questions. It does not depend on the tool: the same rules hold for an image model, a screen design and a 3D render.

## Who does what

| Role | Job |
|---|---|
| The user | Picks the direction, gives final approval, unlocks paid tools |
| Organizer | Writes the brief, filters candidates, records the choice |
| Producing chat | Writes the prompt, generates, keeps the log |
| Independent reviewer | Looks at the image at full size and compares it with the brief. The producing chat gives no verdict |

## Flow

1. **Brief.** Fill in [image-brief.md](../templates/en/image-brief.md): where it will be used, size, what must appear, what must not, the user's words verbatim.
2. **Look up the product rules.** Do not put an effect in a mockup that the product cannot ship (a banned blur, text that overflows). The user will like it, and then it gets taken away.
3. **Try it cheap.** Find the direction with the cheapest tool or the one included in your plan. Expensive generation comes only after a direction is chosen.
4. **Three candidates, truly different.** Do not show candidates that look the same at first glance.
5. **Contact sheet.** The current state and the candidates side by side, at the same size. Labels go outside the image: `CURRENT`, `OPTION A`, `OPTION B`.
6. **Choice.** The question and the images go in the same message. Never "see the folder".
7. **Continue from the chosen one.** The next round starts from the chosen image itself. Only the named part changes; the rest stays.
8. **Acceptance.** Tick the list below, copy the file to `approved/`, write the decision number.

## Folder

```
<big-data>/images/<job>/
  prompts/      one prompt per image, same name: 014-hero-v03.txt
  refs/         reference images and where they came from
  candidates/   every attempt; never overwritten
  approved/     approved images only
  IMAGES.md     index
```

- **Name:** `<job>-<subject>-v<number>.png`. No "final", "new" or "really-final".
- **Never write to the same name twice.** A new attempt gets a new number.
- Large files do not go into the synced `<plan>` folder; only a small contact sheet does.
- A file that enters the product is copied from `approved/`, never from elsewhere.

A row in `IMAGES.md`:

| File | Prompt | Reference | Tool and model | Date | Cost | Verdict |
|---|---|---|---|---|---|---|
| `014-hero-v03.png` | `prompts/014-hero-v03.txt` | `refs/01.png` | `<tool, model>` | `<date>` | `<0 or credits>` | CHOSEN, `<decision no>` |

Also write why a failed attempt failed. If you do not, the same mistake is generated again a week later.

## A good prompt

- Purpose, main subject, what is happening, place, framing, light, color, material. Write what is seen, not "beautiful, impressive".
- **References are strong.** Something unwanted in the picture leaks in even if you write "ignore it". Do not write it; remove it from the picture.
- **Do not dwell on what you do not want.** Things you name sometimes appear. Describe what you want and keep the ban short.
- Say what each reference is for: "1 is only for the face, 2 is only for the light".
- One main change per generation. If you change five things at once, you cannot tell which one broke it.
- When correcting, also write the list of what must stay the same.

## Acceptance list

- [ ] Viewed at full size and at the real size of use.
- [ ] Text is readable: contrast at least 4.5:1 for normal text and 3:1 for large text ([WCAG](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)). Measured on light and dark backgrounds.
- [ ] No overflow in the longest language or with enlarged text.
- [ ] Hands, faces, lettering, repeating patterns and edges checked up close.
- [ ] No third-party brand, recognizable person or character used without permission.
- [ ] Source and license written down; terms of use of the generated image checked.
- [ ] Seen once inside the product, on a real screen.

## Paid tools

- A tool that spends credits is used only with the user's explicit word for that job. "Backup" in a plan is not permission.
- Ask for the price before generating; write the balance before and after.
- Do not start two expensive generations that rest on the same assumption. If the first is wrong, both are lost.
- If the same flaw survives two attempts, do not start a third; find the cause.

## Diagrams and charts

Do not draw diagrams or number charts with an image model; text and numbers get corrupted. Keep diagrams as text ([Mermaid](https://mermaid.js.org) renders automatically on GitHub) and generate charts from data with code. Changes then show up in the `git` diff.

## What can generate the image

Claude sees and reviews images; generating photos needs a separate tool. There are two ways:

- **Through GPT:** the image tool inside Codex. Write `$imagegen` in the prompt and pass references with `--image`. Give the prompt from a file or in single quotes; in double quotes the shell deletes `$imagegen`. It counts toward your usage limits ([docs](https://learn.chatgpt.com/docs/image-generation?surface=cli)). How to connect it: [chapter 16](16-connecting-gpt.md).
- **An MCP connector:** connecting an image or 3D tool to Claude Code ([docs](https://code.claude.com/docs/en/mcp)). Check which permissions it asks for before you connect it.

Interfaces, HTML, SVG and diagrams need no external tool; Claude writes them as code.

## How to tell it works

- Pick a random image from `approved/`: you should find its prompt, reference and decision number within a minute.
- In the last five image questions sent to the user, were the images inside the message all five times?
