# Next: what the owner asked for

The owner's messages about the Next films on 20 November 2026, in order, in the original Dutch (as typed, typos included) with an English translation and one line on what happened next. Cleaned for publication: private details are replaced in square brackets, and parts of a message that are about something else (the app, other work) are cut and marked with [...]; nothing else is changed. Times are local (CET).

Next was built in a long working session about the app itself, so the films are a side thread in it: six short messages. What the agent made of them is in [agent-briefs.md](agent-briefs.md).

## 1. The first promo (11:09)

> [...] Heb je de promo video van next al verder?

Translation:

> [...] Have you got any further with the promo video for Next?

What happened next: the agent answered with a multiple-choice question about what to build that day, and the owner picked the promo video among other things. Four minutes after this message a film agent got the first brief: a 16:9 film for a room of developers, real simulator captures and motion graphics only, no generated media. Result: `next/promo/next-promo.mp4`.

## 2. A film for consumers (11:29)

> Kan je voor next ook een video maken alsof we het aan consumers verkopen? Ik zagin de even realities docsdat je ook een achtergrond kan latenzien onder de UI

Translation:

> Can you also make a video for Next as if we are selling it to consumers? I saw in the Even Realities docs that you can also show a background under the UI.

What happened next: the format changed to a vertical ad. The lead agent generated five real-life background scenes with Higgsfield, and the film agent composited the simulator's lens display on top of them. Result: `next/promo/next-ad-9x16.mp4`.

## 3. Sports only (13:16)

> Is de nieuwe promovideo voor next al af?
> Ik dacht laten we het voor nu alleen voor sporten behouden, dus nu de gym, golf en later bijv padellen etc etc. Met dan het idee erachter dat je hierbij je workouts kan inzien, eventueel ook met de ring van even realities dat die je kcal verbrandt, hartslag etc kan uitlezen en opslaan per workout. Dus zoals apple watch dat je een workout kan starten en dat die je sessie bijhoudt met je kcal etc maar dan nu ook instructies, sets en reps metgewicht, holes, slagen en afstand tot de hole, voorpadel bijv de punten tussen tegenstanders. Etc etc.
> Heb je hier nog meerkeuzevragen over?

Translation:

> Is the new promo video for Next finished yet?
> I thought, let's keep it to sports only for now, so now the gym, golf and later for example padel, and so on. With the idea behind it that you can look at your workouts in it, possibly also with the Even Realities ring, so that it reads your burned kcal, heart rate and so on and stores them per workout. So like the Apple Watch, where you can start a workout and it keeps track of your session with your kcal and so on, but now also instructions, sets and reps with weight, holes, strokes and the distance to the hole, for padel for example the points between opponents. And so on.
> Do you have multiple-choice questions about this?

What happened next: the app was narrowed to gym, golf and padel, and the film followed: three new background scenes (two golf, one padel) and a new cut, the sport film. The claims the film was allowed to make were narrowed later: no heart rate, kcal only as an estimate.

## 4. Sound (13:58)

> Kan je met elevenlabs nog muziek eventueel SFX toevoegen aan de video? Maak 2 versies, de versie die we nu hebben en dan een versie met muziek en SFX? [...]

Translation:

> Can you add music and possibly SFX to the video with ElevenLabs? Make 2 versions, the version we have now and a version with music and SFX? [...]

What happened next: one music generation and seven sound effects, mixed with ffmpeg to -14 LUFS. See [audio.md](audio.md).

## 5. Feedback after showing it (14:28)

The owner pasted notes from a conversation at the workshop. The part about the film:

> [...] En ik moest nog na de video aan [iemand] uitleggen dat we ook eenvoice agent willen toevoegen voor bijvoorbeeld bij het golven om te vragen hoeveel meter nog tot de hole en dat ik dan ook gelijk advies krijg over welke club ik zoumoeten gebruiken maar hij kon dat niet zien in de video. [...]

Translation:

> [...] And after the video I still had to explain to [someone] that we also want to add a voice agent, for example to ask during golf how many meters are left to the hole, and that I then also get advice straight away on which club I should use, but he could not see that in the video. [...]

What happened next: version 3 of the sport film got an "Ask" beat. Another agent first added a demo mode to the app so the real voice flow could be recorded in the simulator; the film shows that recording, with a spoken question generated with ElevenLabs.

## 6. Music is missing (14:54)

> [...] Ikmis btw ook in de video over de spotify connectie

Translation:

> [...] By the way, I also miss something in the video about the Spotify connection.

What happened next: a four-second beat in the gym rest that shows the now-playing line and "Next track" from the menu, with made-up track names. Result: `next/promo/next-sport-9x16-v3-audio.mp4`, the cut in this repository.
