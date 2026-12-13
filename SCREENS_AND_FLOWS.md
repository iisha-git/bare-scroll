# Screens and Flows

Status: the first-run onboarding is designed, sixteen screens, and the design lives in [`design/onboarding/`](design/onboarding/). The app screens after onboarding are not designed yet.

The frames in `design/onboarding/screens/` are the design. `design/onboarding/anim_gen.py` holds the copy, the layout and the timing that produced them, and `design/onboarding/video/bare-scroll-walkthrough.mp4` is the whole flow as one animation. Where this document and a frame disagree, the frame wins and the disagreement is listed at the end of this file.

## Visual direction

Flat black background, white and grey for everything the interface says. Inter, no display or serif type, no glow, no gradients, no shadows.

- The wordmark `bare scroll` sits top left in grey, small.
- Each screen carries a small caps label above the heading (`YOUR DAY`, `THE FIRST LIMIT`, `PERMISSION 1 OF 4`).
- Headings are large and tight, 78px, or 62px on screens with more under them.
- The lead line under a heading is grey, 33px, never a second heading.
- One white pill button at the bottom, 128px tall, black label. A quieter grey line can sit under it.
- Colour appears only where it means something: crimson marks what the phone takes. Nothing else on screen is coloured. No orange anywhere; the day ring grades green, teal, slate, pink, crimson.
- Sample numbers are used throughout the mockup (12 hours, 182 days, 4h 12m of Instagram, 45 minutes of Reels, 4 channels, 2 sites).

## The sixteen screens

Each entry gives the label, the heading, the lead line, what is on the screen, and the button with the line under it.

1. **Open.** No label. Heading `bare scroll`. Lead: "Blocks the parts you keep falling into. Leaves the rest of your phone alone." Button: **Start**.
2. **Screen time.** Label `YOUR DAY`. Heading: "How much of a day does the phone get?" Four choices, picked not typed: **3+, 8+, 12+, 16+** hours, 12+ selected. Button: **Next**.
3. **The day.** Label `YOUR DAY`. Heading: "Twenty-four hours in a day." A ring of 24 dots, one per hour, twelve of them crimson and graded across the ring. In the middle of the ring, `12` with "hours on the phone" under it. Caption: "Twelve of them are the phone's. Every dot is an hour." Button: **Next**.
4. **The year.** Label `YOUR YEAR`. Heading: "Half a year, every year." 365 dots, one per day, in 18 columns; the first 182 are crimson, the rest dark. Caption: "182 of them are the phone's. Each dot is a day." Button: **Next**.
5. **The life.** Label `YOUR LIFE`. Heading: "Forty years of your life." 80 dots in a 10 by 8 grid, one per year, 40 of them crimson. Caption: "Each dot is a year. Half of them go to the phone." Button: **Next**.
6. **The turn.** No label. One heading, one string: "Worry not. Those hours come back, every night." Lead: "You have seen the number, which is the hard part. Holding the line from tonight is ours." Button: **Show me how**.
7. **The first limit.** Label `THE FIRST LIMIT`. Heading: "Forty-five minutes of Reels a day." Lead: "Instagram stays open. Only the reels close, at forty-five minutes, and open again at midnight." Button: **That works**, with "Change the time" under it.
8. **Permission 1 of 4, usage.** Label `PERMISSION 1 OF 4`. Heading: "How long apps stay open." Lead: "It reads how long each app was in front, and nothing inside it." Three rows count up to their times: Instagram 4h 12m, YouTube 1h 46m, Chrome 58m. Button: **Open Usage access**, with "Settings, Special app access, Usage access" under it.
9. **Permission 2 of 4, accessibility.** Label `PERMISSION 2 OF 4`. Heading: "The one that does the blocking." Lead: "Android has no other way to see a reel open. It sees the screen, never what you type." Button: **Turn on Accessibility**, with "Settings, Accessibility, Installed apps" under it.
10. **Permission 3 of 4, notifications.** Label `PERMISSION 3 OF 4`. Heading: "One quiet notice." Lead: "It never makes a sound, and if blocking stops the notice goes, so you can see it." A notification card drops in: Bare Scroll, now, "Blocking is on", "Reels 45 min left. 4 channels closed." Button: **Allow notifications**.
11. **Permission 4 of 4, battery.** Label `PERMISSION 4 OF 4`. Heading: "Stop the phone from killing it." Lead: "Some phones close background apps overnight. These two keep it running." Two rows with their switches flipping on: Battery, Unrestricted; Autostart, Allowed. Button: **Open battery settings**, with "This is the step most blockers lose." under it.
12. **What gets closed.** Label `WHAT GETS CLOSED`. Heading: "Only the scrolling part." Three rows, each with its switch on: Instagram Reels, YouTube Shorts, Snapchat Spotlight. Lead under the rows: "Everything else in these apps stays open. Messages, stories, the people." Button: **Next**.
13. **YouTube channels.** Label `YOUTUBE CHANNELS`. Heading: "The ones you cannot leave." A field reading "Paste a channel link", then four channels marked Blocked: Night Scrolling, Meme Archive, Two Hour Podcast, Study With Me. "Add a channel" sits under them. Button: **Next**.
14. **Sites.** Label `SITES`. Heading: "Any site you want gone." A field reading "Type a domain", then x.com and reddit.com marked Blocked. Button: **Continue**, with "Skip for now" under it.
15. **Ready.** Label `READY`. A small green dot beside the heading "Blocking is on." Six rows summarise what is now set: Reels 45 min a day, Shorts closed, Spotlight closed, YouTube channels 4 blocked, Sites 2 blocked, Battery unrestricted. Caption: "It runs on its own from here. Every switch is in Block." Button: **Done**.
16. **When it closes.** Label `WHEN IT CLOSES`. Heading: "That is your forty-five minutes." Lead: "Reels stays closed until midnight. Instagram still works." Button: **Close**, with "Five more minutes, once" under it.

## The flow

Three acts, and the buttons say what happens next rather than "Next" everywhere.

- **The number, screens 1 to 5.** Pick the hours, then see the same figure three ways: the day as 24 hours, the year as 365 days, the life as 80 years. Each screen is one idea, and the dots carry from one to the next: 24 ring dots become 24 of the year dots, the year grid collapses into the life grid.
- **The turn, screen 6.** The first thing the app offers is that those hours come back. This is the only screen with no label and a single large line.
- **The limit, then the permissions, screens 7 to 11.** One limit is set before any permission is asked for, so the user knows what the permissions are for. Then one permission per screen, each with the exact settings path under the button. Screen 7 carries no counter; the four permission screens count 1 of 4 to 4 of 4.
- **What gets closed, screens 12 to 14.** The scroll surfaces, then the channels, then the sites. Both pickers are optional and skippable.
- **Ready and the close, screens 15 and 16.** A summary of what is now on, then the screen the user meets later when the Reels limit is spent.

## Motion and timing

One continuous animation, 30 frames a second, 1794 frames, 59.8 seconds, rendered from a single page by `renderAt(t)`.

| Screen | Starts at |
|---|---|
| 01 open | 0.0s |
| 02 screen time | 3.2s |
| 03 the day | 7.0s |
| 04 the year | 11.4s |
| 05 the life | 16.2s |
| 06 the turn | 19.8s |
| 07 the limit | 23.2s |
| 08 usage | 26.8s |
| 09 accessibility | 30.4s |
| 10 notifications | 34.8s |
| 11 battery | 38.2s |
| 12 what gets closed | 41.6s |
| 13 channels | 45.2s |
| 14 sites | 48.8s |
| 15 ready | 52.0s |
| 16 when it closes | 56.0s |

Screens 1 to 4 run heavy and slow, 5 and 6 release and speed up, and 3 and 4 hold longest. Headings travel between screens rather than fading: an element keeps its position across a transition and rolls in place when its slot does not change. On screen 5 the year grid snapping into the life grid is a snap, not a fade.

## Button labels

| Screen | Button | Line under it |
|---|---|---|
| 01 | Start | |
| 02 | Next | |
| 03 | Next | |
| 04 | Next | |
| 05 | Next | |
| 06 | Show me how | |
| 07 | That works | Change the time |
| 08 | Open Usage access | Settings, Special app access, Usage access |
| 09 | Turn on Accessibility | Settings, Accessibility, Installed apps |
| 10 | Allow notifications | |
| 11 | Open battery settings | This is the step most blockers lose. |
| 12 | Next | |
| 13 | Next | |
| 14 | Continue | Skip for now |
| 15 | Done | |
| 16 | Close | Five more minutes, once |

## App screens after onboarding

Still the plan, not designed yet, and not in the onboarding build:

- **Today.** Opens, time given back, bars by hour, a ring for progress.
- **Block.** Switches for Reels, Shorts and Spotlight, the channel list, the site list. Screen 15 sends the user here.
- **Focus session.** Timer ring, apps allowed during the session, start and lock controls.
- **Closed state.** What the user sees when a blocked surface opens. Screen 16 is the onboarding preview of it; the in-app screen itself is undesigned.
- **Emergency unlock.** Tap, reason prompt, countdown, unlock after the wait. This is the mechanism behind "Five more minutes, once" on screen 16.

## Where this document disagreed with the old one

The previous version of this file described a two-screen welcome and a different set of screens. The frames settle these:

- **The year was a 60-square grid.** The frames show 365 dots, one per day, 182 crimson at twelve hours a day. The grid is gone.
- **There was no life screen.** Screen 5 is new: 80 dots, one per year, 40 crimson.
- **Permissions were one step.** They are four screens, one per permission: usage access, accessibility, notifications, battery with autostart.
- **The welcome was two screens.** The first-run flow is sixteen.
- **The closed state had a striped top edge.** No frame has a striped edge. Screen 16 covers the moment the limit runs out, and the in-app closed state is not designed yet.
- **App logos were part of the look**, white monochrome for distracting apps and brand colours for the rest. The frames use text rows and no logos at all. Logos are still undesigned for the Today and Block screens.
- **The year figure was called a labelled projection.** Screen 4 states "182 of them are the phone's" with no projection label. Worth deciding before build, since honest numbers is a stated principle.
- **The bottom tab bar** (Today, Block, Focus, Stats) is not in the onboarding frames, and screen 15 refers to "Block" by name, so the tab bar stays as the plan for the app shell.

## Copy that is locked

The six leads on screens 6 to 11 are Isha's own wording and are locked: no rewording, no added sentences, no trimming. Screen 6's headline is hers as well. `design/onboarding/README.md` records the same rule for anyone working in the generator.

## Open copy question

Screen 16 has one line under the button, "Five more minutes, once". It is a product promise nobody has agreed to yet, and the only place in the sixteen screens where the design commits the app to something undecided. Either the app really gives one grace period, or the line comes out of the `ALT` array in `anim_gen.py` and the film is rebuilt.
