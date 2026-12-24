# Consistency Score for Anki

Adds a consistency score to Anki that shows how consistent you have been over the past few months. I really like having a streak, but a super long streak is stressful, and I know if it resets to 0 I might lose some motivation. So I've created this plugin, which makes it a bit easier for you when you lose your streak!

<p align="center"><img src="screenshots/all-styles-light-green.png" alt="The ring, pill and bar styles"><br>
<em>Three display styles: ring, pill and bar</em></p>

- [Video Demonstration](#video-demonstration)
- [Installation](#installation)
  - [AnkiWeb](#installation)
- [Documentation](#documentation)
- [Building](#building)
- [Contributing](#contributing)
- [Privacy](#privacy)
- [License and Credits](#license-and-credits)

## Video Demonstration
Find the video explaining this plugin here

## Installation
Install this plugin via [AnkiWeb](https://ankiweb.net/shared/info/240355442)

## Documentation

### How the score works
Every day gets a credit between 0 and 1. 1 means you hit your target number of reviews. 0 means you did no reviews that day. These credits impact your consistency score. Recent days have a bigger impact on your score. 

| Preset | How it reacts | Example |
|---|---|---|
| Gentle | Drops slowly, recovers quickly | A week off drops you to about 85%, and you're back to 100% within a month |
| Balanced | The middle ground between Gentle and Challenging | A week off drops you to about 50%, and getting back to 100% takes about 6 weeks |
| Challenging | Drops fast, recovers very slowly | A week off drops you to about 20%, and getting back to 100% takes about 3 years |
| Impossible | Drops ruthlessly, recovers over years|  A week off drops you to about 20%, and getting back to 100% takes about 10 years |

Your score is worked out from your first review (back when you first installed Anki), not from when you install the add-on or change preset. Gentle and Balanced use a simple average for your first 30 days, so a perfect start shows 100% straight away. Challenging and Impossible skip that and start at 0%. It takes a decade of pretty much perfect consistency to get to 100% with Impossible 😂.

On Balanced, your score is kind of like the percentage of days you have studied recently, with the last 2 weeks counting the most. Today is weighted at 10% and a day from one month ago is weighted at around 0.5%.

If you set `hide_low_score` to `true`, a score below 50% is replaced with "Keep going" on every preset (low cortisol).

<p align="center"><img src="screenshots/low-score-hidden-light-green.png" alt="Low score hidden behind &quot;Keep going&quot;"></p>

### Settings
Go to **Tools → Add-ons**, select **Consistency Score**, and click **Config**. You'll see a list like this:

```json
{
    "base_credit": 50,
    "cards_target": 1,
    "colour_theme": "green",
    "harshness": "balanced",
    "hide_low_score": false,
    "ignore_data_before": null,
    "show_on": {"deck": true, "main": true, "stats": true},
    "style": "ring"
}
```

To change a setting, only edit the value after the colon, then click **OK**. A few rules keep it working:

- **Words go in quotes:** `"blue"`, not `blue`.
- **Numbers have no quotes:** `20`, not `"20"`.
- **On/off is `true` or `false`**, lowercase and without quotes.
- **`null` means "not set".**
- **Don't delete the commas** at the ends of lines.

If you make a mistake, click **Restore Defaults** to start again.

| Setting | What it does | Values |
|---|---|---|
| `style` | How the score looks | `"ring"`, `"pill"` or `"bar"` |
| `colour_theme` | The colour | `"green"` or `"blue"` |
| `harshness` | How fast the score reacts to missed and studied days | `"gentle"`, `"balanced"`, `"challenging"` or `"impossible"` |
| `hide_low_score` | Replace scores below 50% with "Keep going" | `true` or `false` (the default) |
| `cards_target` | How many cards count as a full day | a number, e.g. `20` |
| `base_credit` | How much a day counts if you review at least one card, as a percentage. Only matters if `cards_target` is above 1. It also sets how much a single missed day is forgiven (up to 50). **`0` turns forgiveness off.** | a number from `0` to `100` |
| `ignore_data_before` | Ignore reviews before this date | a date like `"2026-01-31"` which is in the format  YYYY-MM-DD, or `null` to use all your history |
| `show_on` | Where the score appears: `main` is the home screen, `deck` is each deck's screen | `true` (show) or `false` (hide) |

<p align="center"><img src="screenshots/all-styles-dark-blue.png" alt="All styles in the blue theme, dark mode"></p>

## Building
To build the `.ankiaddon` file yourself, run this from the repository root:

```sh
cd addon && zip -r ../consistency-score.ankiaddon . -x "meta.json" "__pycache__/*"
```

Install it from **Tools → Add-ons → Install from file**.

## Contributing
Report bugs and ideas in [GitHub Issues](https://github.com/Ahm3d-KA/Consistency-Score/issues).

## Privacy
This add-on never sends data anywhere. Everything is computed locally from your review log, and nothing is stored outside Anki's own add-on settings.

## License and Credits
Inspired by Medito's consistency score.

Licensed under the [GNU Affero General Public License v3.0](LICENSE).
