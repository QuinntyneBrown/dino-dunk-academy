# Speak, replay and fill the arena with sound

## Overview

Speech carries the game for a child who cannot read yet. Every instruction, question, hint and reward is spoken in one warm voice and can be replayed. Crowd, court and music sounds surround the speech without hiding it.

An *utterance* is a spoken line: a list of clips, its caption and the same words as text. A *fallback* is what the game uses when a clip fails: first the browser's own English voice, then the caption and picture alone.

## Description

### Components

- **`Narrator`** — speech queue of one. New speech stops the old line.
- **`SoundBoard`** — effects, crowd and music, with one gain for each group.
- **`AudioEngine`** — adapter over one `AudioContext`. It decodes, schedules, ducks and suspends.
- **`BrowserSpeech`** — adapter over `speechSynthesis`, used only as a fallback.
- **`CaptionBar`** — shows the caption of the current utterance when one is needed.
- **`captionNeeded`** — pure function. It is true when a parent turned captions on, voice volume is zero, sound cannot start or the line could not be spoken.
- **`numberToClips`** — pure function that turns a number into clip identifiers.
- **`scripts/make-voice.mjs`** — contributor tool that makes, trims and levels clips. It never runs in the build or the game.

### Interfaces

```ts
interface Utterance { clips: ClipId[]; caption: string; spoken: string; hiddenWord?: string }
interface SpeechPort {
  play(u: Utterance, volume: number): SpeechHandle;      // stop(), ended: Promise<'ended' | 'stopped' | 'failed'>
}
interface SoundPort {
  unlock(): void; effect(id: SoundId, atMs?: number): void; ambience(id: SoundId | null): void;
  setVolumes(v: Volumes): void; duck(on: boolean): void; suspend(): void; resume(): void;
}
```

Tests replace both ports with in-memory versions. Play code never touches `AudioContext` or `speechSynthesis`.

### Voice source

The design selects Kokoro-82M, an open text-to-speech model, with the voice `af_heart`. Its [model card](https://huggingface.co/hexgrad/Kokoro-82M) states an Apache 2.0 licence and was read on 31 December 2026. Section 4 of that licence permits redistribution. The accent is American English, which L2-035 allows as neutral North American.

| Point | Consequence |
| --- | --- |
| The [voice notes](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) warn of weakness on short utterances | `make-voice` speaks each word inside a carrier sentence and cuts it out. A person listens to every word |
| Some words need another pronunciation | `content/pronunciations.json` holds a phoneme override |
| A word still sounds wrong | A contributor records it, and the register names the speaker and consent |

The model revision is pinned by its full commit identifier in the licence record. The record also keeps the licence text.

### Clip format and size

Clips are mono MP3 at 48 kbit/s, which every supported browser decodes. Loudness is -18 LUFS for voice, and -24 LUFS or lower for effects and music. Peaks stay below -1 dBTP. The estimate is 3 700 s of speech, or about 22 MB. The build measures the real size.

### Behaviour rules

- One `AudioContext` exists for each page load. The first tap unlocks it.
- Speech lowers music and crowd by 12 dB within 50 ms and restores them over 300 ms.
- Replay uses decoded audio kept in memory, so it starts within 300 ms.
- When the page is hidden, the context suspends and play pauses. A large play picture resumes both on a tap.
- Number speech joins clips for 0 to 19, tens, "hundred" and "thousand", which covers 0 to 10 000.

### Data

Clips are named by content hash. The chunk for each league lists only its own clips. Volumes come from the settings.

### Failure handling

| Failure | Response |
| --- | --- |
| Clip missing, damaged, or not started after 2 s | `BrowserSpeech` speaks `spoken` with an installed English voice |
| No English voice, or browser speech fails | The caption appears beside the picture, even with captions off; play continues |
| A spelling word has neither voice nor picture | The screen asks for another word and records no miss |
| `AudioContext` cannot start | All sound is skipped, and captions appear for the session |

A late clip that arrives after the fallback started is kept for replay and does not interrupt.

### Security

Clips load only from the game's own folder. Browser speech uses a voice with `localService` true, so no text leaves the device. A browser that offers only remote voices is treated as having none.

### Test design

`AudioProbe` is an init script that records starts, stops, gains and browser speech calls. `CaptionBar` is a component object used by every page. Specs abort or corrupt clips with `page.route`, and remove voices by replacing `speechSynthesis`. Content tests decode every clip with `ffmpeg` and measure length, silence, loudness and peak. They run one league to a process.

### Dependencies

A contributor needs Python, the model and `ffmpeg` to make clips. Players and the build do not. The content tests need `ffmpeg`, which the development package `ffmpeg-static` supplies.

## Requirements

Requirement text is quoted word for word from the [detailed requirements](../../../specs/L2.md).

| L2 ID | Refines (L1) | Requirement |
| --- | --- | --- |
| [`L2-033`](../../../specs/L2.md#l2-033-speak-and-replay-every-instruction) | [`L1-010`](../../../specs/L1.md#l1-010-voice-and-sound) | Everything needed to play must be spoken, in every league. |
| [`L2-034`](../../../specs/L2.md#l2-034-fill-the-arena-with-sound) | [`L1-010`](../../../specs/L1.md#l1-010-voice-and-sound) | Crowd, court and music must add excitement without hiding speech. |
| [`L2-035`](../../../specs/L2.md#l2-035-bundle-licensed-voice-clips) | [`L1-010`](../../../specs/L1.md#l1-010-voice-and-sound) | Voice clips must be part of the build, and the project must have the right to distribute them. |
| [`L2-036`](../../../specs/L2.md#l2-036-fall-back-when-a-clip-fails) | [`L1-010`](../../../specs/L1.md#l1-010-voice-and-sound) | Play must continue when a voice clip cannot be used. |

### Acceptance test scenarios

Each row is written and seen to fail before the code it covers. Paths are under `tests/`, and `review/` rows are dated records under `docs/reviews/`. The [test design](../../quality/prove-every-requirement/README.md) defines the page objects, fixtures and network rules.

| Criterion | Test | Given | When | Then |
| --- | --- | --- | --- | --- |
| L2-033 AC1 | `content/voice-coverage.test.ts`, `e2e/speech.spec.ts` | All child-facing text entries | Each is matched to an utterance, and the browser opens every screen | Each has one, and its speech starts when the text appears; a planted entry without one fails |
| L2-033 AC2 | `e2e/speech.spec.ts` | A browser that blocks sound | The first tap is made | The audio context runs and the instruction starts with no second tap |
| L2-033 AC3 | `e2e/speech.spec.ts` | A spoken instruction that ended | Replay is tapped 20 times | Each starts within 300 ms |
| L2-033 AC4 | `unit/narrator.test.ts`, `e2e/speech.spec.ts` | Speech in progress | The child answers, and in a second case leaves | The old line stops before the next starts, and never do two overlap |
| L2-033 AC5 | `e2e/rookie-without-text.spec.ts` | A Rookie round with text hidden by test styles | The test player uses speech records, pictures, numerals and letter balls | The round completes, and every instruction was available |
| L2-034 AC1 | `e2e/sound.spec.ts` | A basket, pass, dribble, special and finale | Each happens | Its sound is scheduled within 100 ms of its movement |
| L2-034 AC2 | `unit/sound-board.test.ts`, `e2e/sound.spec.ts` | Music and crowd playing | Speech starts and ends | Their gain falls by at least 10 dB, then returns |
| L2-034 AC3 | `e2e/sound.spec.ts` | Play with music and speech | The page is hidden, then shown | Sound stops within 500 ms, play stays paused, and one tap resumes it |
| L2-034 AC4 | `content/audio-levels.test.ts` | Every sound file | Loudness and peak are measured | No effect or music exceeds the quietest voice clip, and no peak is above -1 dBTP |
| L2-035 AC1 | `build/voice-in-build.test.ts` | The static build | Every word, sentence and phrase is checked | Its clip exists, decodes, lasts over 0.2 s and is not silent |
| L2-035 AC2 | `unit/number-speech.test.ts`, `content/voice-coverage.test.ts` | Every number from 0 to 10 000 | Its clip sequence is built | Each clip exists and the joined text equals the number's words |
| L2-035 AC3 | `content/licences.test.ts` | The voice record | It is read | Source, version, licence, date and redistribution clause are present |
| L2-035 AC4 | `content/review-records.test.ts`, `review/voice-listening.md` | Every spelling word | Its listening record is read | A dated record confirms that it is clear, correct and suitably pronounced |
| L2-036 AC1 | `unit/narrator.test.ts`, `e2e/speech-fallback.spec.ts` | A clip that returns 404, one that is corrupt and one delayed by 3 s | Each is needed | Browser speech receives the same words with an English voice |
| L2-036 AC2 | `e2e/speech-fallback.spec.ts` | No clip and no browser voice | An instruction is needed with captions off | Caption and picture stay on screen and the play completes |
| L2-036 AC3 | `unit/narrator.test.ts`, `e2e/speech-fallback.spec.ts` | A word with no clip, voice or picture | It is next | A different word is presented and no miss is saved |
| L2-036 AC4 | `e2e/big-game.spec.ts` | All clips work | A full Big Game is played | The browser speech spy has no calls |

## Diagrams

The [system context](../../README.md#system-context) is the same for every feature, so it is drawn once.

### Containers

Clips are made once by a contributor and shipped as static files.

![Containers](diagrams/c4-container.png)

### Components

Play code knows two ports. Only adapters touch browser audio.

![Components](diagrams/c4-component.png)

### Class structure

`Narrator` depends on the `SpeechPort` interface, which two adapters implement.

![Class structure](diagrams/class-structure.png)

### Behaviour: speak, with a fallback

Captions are off at first. They appear by themselves only when the line cannot be heard.

![Behaviour: speak, with a fallback](diagrams/sequence-speak-with-fallback.png)
