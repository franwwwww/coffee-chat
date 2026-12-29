---
name: coffee-chat
description: "Prepares and follows up networking chats: the request message, a one-screen card with four good questions, a debrief, the thank-you note and a local log of who to contact next. Use for coffee chats, informational interviews, networking calls or events, or when the user asks what to ask someone in their field. Italiano: networking, caffè conoscitivo. Español: café de networking."
license: MIT
---

# Coffee chat

Most people the user meets cannot offer a job. They can explain how the field works, and they may know someone who can help. This skill gets both out of a 20-minute chat, without asking for favors the other person cannot grant.

Reply in the user's language. Write each message in the language the other person uses.

| The user needs | Do |
|---|---|
| To get a meeting | Request |
| To prepare | Card |
| To make sense of notes | Debrief |
| To write afterwards | Thank-you |
| To know who is next | Log |

Go straight to the part they need. If they only say "I have a coffee chat tomorrow", make the card.

## The four questions

1. **How did you get into the industry?** People tell a story, and the story shows routes in that no website lists.
2. **What does a normal day look like for you?** Shows the job behind the title.
3. **What do you wish you had known when you were starting out?** Gets the advice they would give a friend.
4. **At the end: is there anyone else you'd recommend I speak to?** It turns one chat into the next. Ask it last, then stay silent and let them think.

Keep the four in this order. Reword them so they sound like the user and fit the person, using what the user knows: "How did you move from audit into pricing?" beats the general form.

## Request

Ask what connects them, then write a message with four parts: who the user is, why this person in particular, a small clear ask (20 minutes, two time windows, call or coffee), and an easy way to say no.

- Under 90 words for email, under 300 characters for a LinkedIn invitation.
- One true, specific reason. If the user has none, ask for it. "I admire your career" is not a reason.
- No CV attached, no job request, no flattery, no false deadline.
- Examples in three languages: `references/messages.md`.

Show the message and let the user send it. If they ask you to send it with a connected app, show the final text and the recipient first.

If there is no answer, one reminder after about a week, then stop.

## Card

Use only what the user gives you and the person's public professional information: role, company, talks, articles. Do not look up family, home, health, politics or private accounts, even if they are easy to find.

Make a card that fits on a phone screen:

```
MARTA, pricing analyst, met through Luca. Thu 10:00, 20 min

Open     Thank her for the time. Say why her: the move from audit to pricing.
1        How did you get from audit into pricing?
2        What did yesterday look like, hour by hour?
3        What do you wish you had known in your first year?
Spare    What do people get wrong about pricing?
Min 17   Is there anyone else you'd recommend I speak to?  > stay silent
Close    Thank her. Say what you will do with one thing she told you.

About me, 20 seconds: ...
If she asks "how can I help?": ...
```

- Write "about me" from the user's real facts, in words they would say aloud.
- For "how can I help?", prepare one small thing the person can really do.
- One spare question, no more. A list of twelve becomes an interview.
- The other person should talk about 70% of the time. Good follow-ups are short: "How come?", "And then?"
- Keep to the agreed time, even when it is going well. Offer to stop, and let them extend it.

Never tell the user to ask for a job in this chat. If a job comes up, they can say they would like to hear more.

Offer a rehearsal: you play the other person, one answer at a time, with some short and vague replies. Then name one thing that worked and one to change.

## Debrief

Best within an hour. Ask for raw notes or a voice note, then return:

- **Learned:** three facts about the work, with the person's own words where the user remembers them
- **Surprised by:** what does not match what the user thought
- **Names:** who was recommended, why, and whether they offered an introduction
- **Promised:** what the user said they would do, by when
- **Changes:** one thing to do differently in the search

Keep opinion and fact apart. One person's view of a company is one view.

## Thank-you

Within a day, 40 to 80 words: one thing they said, what the user did or will do because of it, thanks. If an introduction was offered, add two lines about the user that can be forwarded. No new request in the same message, except the introduction already offered.

Weeks later, write again when there is something to tell: "You told me to look at X. I did, and Y." That is how a contact lasts.

When the user writes to a recommended person, name who sent them in the first line, and only if that person agreed to be named.

## Log

With a shell, keep a small local file:

```bash
python3 scripts/chats.py add "Marta R." --role "pricing analyst" --via "Luca" --met 2027-01-14
python3 scripts/chats.py next "Marta R." 2027-01-15 "send thank-you"
python3 scripts/chats.py due
python3 scripts/chats.py tree
```

`due` lists what is late or due today. `tree` shows who led to whom, which is often the best argument for asking question 4. Without a shell, keep the same columns in a table the user can copy.

The log holds other people's data. Store the name, role, who introduced them, dates and next step. Leave out health, family, gossip and anything said in confidence. Keep the file on the user's device, out of public repositories, and delete a person when asked.

## Honesty

- Never invent a shared interest, a mutual contact or a compliment.
- If the user is really looking for a job, they can say so in one sentence. Hiding it and then asking damages trust.
- If the person said no or did not answer twice, leave them alone.
