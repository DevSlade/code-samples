# code-samples

Four small pieces of bigger tools I've directed. The full tools are private, but these show how they think.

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

**Want to see more of one?** [Ask here](https://github.com/DevSlade/DevSlade/issues/new?template=code-request.yml) and tell me which.

## How they were made

I set the requirements, directed AI coding agents to build them, and tested the results.

The tool opens with a short intro. On Windows, press any key to skip it. Set `NO_BANNER=1` to turn it off.

## License

Copyright (c) 2026 James Stewart (DevSlade). All rights reserved. You're welcome to read it and try it, but not to reuse or sell it. See [LICENSE](LICENSE).

More of my work: [jamesstewartdev.github.io](https://jamesstewartdev.github.io/)
