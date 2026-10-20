"""Narration timing and type for explainer videos.

Subclass `Explainer` and wrap each beat's animations in `with self.beat("id"):`.
The beat starts its voice clip and subtitle, and on exit waits until the clip has
finished, so audio and picture stay in sync by construction. Inside a beat,
`self.cue("word")` waits until the narration reaches that word, so a motion lands
on the word that names it, and `self.sfx("error")` plays a library sound now.

Beats come from voice/beats.json, which audio.py writes in the working directory.
"""

import json
import sys
from contextlib import contextmanager
from pathlib import Path

import manimpango
from manim import GREY_B, WHITE, MovingCameraScene, RoundedRectangle, Text, VGroup

from audio import SOUNDS, sound_path, word_key

__all__ = ["Explainer", "label", "code", "node", "SERIF", "MONO"]

BEAT_TAIL = 0.35


class Explainer(MovingCameraScene):
    """A scene with narrated beats. `self.camera.frame` can pan and zoom."""

    def setup(self):
        super().setup()
        self._beats = _load_beats()
        self._played: list[str] = []
        self._current: dict | None = None
        self._start = 0.0

    @contextmanager
    def beat(self, beat_id: str):
        """Play one narrated beat. Yields the clip duration in seconds."""
        beat = self._beats[beat_id]
        if beat_id in self._played:
            raise ValueError(f"beat {beat_id!r} played twice")
        self._played.append(beat_id)
        self._current, self._start = beat, self.time
        self.add_sound(beat["audio"])
        self.add_subcaption(beat["text"], duration=beat["duration"])
        yield beat["duration"]
        rest = self._start + beat["duration"] + BEAT_TAIL - self.time
        if rest > 0.01:
            self.wait(rest)
        self._current = None

    def cue(self, word: str, nth: int = 1):
        """Wait until the current beat's narration starts `word` (its nth occurrence)."""
        if self._current is None:
            raise ValueError("cue() outside a beat")
        starts = [w["start"] for w in self._current["words"] if w["word"] == word_key(word)]
        if len(starts) < nth:
            spoken = " ".join(w["word"] for w in self._current["words"])
            raise ValueError(f"{word!r} x{nth} not in beat {self._current['id']!r}: {spoken}")
        rest = self._start + starts[nth - 1] - self.time
        if rest > 0.01:
            self.wait(rest)

    def sfx(self, name: str, gain: float = -10):
        """Play a library sound (see audio.SOUNDS) at the current time, `gain` dB from full level."""
        if name not in SOUNDS:
            raise ValueError(f"no sound {name!r}; the library has {sorted(SOUNDS)}")
        self.add_sound(str(sound_path(name)), gain=gain)

    def tear_down(self):
        order = list(self._beats)
        if self._played != order:
            missing = [b for b in order if b not in self._played]
            raise ValueError(f"beats played {self._played}, narration order {order}, missing {missing}")


def _font(preferred: str, fallback: str) -> str:
    if preferred in manimpango.list_fonts():
        return preferred
    print(f"explainer: font {preferred!r} missing (brew install --cask font-computer-modern); using {fallback!r}", file=sys.stderr)
    return fallback


SERIF = _font("CMU Serif", "Georgia")
MONO = _font("CMU Typewriter Text", "Menlo")


def label(text: str, size: float = 36, color=WHITE, **kwargs) -> Text:
    """Prose label in Computer Modern. Keep it to a few words; the narration explains."""
    return Text(text, font=SERIF, font_size=size, color=color, **kwargs)


def code(text: str, size: float = 32, color=GREY_B, **kwargs) -> Text:
    """Identifier, path, or code line in the typewriter face."""
    return Text(text, font=MONO, font_size=size, color=color, **kwargs)


def node(text: str, color, width: float = 3.2, height: float = 1.1) -> VGroup:
    """A component, service, or actor: rounded outline with its name inside."""
    box = RoundedRectangle(width=width, height=height, corner_radius=0.15, stroke_color=color, stroke_width=4)
    name = code(text, color=color)
    name.scale_to_fit_width(min(name.width, width - 0.4))
    return VGroup(box, name.move_to(box))


def _load_beats() -> dict[str, dict]:
    manifest = Path("voice/beats.json")
    if not manifest.exists():
        sys.exit("no voice/beats.json: run audio.py plan, generate through Executor, then audio.py collect")
    return {b["id"]: b for b in json.loads(manifest.read_text())}
