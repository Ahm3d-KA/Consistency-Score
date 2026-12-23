### Consistency Score settings

Only change the value after each colon, then click OK. To keep it working:

- Words go in quotes: `"blue"`, not `blue`.
- Numbers have no quotes: `20`, not `"20"`.
- On/off is `true` or `false`, lowercase and without quotes.
- `null` means "not set".
- Don't delete the commas at the ends of lines.

If something breaks, click Restore Defaults.

### What each setting does

- **`harshness`**: how your score reacts to missed and studied days: `"gentle"` (falls slowly, recovers quickly), `"balanced"` (the middle ground between the two), `"challenging"` (falls fast, recovers very slowly) or `"impossible"` (falls as fast as Challenging, takes about 10 years to reach 100%). Challenging and Impossible start at 0%. They replay your whole history from 0%, so switching to them can show a much lower number than you expect.
- **`hide_low_score`**: `true` replaces scores below 50% with "Keep going". `false` (the default) always shows the number.
- **`cards_target`**: how many cards you need to review in a day to get maximum credit.
- **`base_credit`**: the minimum credit (0 to 100) a day earns if you review at least one card. It only matters if `cards_target` is above 1. It also sets how much a single missed day is forgiven: a lone missed day between two study days counts as `base_credit`, up to 50. **Setting it to `0` turns forgiveness off**, so every missed day counts as 0.
- **`style`**: how the score is shown: `"ring"`, `"pill"` (a compact capsule) or `"bar"` (a progress bar).
- **`ignore_data_before`**: reviews before this date are ignored. A date like `"2026-01-31"`, or `null` to use all history.
- **`colour_theme`**: the colour palette. `"green"` or `"blue"`.
- **`show_on`**: where the score appears: `main` (home screen), `deck` (deck screen), `stats` (Stats window). Each is `true` or `false`.
