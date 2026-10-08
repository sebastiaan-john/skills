# Clarify Copy Reference

Use this reference when the rewrite needs examples, templates, or a deeper UX-writing pass.

## Core Principle

Clear copy helps users succeed. Unclear copy creates frustration, errors, abandonment, and support tickets. Every interface string should help the user understand one of three things:

- What is this?
- What happened?
- What should I do next?

## Error Messages

Error messages should answer:

1. What happened?
2. Why did it happen, if the reason is useful?
3. How can the user fix it or continue?

| Situation | Weak | Better |
| --- | --- | --- |
| Permission denied | `Error 403: Forbidden` | `You don't have permission to view this page. Contact your admin for access.` |
| Generic validation | `Invalid input` | `Email addresses need an @ symbol. Try: name@example.com.` |
| Required field | `Required` | `Enter your email address.` |
| Network issue | `Request failed` | `We couldn't reach the server. Check your connection and try again.` |
| Server issue | `System error encountered` | `Something went wrong on our end. Try again in a few minutes.` |

### Templates

| Situation | Template |
| --- | --- |
| Format error | `[Field] needs to be [format]. Example: [example].` |
| Missing required field | `Enter [what is missing].` |
| Permission denied | `You don't have access to [thing]. [What to do instead].` |
| Network error | `We couldn't reach [thing]. Check your connection and [action].` |
| Server error | `Something went wrong on our end. We're looking into it. [Alternative action].` |

### Error Rules

- Do not blame the user: write `This field is required`, not `You made an error`.
- Do not use humor. Users are already blocked.
- Avoid raw codes unless users need them for support.
- Add examples for strict formats.
- Give a support path when users cannot fix the problem themselves.
- Phrase hints positively (`Use only letters`, not `Don't use numbers or symbols`) and show them before the mistake, not after.
- Avoid "we" in errors; it reads as deflection. `Unable to save. Check your connection and try again.` over `We're having trouble saving.`
- When the same error keeps firing, redesign the interaction instead of rewording the message.
- Cut `Please` from routine instructions and `successfully` from confirmations: `Changes saved`, not `Changes saved successfully`.

## Form Labels And Instructions

| Weak | Better | Why |
| --- | --- | --- |
| `DOB (MM/DD/YYYY)` | Label: `Date of birth`; hint or placeholder: `MM/DD/YYYY` | The label names the data; the hint shows the format. |
| `Enter value here` | `Company name` | Specific labels reduce hesitation. |
| Placeholder-only labels | Persistent label + optional placeholder | Placeholders disappear when users type. |

### Form Rules

- Use clear, specific labels.
- Show format expectations with examples.
- Explain why you are asking when the reason is not obvious.
- Put instructions before or near the field they affect.
- Keep required-field indicators clear and consistent.

## Buttons And CTAs

Never use vague labels when a specific action is available.

| Weak | Better | Why |
| --- | --- | --- |
| `OK` | `Save changes` | Says what will happen. |
| `Submit` | `Create account` | Outcome-focused. |
| `Yes` | `Delete message` | Confirms the action. |
| `No` | `Keep editing` | Explains the alternative. |
| `Click here` | `Download PDF` | Describes the destination. |

### Button Rules

- Prefer verb + object.
- Match the user's mental model.
- For destructive actions, name the destruction.
- Use counts when useful: `Delete 5 items`, not `Delete selected`.
- Use `Delete` for permanent removal; `Remove` suggests something may remain recoverable or detached from a list.
- A confirmation button repeats the consequence, so the dialog is answerable without reading the body: `Delete project` and `Cancel`.
- One vocabulary per flow: `Get started` to enter, `Continue` or `Next` (pick one) to advance, `Done` to finish. Synonyms make users wonder whether the buttons differ.
- Match the input device: `tap` on touch, `click` with a pointer, `select` when both are possible.

## Settings And Toggles

Label a toggle for what happens when it is on. `Send read receipts` lets users infer the off state; `Don't send read receipts` turns the toggle into a double negative.

Link straight to a referenced setting (`Notification settings`) rather than describing the path to it (`Go to Settings > Notifications > Email`).

## Capitalization

Pick title case or sentence case per element type and apply it to every instance. Sentence case is the safer default: calmer, no per-word rules, localizes cleanly. `Save Changes` beside `Discard changes` reads as sloppiness. Store copy in natural case and let CSS `text-transform` handle presentation.

## Help Text And Tooltips

| Weak | Better |
| --- | --- |
| `This is the username field.` | `Choose a username. You can change this later in Settings.` |

Rules:

- Add value; do not repeat the label.
- Answer the implicit question: what is this, why do you need it, or what happens next?
- Keep it brief.
- Link to detailed docs only when the explanation would interrupt the flow.

## Empty States

Empty states are onboarding moments:

1. Acknowledge the empty state briefly.
2. Explain the value of filling it, if useful.
3. Provide a clear next action.

| Weak | Better |
| --- | --- |
| `No items` | `No projects yet. Create your first project to get started.` |

Do not make empty states feel like dead ends.

## Success Messages

| Weak | Better |
| --- | --- |
| `Success` | `Settings saved. Your changes take effect immediately.` |

Rules:

- Confirm what happened.
- Explain what happens next if relevant.
- Keep it brief.
- Match the importance of the moment; celebrate only meaningful wins.

## Loading States

| Weak | Better |
| --- | --- |
| `Loading...` | `Saving your draft...` |
| `Loading...` for a long process | `Analyzing your data. This usually takes 30-60 seconds.` |

Keep the in-progress and done strings parallel, so `Saving changes…` resolves to `Changes saved`:

| State | Pattern | Example |
| --- | --- | --- |
| In progress | Verb in `-ing` plus the object | `Saving changes…`, `Loading invoices…` |
| Done | Object plus past-tense verb | `Changes saved`, `Invite sent to sam@example.com` |
| Failed | What didn't happen, then the next step | `Changes not saved. Check your connection and try again.` |
| Unavailable | Why, and what unlocks it, beside the control | `Add a payment method to publish` |
| Partial | Counts for both outcomes | `9 of 12 files uploaded. Retry 3 failed files` |

Rules:

- Say what is happening.
- Set expectations for long waits.
- Show progress when possible.
- Offer a cancel or escape hatch when appropriate.

## Confirmation Dialogs

Most confirmations are design friction. Prefer undo when the risk is low and reversible.

When confirmation is needed:

- Name the exact action.
- Explain the consequence.
- Use specific button labels.
- Avoid `Are you sure?`, `Yes`, and `No`.

| Weak | Better |
| --- | --- |
| `Are you sure?` | `Delete "Project Alpha"? This can't be undone.` |
| `Yes` / `No` | `Delete project` / `Keep project` |

## Navigation And Wayfinding

| Weak | Better |
| --- | --- |
| `Items` | `Projects` |
| `Things` | `Team members` |
| `Options` | `Settings` |

Rules:

- Use language users understand.
- Avoid internal jargon.
- Make hierarchy clear.
- Use breadcrumbs, current-location markers, or section labels when they improve information scent.

## Voice And Tone

Voice is the product's consistent personality. Tone adapts to the moment.

| Moment | Tone |
| --- | --- |
| Success | Brief and positive: `Done. Your changes are live.` |
| Error | Empathetic and useful: `That didn't work. Check your connection and try again.` |
| Loading | Reassuring: `Saving your work...` |
| Destructive confirm | Serious and clear: `Delete this project? This can't be undone.` |

Avoid cute copy when the user is blocked, stressed, or making an irreversible choice. Data loss and security copy is serious and explicit. Routine actions and settings are neutral and minimal. A deliberate brand voice is not a defect; raise a departure from plain language only when it creates inconsistency, ambiguity, translation risk, or a tone the stakes do not support.

## Accessibility Copy

- Link text must make sense on its own: `View pricing plans`, not `Click here`. Screen-reader users navigate by a list of the page's links.
- A bare `Learn more` fails as soon as two appear on one page. Suffix each: `Learn more about exports`.
- Icon buttons need accessible names such as `aria-label="Close dialog"`.
- Form errors should be associated with their fields.
- Alt text should describe the information conveyed by the image.
- Use empty alt text for decorative images: `alt=""`.
- Do not rely on color-only copy like `Fix the red fields`.

## Translation-Friendly Copy

Translated strings grow, and short ones grow proportionally more, so a one-word button label is the riskiest text on the screen. Room for it is `interface`'s concern (`max-width`, `min-height`, wrapping rows); the string itself is yours.

Rules:

- Keep full sentences as single strings; word order varies by language. Never assemble `"You have " + n + " new messages"` or pick a suffix with `n === 1 ? "" : "s"`. Many languages have more than two plural forms, so write one ICU message with a plural argument, which most i18n libraries read:

  ```text
  inbox.count = {count, plural,
    =0 {No new messages}
    one {# new message}
    other {# new messages}
  }
  invite.sent = {name} invited you to {project}
  ```

  `=0` matches zero exactly; `one` and `other` are plural categories, and a translator adds `few` or `many` where the language needs them. Without a library, pick the category with `new Intl.PluralRules(locale).select(count)`.
- Never hand-build a number, date, or list. Pass the user's locale to `Intl`:

  | Value | Call | `en-US` output |
  | --- | --- | --- |
  | Currency | `new Intl.NumberFormat(locale, { style: "currency", currency: "EUR" })` | `€4,320.00` |
  | Date | `new Intl.DateTimeFormat(locale, { dateStyle: "medium" })` | `Jun 30, 2026` |
  | Relative time | `new Intl.RelativeTimeFormat(locale, { numeric: "auto" }).format(-1, "day")` | `yesterday` |
  | List | `new Intl.ListFormat(locale, { type: "conjunction" })` | `Ana, Ben, and Cy` |

- Give translators context about where each string appears.
- Avoid unexplained abbreviations.
- Prefer `5 minutes ago` over `5 mins ago`.
- Keep variables clear and named.

## Terminology Consistency

Pick one term and stick with it.

| Inconsistent | Consistent |
| --- | --- |
| `Delete` / `Remove` / `Trash` | `Delete` |
| `Settings` / `Preferences` / `Options` | `Settings` |
| `Sign in` / `Log in` / `Enter` | `Sign in` |
| `Create` / `Add` / `New` | `Create` |

Build a terminology glossary when a product area repeats important nouns and actions. Variety creates confusion.

## Redundancy Check

Say it once, clearly.

- If the heading explains it, the intro may be redundant.
- If the button is clear, do not explain it again.
- If the error gives a fix, avoid a second sentence that repeats the same fix.

## Final Review Checklist

- Is the primary message obvious?
- Is the next action clear?
- Is the wording specific without being verbose?
- Does the tone match the user's mental state?
- Does terminology match nearby UI?
- Are labels persistent and accessible?
- Do links and icon buttons make sense without visual context?
- Will translated copy have enough room?
- Did you remove jargon, blame, vague buttons, and unnecessary humor?
