---
name: explain
description: Lesson that builds understanding of a concept, result, or paper from the ground up. Use when the user asks to understand a topic in depth; `how` covers a repo's own code.
argument-hint: "topic, paper, or result"
---

# Explain

Write a **lesson**: a text the reader goes through once, top to bottom, and finishes able to explain the idea to someone else. The reader is a sharp programmer who remembers early high-school math and has never studied this field, unless the user names another reader. Make the lesson easy by removing prerequisites and keep every claim true, so the reader gets the real mechanism in plain words.

Work in a fresh directory under the scratch location your instructions name, else under `$TMPDIR`. It holds `notes.md` for steps 1 to 3 and `lesson.md` for the draft.

## 1. Find the crux

Read what the user pointed at (a paper, a link, a thread). For a recent result, or any claim you cannot state with confidence, check primary sources and note its status: proven, claimed, or disputed.

Write the **crux** into the notes: the one idea the rest of the topic exists to support, in one or two sentences made of words the reader already knows. Done when a specialist would call the crux true and the reader could repeat it.

## 2. Build the ladder

A **ladder** is the ordered list of ideas that takes the reader to the crux. Each **rung** adds one idea and stands only on the rungs below it. The bottom rung is the question the topic answers, posed so the reader wants the answer.

Write three ladders into the notes, one line per rung, each from a different bottom rung: a puzzle the reader can try, the problem that forced the idea into existence, and the simplest special case. Keep the ladder with the fewest rungs.

Done when every term a rung uses is everyday language or was introduced on a lower rung, and removing any rung breaks one above it. History, people, and special cases that fail the second test come out.

## 3. Choose the running example

Add a table of candidates to the notes, one from each setting: a game or puzzle, money, a physical object, software the reader uses, and the smallest case inside the field itself. Give each a column per test, and a last column listing the rungs it would add to the ladder as setup.

- **Small.** The reader can check its numbers in their head.
- **Faithful.** It works by the topic's own mechanism, so what the reader learns from it stays true of the topic. A candidate that only resembles the topic fails.
- **Far-reaching.** It carries several rungs, ideally the whole ladder.

The **running example** is the candidate that passes all three tests and adds the fewest rungs. A rung it cannot carry gets its own small, faithful example.

## 4. Write the lesson

- Open with the crux, and for a result its status.
- One numbered section per rung. The heading states the rung's idea as a full sentence ("Every whole number is built by multiplying primes"), so the headings alone read as the argument. Below it, one short paragraph: the idea, then the example showing it with its numbers. A rung that outgrows its paragraph is two rungs.
- Introduce a field term once, on the rung where its idea arrives, attached to the plain description ("this sum is called the zeta function"). A thing no later rung mentions again stays unnamed.
- Write a formula only when a later rung calculates with it. Otherwise say in words what it does.
- For a result, follow the ladder with why it matters, why it was hard, and how it was done, each standing on rungs already laid.
- Close with **what this leaves out**: each place the lesson's picture is simpler than the full one, in one sentence of the lesson's own vocabulary, and any fact you could not verify.

Every sentence states a rung's idea, shows it in the example, or leads to the next rung.

## 5. Teach-back

Give a fresh subagent only `lesson.md` and this brief, with the reader swapped for the one the user named: "You are a programmer who remembers early high-school math and has never studied this topic. Read the text once, top to bottom. Then explain its main idea in your own words, and list every term used before it was explained, every step you had to take on faith or reread, every why left unanswered, and every sentence you could have skipped and still followed the rest."

Cut the sentences the reader could skip. For each stumble, fix the rung: reorder it, swap its example, or drop the term. Add a sentence only when none of those works. Repeat with a new subagent until its explanation matches the crux and its list holds nothing a rung should have answered. A subagent that saw the notes or an earlier draft cannot judge.

Reply with the lesson alone.
