# code-samples

Four pieces of bigger tools I've built. The full versions are private.

![The demo cleaning captions, ranking rentals, scoring links and testing a forecast](img/demo.gif)

| Sample | From | What it shows |
|---|---|---|
| [captions.py](transcripts/captions.py) | Video transcript library | Cleans up rolling captions, adds timestamps and makes search words safe |
| [rank.py](rentals/rank.py) | Rental finder | Removes repeat listings and ranks homes by distance to work |
| [relevance.py](crawler/relevance.py) | Web research crawler | Scores pages and links so the best ones get visited first |
| [blind_test.py](forecasting/blind_test.py) | Data forecasting platform | Hides the answers from a model, then scores its predictions |

## Try them

Needs Python 3.10 or newer. Nothing to install.

```
python demo.py
python -m unittest discover tests
```

The demo runs every sample on made-up data. There are 11 tests.

## The full tools

- **Video transcript library:** turns videos and playlists into searchable text, using speech-to-text when captions are missing.
- **Rental finder:** filters homes by price, size and pets, then ranks them by distance.
- **Web research crawler:** parallel workers, a delay for each site, robots.txt checks and a written report.
- **Data forecasting platform:** about 965,000 match records, tested on hidden seasons, with 135 automated tests.

**Want to see more of one?** [Ask here](https://github.com/LogicalCapybara/LogicalCapybara/issues/new?template=code-request.yml) and tell me which.

## License

© 2026 James Stewart. All rights reserved. You can read it and try it, but please don't reuse or sell it. See [LICENSE](LICENSE).
