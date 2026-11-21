# How it was made

The Bottoms Up film went from a first message to a finished, reviewed render in 58 minutes. That was only possible because the same pipeline had been worked out earlier that day on the films for Next, which took four hours and about a dozen rounds of corrections. This is that pipeline, what went wrong along the way, and what it cost. The real prompts are in [`prompts/`](prompts/).

One person made this, with Claude Code as the agent. For Bottoms Up the person typed six short messages and answered two rounds of multiple-choice questions; everything else in this repository was written, generated, rendered and checked by agents.

## The pipeline

**1. Questions first.** The first message asked: "do you have multiple-choice questions before you start?" The agent asked about the name, the look, the water rule, the extras, how far the release may go, where the site goes live, and how many credits the film may cost. The look was not the option the agent recommended. Those few minutes fixed every decision that would have been expensive to change later, including a hard budget.

**2. One written spec, many agents.** The agent wrote the product spec, the exact disclaimer text and the brand tokens (nine colors, two fonts, "hard pixel edges, no blur") into one block that every sub-agent received. Then it split the work over agents that each own a folder: app, brand kit, film, website. An agent may only write in its own folder, never runs git, never deploys, and reports only what it verified with a command.

**3. AI scenes as backgrounds, not as the film.** The footage comes from Higgsfield (Seedance 2.5, 5 seconds, 720p, 9:16, no audio). Nearly every prompt asks for the same three things: first person, from behind or hands only (no faces), nothing branded or readable, and a line like "the upper half of the frame is calm and dark". That last line is the trick. The scene is a background that leaves room for the lens display.

**4. The lens display goes on top.** Smart glasses add green light to what you see. In the composition that is a green-on-black layer with `mix-blend-mode: screen` and a dark gradient behind it. For Next the layer is the real app, recorded frame by frame from the official simulator through its automation port. For Bottoms Up there was no time: the app did not exist yet when the film had to be finished, so the lens was rebuilt in HTML with the content from the spec, and the film says so on its end card ("Lens display simulated.").

**5. Titles in HTML and CSS.** The films are [HyperFrames](https://hyperframes.heygen.com) projects: HTML pages with a timeline that a command-line tool renders to video. The arcade title cards (INSERT COIN, 1UP, NEW HIGH SCORE) are text in a pixel font with hard-stepped animation. In the Bottoms Up and Next sport projects the HTML is not written by hand: one Python file with a table of beats generates it, so changing a caption or a duration is a one-line edit.

**6. Sound made to the grid.** For Bottoms Up a Python script synthesises a chiptune from square waves, triangle waves and noise: 120 beats per minute, so a bar is exactly two seconds and the high-score hit lands on a downbeat by construction. For Next the music came from ElevenLabs as a composition plan, a list of sections with lengths in milliseconds that follow the cut. Both are mixed to about -14 LUFS and measured with ffmpeg.

**7. ffmpeg for the rest.** The 16:9 version of Bottoms Up is not a second edit. It is the upper part of the vertical film inside a still frame (a screenshot of an HTML page), composited by one ffmpeg command. The poster and the small web copy come out of the same script.

**8. Review the frames, not the report.** After every render the agent exports a contact sheet, one frame per second, and looks at it, plus full-size frames of every beat. The lead agent does the same before passing anything on. Most of the defects in these films were found this way, by looking at pictures.

**9. Say only what is true.** Captions follow what the app really does. "Your music, one tap away" became "Your music. Skip from the menu." because skipping takes two gestures. A sped-up countdown is labelled "sped up". Calories are labelled an estimate. This was the largest source of corrections in the Next films.

## The Bottoms Up day

Times are local, 20 November 2026.

| Time | What happened |
| --- | --- |
| 14:29 | The idea, in one message: a joke drinking app with a head-tilt chug timer, a film and a website, today. |
| 14:31 | Two rounds of multiple-choice questions and their answers. |
| 15:02 | A workflow starts: app, brand kit and film stage 1 in parallel. |
| 15:05 | Seven scene prompts go to Higgsfield as one batch. The sound is synthesised while they render. |
| 15:13 | "Can you stop the workflow and use separate agents? I have to present in an hour." |
| 15:15 | Three separate agents: film (deadline 15:40), brand kit (the art the film needs first), app. |
| 15:22 | Brand kit finished: wordmark and sprites drawn by code. |
| 15:24 | The website is assigned to the agent that made the brand kit. It is finished at 15:43. |
| 15:27 | Both cuts of the film rendered and reviewed. |
| 15:42 | The owner asks for one more AI shot. At 15:50 the owner rejects it. |
| shortly after 15:50 | The website goes live with the first cut. |
| 15:55 | The owner asks to play the trailer inside a beer glass that empties. At 16:00 the owner drops the idea. |
| about 16:10 | The presentation. |

## What went wrong

**The workflow made the film wait for the app.** The first plan was a scripted workflow in which the film's second stage recorded the real lens from the simulator, so it could only start when the app was finished. With an hour to go that order was wrong: only the film was needed. The workflow was stopped after twelve minutes and replaced by three separate agents, and the film agent was told to rebuild the lens in HTML. Nothing was lost, because the stopped agents had left their work on disk and the new ones were told to continue from it. Lesson: a dependency you would accept on a normal day can be the wrong one on a deadline. Ask what is needed first.

**"afAliated."** The body font, Pixelify Sans, has an "fi" ligature that looks like a capital A. "Not affiliated with Even Realities" read as "Not afAliated", and "first" as "Arst". No linter reports this. It was caught in the rendered film and again on the website. The fix is one CSS rule (`font-variant-ligatures: none`), and it then went to every place that uses the font. Lesson: look at rendered text, above all the legal line.

**A shot that did not work.** After the film was done the owner asked for one more AI shot, a person chugging a beer seen from the outside. It was generated and a second cut was prepared around it. The owner looked at it and did not like it, and eight minutes after asking, the first cut was final again. The second cut never replaced any file. Lesson: try the extra shot as a separate version, so that "no" costs nothing.

**The beer glass.** The owner's next idea was to play the trailer inside a beer glass that empties as the video plays. The agent wrote a full brief for it (it is in the prompt log) and six minutes later the owner dropped it. Lesson: a brief is cheap, and stopping is allowed.

**Smaller things, from the Next films.** A barbell came out bent and a kitchen scene had strange hands: both were regenerated with prompts that say more about what is in the frame. A racket carried a few letters and a golf bag a logo-like detail despite "no text, no logos": both were fixed with a crop. A caption said "It remembers last time" while the lens showed "first time": that beat was recorded again in a session with history.

## What it cost

| | Generations | Credits |
| --- | --- | --- |
| Bottoms Up film | 7 clips, none regenerated | 245 Higgsfield credits (35 per clip), under a limit of 350 |
| Next films | 10 clips (8 used, 2 rejected first takes) | 350 Higgsfield credits |
| Next sound | 2 music beds, 7 sound effects, 1 spoken line | ElevenLabs credits; the brief capped the number of generations |
| Bottoms Up sound, brand kit, title cards, website | 0 | nothing: code |

The rejected extra shot for Bottoms Up is not in these numbers. In time: the Bottoms Up film took 58 minutes from the first message. The agent that finished it worked for 12 of those, on top of the 12 minutes of the stopped first stage. The Next films took about four hours, with the app changing underneath them several times.

## If you want to copy this

1. **Have the agent ask before it builds,** as multiple choice, and include a budget question.
2. **Write the constraints once** (spec, tokens, the exact legal text) and give the same block to every agent.
3. **Give every agent its own folder** and forbid git, deploys and paid services unless the brief names a budget.
4. **Prompt for where the empty space is.** A line like "the upper half of the frame is calm and dark" matters more than any style word.
5. **Avoid faces, text and logos in generated footage,** and still check every clip frame by frame. Fix lettering with a crop before you pay for a retake.
6. **Keep one table as the source of truth** for timing and captions, and generate the compositions from it.
7. **Put sound and picture on the same grid,** or read the cue times from the same file.
8. **Make the agent look at its own render.** A contact sheet with one frame per second catches what tests cannot.
9. **Set deadlines in clock time,** and say which one gives when they collide: "cut scope, never the deadline."
10. **Label what is simulated or sped up.** It costs one small line of text and you never have to explain it afterwards.
