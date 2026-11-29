# Crema for Home Assistant

Turns a self-hosted [Crema](https://github.com/TavishJain2807/crema) coffee
journal into sensors: how many shots you have pulled, this week and today, your
averages, what is in the cellar, and when you last made coffee.

It polls `GET /api/stats` every 30 seconds with a **read-only token**, so a
shot logged in Crema shows up in Home Assistant almost straight away. It never
writes anything and it does not need the internet.

## Install

HACS → **Integrations** → ⋮ → **Custom repositories**, add
`https://github.com/TavishJain2807/crema-hacs` as an *Integration*, then install
**Crema** and restart Home Assistant.

Or copy `custom_components/crema` into your `config/custom_components/` by hand.

## Set up

1. In Crema, open **Settings → Home Assistant** and press **Create token**. Copy
   it — it is shown once.
2. In Home Assistant: **Settings → Devices & services → Add integration →
   Crema**.
3. Enter the address you open Crema at (e.g. `http://crema.local:8787`) and paste
   the token.

The token is stored hashed on the Crema side, scoped to the account that made
it, and can be revoked or replaced at any time from the same settings card.

## Update interval

The default is 30 seconds. To change it: **Settings → Devices & services →
Crema → Configure**, then set the interval in seconds (10 to 3600). The entry
reloads as soon as you save, and the first poll happens immediately.

A poll is a single small JSON request that takes a few milliseconds, so the
default is cheap. Raise it if you want to be gentle on a small server, or lower
it to 10 seconds if you want the dashboard to feel live.

## Sensors

| Entity | Unit | Notes |
|---|---|---|
| `sensor.crema_total_shots` | — | every shot, café visits included |
| `sensor.crema_shots_this_week` | — | last 7 days |
| `sensor.crema_shots_today` | — | from the 14-day series |
| `sensor.crema_cafe_visits` | — | café entries only |
| `sensor.crema_average_rating` | — | 0–5, home shots only |
| `sensor.crema_best_rating` | — | attributes: bean, roaster, method, date |
| `sensor.crema_average_dose` | g | espresso shots |
| `sensor.crema_average_yield` | g | espresso shots |
| `sensor.crema_average_shot_time` | s | espresso shots |
| `sensor.crema_beans_in_stock` | — | unarchived bags |
| `sensor.crema_favourite_bean` | — | attributes: roaster, shot count |
| `sensor.crema_last_shot` | timestamp | attributes: bean, method, rating, dose, yield, time |

## Automations

`sensor.crema_last_shot` is the useful one. A nudge when the journal goes quiet:

```yaml
automation:
  - alias: Crema — no coffee logged in three days
    triggers:
      - trigger: time
        at: "18:00:00"
    conditions:
      - condition: template
        value_template: >
          {{ (now() - states('sensor.crema_last_shot') | as_datetime).days >= 3 }}
    actions:
      - action: notify.notify
        data:
          message: Nothing logged in Crema for three days.
```

Or announce the last bag before you grind:

```yaml
actions:
  - action: tts.speak
    target:
      entity_id: tts.piper
    data:
      message: >
        Last shot was {{ state_attr('sensor.crema_last_shot', 'bean') }},
        rated {{ state_attr('sensor.crema_last_shot', 'rating') }} out of five.
```

## Requirements

- Home Assistant 2024.6 or newer.
- Crema 1.4.1 or newer, so the token can be created from **Settings → Home Assistant** (1.4.0 works if you mint it from the command line).
- Both on the same network, or Crema reachable over HTTPS from Home Assistant.

## Licence

MIT, same as Crema.
