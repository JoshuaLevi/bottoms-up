# Bottoms Up: what the owner asked for

Everything the owner typed about the film and the website on 20 November 2026, in order, in the original Dutch (as typed, typos included) with an English translation and one line on what happened next. Cleaned for publication: private details are replaced in square brackets; nothing else is changed. Times are local (CET).

The whole thing is six short messages and two rounds of multiple-choice answers. The rest of the work was done by the agent and its sub-agents; their instructions are in [agent-briefs.md](agent-briefs.md).

## a. The idea (14:29)

> Ik wil een beetje een grappige meme app maken voor even realities omdat we vanavond met [iemand] een drankje gaan doen.
>
> Ik wil dat je bij kan houden hoeveel drankjes je op een avond drinkt en dat je tussen je drankjes door herinnert wordt om water te drinken.
> Met ook gebruik makend van de head tilt voor een speciale modus genaamd: "chug a beer" waarbij je getimed wordt op hoe snel je een biertje kan atten.
>
> Ik wil dit idee vandaag uitwerken met ook zoals next een promovideo met ai gegenereerde beelden en een eigen website. Dit moet vandaag te uploaden moeten zijn op de even realities hub en de website ervoor.
>
> heb je hier meerkeuzevragen over voordat je gaat beginnen? Daarna moet je autonoom in workflows dit helemaal in 1 keer moeten kunnen uitwerken, denk ook aan custom design zoals in next

Translation:

> I want to make a bit of a funny meme app for Even Realities, because tonight we are going for a drink with [someone].
>
> I want it to keep track of how many drinks you have in an evening, and to remind you to drink water between your drinks.
> Also using the head tilt for a special mode called "chug a beer", in which you are timed on how fast you can down a beer.
>
> I want to work this idea out today, with, like Next, a promo video with AI-generated footage and its own website. It has to be uploadable today to the Even Realities hub, and the website for it too.
>
> Do you have multiple-choice questions about this before you start? After that you should be able to work this out autonomously in workflows, all in one go; think of custom design too, like in Next.

What happened next: the agent asked two rounds of multiple-choice questions before doing anything else.

## b. The answers to the multiple-choice questions (from 14:31)

The questions were asked in Dutch; they are translated here. Where the agent recommended an option, it is the first one listed.

| Question | Options offered | The owner chose |
| --- | --- | --- |
| What should the app be called? | Bottoms Up, Rounds, Proost, Last Call | **Bottoms Up** |
| Which visual direction for the website and the film? | Sports-brand parody, Brown cafe, Neon night bar, 8-bit arcade | **8-bit arcade** (not the recommendation) |
| When should the glasses remind you to drink water? | After every drink, On a timer, Both, Every two drinks | **Both** |
| Which extras in version 1? (more than one allowed) | Drink types, Chug leaderboard, Rounds counter, Promille estimate (the agent advised against this one) | **All four**, with the note below |
| How far may the release go today? | Beta channel, Submit for public review, Draft only | **Beta channel** on Even Hub |
| Where does the website go live? | A new Vercel project, An own domain, Local only | **A new Vercel project** |
| How many Higgsfield credits may the film cost? | Up to 350, Up to 150, None | **Up to 350** |

The owner's note with the extras:

> We moeten duidelijk aangeven dat dit een app is voor de leuk en dat we niet verantwoordelijk zijn etc etc

Translation:

> We must make it clear that this is an app for fun and that we are not responsible, and so on.

What happened next: that one line became the disclaimer on the lens, the phone page, the website and the end card of the film, and the reason the promille estimate is presented as "the least trustworthy number on this page". The agent then wrote a workflow script with every agent's task in it ([workflow-script.js](workflow-script.js)) and started it at 15:02. One more question, about where the code would live, is left out here.

## c. Stop the workflow (15:13)

> Kan je de workflow stoppen en losse agents doen? Zodat het sneller gaat? Ik moet namelijk over een uur presenteren. In principe hebben we voor het presenteren alleen de video nodig en dan kunnen we daarna de app afmaken voor vanavond

Translation:

> Can you stop the workflow and use separate agents? So that it goes faster? Because I have to present in an hour. In principle we only need the video for the presentation, and after that we can finish the app for tonight.

What happened next: the workflow was stopped at 15:14. In it, the film had to wait for the finished app, because the plan was to record the real lens display from the simulator. Three separate agents started at 15:15 (film, brand kit, app), and the film agent was told to rebuild the lens display in HTML instead. Both cuts of the film were rendered and reviewed at 15:27.

## d. One more shot, and then not (15:42 and 15:50)

> Kan je via higgsfield ook een shot maken dat iemand een biertje chugged maar dan met de even realities G2A bril op? [...]

Translation:

> Can you also make a shot via Higgsfield of someone chugging a beer, but wearing the Even Realities G2 A glasses? [...]

Eight minutes later:

> Ikvind de shot niet goed met de persoon die een biertje at dus laat dit zitten. Dus zet de site live met de huidige bottoms-up-promo

Translation:

> I don't like the shot with the person downing a beer, so leave it. So put the site live with the current bottoms-up-promo.

What happened next: the shot had been generated and a second cut prepared around it. Both were thrown away, the first cut stayed final, and the website went live with it. The shot and its prompt are not in this repository.

## e. The beer glass (15:55 and 16:00)

> Kan je de video in een bierglas stoppen, en hoe verder de video gaat hoe leger het glas wordt.

Translation:

> Can you put the video in a beer glass, and the further the video gets, the emptier the glass becomes.

Six minutes later:

> Laat dat bierglas feature op de website zitten, stop deze agents

Translation:

> Drop that beer glass feature on the website, stop these agents.

What happened next: the agent working on it was stopped and the site kept its plain trailer. The brief that had gone out is kept in [agent-briefs.md](agent-briefs.md), section 7, as an example of turning one sentence into a task that can be checked. The presentation was at about 16:10.
