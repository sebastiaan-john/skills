---
name: explainer-video
description: Make a narrated 3Blue1Brown-style video that explains a PR, issue, bug, or agent answer.
disable-model-invocation: true
argument-hint: "PR, issue, or answer to explain"
---

# Explainer video

Turn a change or an explanation into a narrated Manim video in the 3Blue1Brown style. The video is a **lesson**: a viewer who knows the product as a user, and nothing of its code, comes away able to explain the problem, its cause, and the fix. The deliverable is `explainer.mp4` with a voice track and an `explainer.srt` beside it.

`SKILL_DIR` is the directory holding this file. Work in a fresh session directory named `explainer-<slug>-<date>` under the scratch location your instructions name, else under `$TMPDIR`. Write nothing into the repo being explained. The toolchain is `uv`, `ffmpeg`, the Computer Modern font (`brew install --cask font-computer-modern` once), Apple silicon for Whisper, and an Executor connection to ElevenLabs: an OpenAPI integration added from the URL `https://api.elevenlabs.io/openapi.json`, with base URL `https://api.elevenlabs.io` and the API key in the `xi-api-key` header. Refreshing the integration re-fetches the spec. `uv` fetches Manim and Whisper on first use. There is no LaTeX, so set all text with the helper's `label` and `code`, never `Tex` or `MathTex`.

## 1. Understand the subject

Read the source: `gh pr view <n> --json title,body` and `gh pr diff <n>` for a PR, `gh issue view` or the tracker's connector for an issue, the conversation or pasted text for an answer, the branch diff for "this". Then read the code itself, even when the source is an agent's answer that already explains it. A summary you could not trace in code turns into a video that only restates jargon.

Done when you can answer, from the code, each **why** a viewer will ask: why the mechanism exists at all, what it protects, why the failing part behaves as it does, and what the fix changes. Write the **claim**: one sentence naming what goes wrong, why, and what the change does. Every on-screen fact traces to the diff, the code, or the issue. A number the source reports but you could not confirm appears attributed ("in the logs"), never as your own finding.

## 2. Write the lesson

Order the beats the way a teacher would:

1. The symptom, in the words the viewer saw it, ending on the question the video answers.
2. Why the mechanism exists: show the failure it prevents, concretely, with small numbers. A lock gets a lost update, a cache a stale read, a queue an overload.
3. The mechanism as a **concrete object** that moves: a lease is a key handed between requests, a ledger is an account book, a queue is a line of people. Name the code term once ("a single key, called the lease"), then keep the concrete word.
4. Only then an abstract chart (a timeline, a graph), with one beat that says what its marks mean.
5. The cause, one actor at a time, each with its why.
6. The fix as a rule in one sentence, then each change as a transformation of the same picture.
7. The result, the cost, and a one-line recap the viewer could repeat.

Introduce every term before using it, one new idea per beat. Aim for 60 seconds, about 170 words at the default voice speed; an issue with several causes may run to 90. Cut side details (secondary actors, extra fixes) before cutting a why, and merge beats rather than speed up the animation. `references/visual-language.md` maps common software problems to concrete objects and pictures.

Write `narration.txt` in the session directory, one beat per line as `id: spoken text`; the voice speaks about 3.3 words per second at the default tempo, and animations that run past their line add roughly 10 percent. Write speech, as you would say it to a colleague: "get operation", not `get_operation`, and no symbols or markdown. Exact identifiers belong on screen in the mono font.

**Teach-back gate.** Before any animation, give a fresh subagent only `narration.txt` and this brief: "You use the product but know nothing of its code. Explain the problem, cause, and fix in your own words; list every term you had to guess, every unanswered why, and anything that looks wrong." Revise the narration and run a new subagent until its explanation matches the claim and it lists nothing that matters. A subagent that already saw the code or an earlier draft cannot judge.

## 3. Generate the voice and sounds

Voice, sound effects, and music all come from ElevenLabs through Executor; `tools/audio.py` owns the local side. List the voice clips (`eleven_v4`) and library sounds not yet cached:

```bash
uv run -q --script "$SKILL_DIR/tools/audio.py" plan narration.txt   # --voice <id>, --speed <x> (local tempo, default 1.15)
```

Every printed request is `{file, tool, args}`. Run one `execute` that makes each call and emits its audio as a file:

```ts
const requests = /* the printed JSON */;
const [hit] = (await tools.search({ query: "elevenlabs text to speech full with timestamps", limit: 1 })).items;
const base = hit.path.split(".").slice(0, 3).join(".");  // the ElevenLabs connection
for (const r of requests) {
  const res = await tools[`${base}.${r.tool}`](r.args);
  if (!res.ok) return { failed: r.file, error: res.error };
  const b64 = res.data.audio_base64;  // speech answers JSON; sounds and music answer a file
  const file = b64 ? { _tag: "ToolFile", encoding: "base64", data: b64, byteLength: Math.floor((b64.length * 3) / 4) } : res.data;
  emit({ ...file, name: r.file, mimeType: "application/octet-stream" });
}
return requests.length;
```

Each emitted file comes back as a saved path, in request order. Executor may pause each call for approval; invoking this skill authorizes the video's generation calls, so resume with `accept`. Then collect the paths:

```bash
uv run -q --script "$SKILL_DIR/tools/audio.py" collect narration.txt <saved paths, in order>
```

`collect` converts voice clips to WAV, times every word with Whisper, and writes `voice/beats.json`; sounds go to the shared library (`~/.cache/explainer-video`, or `$EXPLAINER_LIBRARY`) and are reused by later videos. It lists any beat where Whisper heard different words than the narration says: a mispronounced name or a garbled line. Respell that line so it reads the way it should sound, then plan, generate, and collect again; unchanged lines stay cached. When Executor or its ElevenLabs connection is missing, stop and name what is missing.

## 4. Write the scene

Write `scene.py` in the session directory:

```python
from manim import *
from explainer import *

class Video(Explainer):
    def construct(self):
        with self.beat("symptom"):
            self.play(Create(card[0]), Write(card[1]), run_time=1)
            self.cue("busy")  # wait until the narration says "busy"
            self.play(Write(error), run_time=1.2)
        ...
        self.wait(1.2)  # hold the resolved final frame
```

`with self.beat(id)` starts that beat's clip and subtitle, and on exit waits until the clip has finished, so sound and picture cannot drift. Play every narration id once, in file order; the helper raises otherwise. `self.cue(word)` waits until the narration reaches that word, so each motion starts as the voice names it. Finish a beat's motion before its clip ends so the result sits still for a moment.

`self.sfx(name)` plays a library sound (`pop`, `whoosh`, `tick`, `error`, `success`) at that moment. Sound marks an event the narration names: `error` on a failure, `success` when the fix lands, `tick` on a handoff, `whoosh` on a scene change. Roughly one per beat at most; a sound on every motion is noise. The helper also exports `label` (Computer Modern serif), `code` (typewriter), and `node` builders; `self.camera.frame` pans and zooms. `references/visual-language.md` holds the 3Blue1Brown look, pictures for common software problems, and Manim pitfalls; read it before the first draft.

## 5. Render a preview and look at it

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$SKILL_DIR/tools" uv run -q --python 3.12 --with "manim>=0.21" manim -ql --disable_caching scene.py Video
ffmpeg -v error -y -i media/videos/scene/480p15/Video.mp4 \
  -vf "fps=1/3,scale=480:-1,tile=5x6:padding=4:color=white" -frames:v 1 sheet.png
```

Read `sheet.png`. To inspect one moment, extract it with `ffmpeg -ss <seconds> -i <video> -frames:v 1 f.png`. Check for:

- text overlapping text, arrows crossing labels, and content clipped at the frame edge
- elements that linger after their beat, and empty or near-empty frames
- whether the frames, read in order with the sound off, still tell the claim

Fix and re-render. Done when a fresh sheet shows no collisions and reads in order.

## 6. Render, score, and deliver

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$SKILL_DIR/tools" uv run -q --python 3.12 --with "manim>=0.21" manim -qh --fps 30 --disable_caching scene.py Video
OUT=media/videos/scene/1080p30
uv run -q --script "$SKILL_DIR/tools/audio.py" music "$OUT/Video.mp4"   # --prompt to change the mood
```

Generate the printed music request with the same `execute` loop, then mix it in:

```bash
uv run -q --script "$SKILL_DIR/tools/audio.py" score "$OUT/Video.mp4" <saved music path> explainer.mp4
command cp -f "$OUT/Video.srt" explainer.srt
ffprobe -v error -show_entries stream=codec_type,duration -of compact explainer.mp4
```

`score` fades the music in and out, ducks it under the voice and sound effects, and normalizes the mix to -16 LUFS. Confirm a video stream and an audio stream whose durations agree within two seconds.

Put the video in the chat so a remote reader can play it. In T3 Code, call `t3_attachment_prepare_upload` with the file's exact byte size, POST the bytes to the returned `relativeUrl` on the T3 server's local origin, then send it with `t3_thread_send_attachments`. Elsewhere, upload it where hosting is already authorized; a local file path is only a deliverable when the reader is at that machine. Reply with the claim, the length, and anything kept off screen as unverified.
