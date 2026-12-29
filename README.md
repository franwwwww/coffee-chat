# coffee-chat

**A Claude skill for networking chats: get the meeting, ask four good questions, follow up, and find out who to talk to next.**

[![Stars](https://img.shields.io/github/stars/franwwwww/coffee-chat?style=flat)](https://github.com/franwwwww/coffee-chat/stargazers) [![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![Agent Skill](https://img.shields.io/badge/agent-skill-8A2BE2)](https://agentskills.io)

[Install](#install) · [The four questions](#the-four-questions) · [The card](#the-card) · [Italiano](#italiano) · [Español](#español)

Most people you meet cannot offer you a job. They can tell you how the field works, and they may know someone who can help. coffee-chat prepares a 20-minute conversation that gets both.

## Install

**Any agent, one command** (Claude Code, Codex, Cursor and the others supported by [skills](https://github.com/vercel-labs/skills); needs Node.js):

```bash
npx skills add franwwwww/coffee-chat -g
```

**Claude Code, as a plugin:**

```text
/plugin marketplace add franwwwww/coffee-chat
/plugin install coffee-chat@coffee-chat
```

**Claude app (web, desktop, mobile):** download [coffee-chat.zip](https://github.com/franwwwww/coffee-chat/raw/main/dist/coffee-chat.zip) and upload it in the Skills section of your Claude settings. Menu names can change between versions.

**By hand:**

```bash
git clone --depth 1 https://github.com/franwwwww/coffee-chat.git
mkdir -p ~/.claude/skills && cp -R coffee-chat/skills/coffee-chat ~/.claude/skills/
```

**Or ask your agent:** `Install the coffee-chat skill globally from https://github.com/franwwwww/coffee-chat`

Type `/coffee-chat` to start it. As a plugin the command may appear as `/coffee-chat:coffee-chat`.

## Use

| You write | You get |
|---|---|
| `/coffee-chat I want to talk to a pricing analyst I found through Luca` | A short request with an easy way to say no |
| `/coffee-chat tomorrow at 10 with Marta` | A card that fits on your phone |
| `/coffee-chat rehearse` | Claude plays the other person, vague answers included |
| `/coffee-chat here are my notes` | What you learned, names, promises, what to change |
| `/coffee-chat thank her` | A note of 40 to 80 words built on something she said |

Messages come in English, Italian and Spanish.

## The four questions

1. How did you get into the industry?
2. What does a normal day look like for you?
3. What do you wish you had known when you were starting out?
4. At the end: is there anyone else you'd recommend I speak to?

The skill keeps the order and rewords them for the person. After the fourth, it tells you to stay silent, because people need a moment to think of a name.

## The card

```text
MARTA, pricing analyst, met through Luca. Thu 10:00, 20 min

Open     Thank her for the time. Say why her: the move from audit to pricing.
1        How did you get from audit into pricing?
2        What did yesterday look like, hour by hour?
3        What do you wish you had known in your first year?
Spare    What do people get wrong about pricing?
Min 17   Is there anyone else you'd recommend I speak to?  > stay silent
Close    Thank her. Say what you will do with one thing she told you.
```

(Invented person.)

## The log

A [Python script](skills/coffee-chat/scripts/chats.py) keeps a small CSV on your computer, readable only by you. It has no network access and no dependencies.

```text
$ python3 scripts/chats.py due
2027-01-15  Marta R.: send thank-you  LATE

$ python3 scripts/chats.py tree
Marta R., pricing analyst (via Luca)
  Jonas, head of pricing
    Ada, founder
```

`tree` shows where question 4 took you. Run the tests with `python3 -m unittest discover tests`.

## Other people's data

The skill uses public professional information only. It does not look up family, health, home or private accounts, and it leaves gossip out of the log. `remove` deletes a person, including as someone's introducer. It never invents a shared interest or a mutual contact, and after one unanswered reminder it stops.

## Italiano

**Una skill per Claude che prepara i colloqui conoscitivi: la richiesta, quattro domande, il ringraziamento e il prossimo contatto.**

Installazione: `npx skills add franwwwww/coffee-chat -g`, oppure scarica [coffee-chat.zip](https://github.com/franwwwww/coffee-chat/raw/main/dist/coffee-chat.zip) e caricalo nella sezione Skill delle impostazioni di Claude.

Uso: `/coffee-chat domani alle 10 con Marta, analista pricing`. Ricevi una scheda da tenere sul telefono. Dopo l'incontro incolla gli appunti e ottieni cosa hai imparato, i nomi consigliati e il messaggio di ringraziamento.

## Español

**Una skill para Claude que prepara cafés de networking: la petición, cuatro preguntas, el agradecimiento y el siguiente contacto.**

Instalación: `npx skills add franwwwww/coffee-chat -g`, o descarga [coffee-chat.zip](https://github.com/franwwwww/coffee-chat/raw/main/dist/coffee-chat.zip) y súbelo en la sección de Skills de los ajustes de Claude.

Uso: `/coffee-chat mañana a las 10 con Marta, analista de pricing`. Recibes una ficha para el móvil y, después, los mensajes de seguimiento.

## Credits

The four questions, and the idea of asking for a recommendation at the end, come from [a video by Daniel Field](https://www.instagram.com/p/DhgDQsHRPz9/). The rest of the skill, the messages and the script are original, and he has not endorsed it. [MIT license](LICENSE).

## Contribute

Open an [issue](https://github.com/franwwwww/coffee-chat/issues) with a real example: what you gave the skill, what came back, what you expected. Take personal data out first. If the skill is useful to you, a star helps other people find it.
