# Soybean model, tested on new years

[![Test](https://github.com/pesinsean/soybean-yield-test/actions/workflows/test.yml/badge.svg)](https://github.com/pesinsean/soybean-yield-test/actions/workflows/test.yml)

Can weather, soil moisture and fertilizer use predict a U.S. county's soybean yield? It depends on how you test the model.

| Test | Model's average miss | Simple average's miss |
|---|---|---|
| Random records (the usual test) | 11% | 18% |
| Counties the model hasn't seen | 11% | 17% |
| A year the model hasn't seen | 17% | 17% |
| A real forecast: earlier years only, 2014 to 2017 | 13% | 15% |

The usual test mixes the years together, so the model has already seen each year's weather and harvest in nearby counties. On a year it hadn't seen, it did no better than using each county's average.

The model also isn't ready to say what warming would do. Six versions, each missing one year, put the effect of 1°C anywhere from a 0.6% loss to a 2.9% gain.

**[Open the interactive page](https://pesinsean.github.io/soybean-yield-test/)**

[![The soybean yield page: model error by hidden year compared with a county average](docs/screenshot.png)](https://pesinsean.github.io/soybean-yield-test/)

## What's here

| File | What it does |
|---|---|
| `evaluate.py` | Trains the model and runs every test |
| `results.json`, `results.js` | The summary numbers it writes |
| `index.html` | The interactive page. Open it in a browser |
| `tests/results.test.js` | Checks that the page's numbers match the results |
| `tests/synthetic.py` | Runs the whole evaluation on made-up data |

## Run it

```bash
pip install -r requirements.txt
python tests/synthetic.py
node tests/results.test.js
```

The versions in `requirements.txt` are pinned and need Python 3.12 or newer. They were pinned after `results.json` was made, so rerunning `evaluate.py` on the original data could change its numbers slightly.

CI also checks the JavaScript with ESLint. To do the same, run `npm ci` and then `npm run lint`.

## About the data

The model used 4,716 yearly records from 907 counties, 2012 to 2017. The file came with a course and doesn't name its source, so it isn't included here. To run `evaluate.py` on your own data, make a CSV with the columns listed at the top of that file.

## Limits

- Six years is a short record, and 2012 was a severe drought.
- The model doesn't know about better seeds or farming methods.
- The warming test raises only the average temperature, not rain, soil moisture or air dryness.
- Only a random forest was tested here.

This started in a Duke course on machine learning (ENV 514) in fall 2026. Sean Pesin and Claude built it together. The course assignment isn't included.

## License

The code, tests and web page are under the MIT license. See [LICENSE](LICENSE). The county data isn't included, so it isn't covered.
