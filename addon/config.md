### Consistency Score settings

- **`harshness`**: how quickly your score reacts to missed and studied days: `"gentle"` (slowest), `"balanced"` or `"responsive"` (fastest).
- **`cards_target`**: how many cards you need to review in a day to get maximum credit.
- **`base_credit`**: the minimum credit a day earns if you review at least one card.
- **`style`**: how the score is shown: `"ring"`, `"pill"` (a compact capsule) or `"bar"` (a progress bar).
- **`ignore_data_before`**: reviews before this date are ignored. A date like `"2026-01-31"`, or `null` to use all history.
- **`colour_theme`**: the colour palette. `"green"` or `"blue"`.
- **`show_on`**: where the score appears: `main` (home screen), `deck` (deck screen), `stats` (Stats window). Each is `true` or `false`.
