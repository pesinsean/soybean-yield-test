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

## Background

This started as coursework in a Duke course on machine learning (ENV 514) that I took in fall 2026. It's a solo project, published in December 2026. The course assignment isn't included.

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

## Method

1. Train a random forest to predict a county's yield from weather, soil moisture and fertilizer use.
2. Test it four ways: on random records, on counties it hasn't seen, on a year it hasn't seen, and as a real forecast that uses only earlier years.
3. Compare each result with a simple average, so the model has to earn its place.

## Check against published numbers

The data file doesn't name its source, so I compared its average yield with USDA's national figures, in bushels per acre:

| Year | This data | USDA | Difference |
|---|---|---|---|
| 2012 | 38.7 | 40.0 | -3.3% |
| 2013 | 43.7 | 44.0 | -0.6% |
| 2014 | 47.4 | 47.5 | -0.1% |
| 2015 | 49.1 | 48.0 | +2.3% |
| 2016 | 53.8 | 52.1 | +3.3% |

They're close, and they'd differ a little anyway: this is a plain average across counties in 12 states, and USDA's covers the whole country and counts bigger growers more. The USDA figures are as printed in January 2017. I didn't check 2017.

## About the data

The model used 4,716 yearly records from 907 counties, 2012 to 2017. The file came with a course and doesn't name its source, so it isn't included here. To run `evaluate.py` on your own data, make a CSV with the columns listed at the top of that file.

## Limits

- Six years is a short record, and 2012 was a severe drought.
- The model doesn't know about better seeds or farming methods.
- The warming test raises only the average temperature, not rain, soil moisture or air dryness.
- Only a random forest was tested here.

## Source for the check

USDA National Agricultural Statistics Service, U.S. soybean yield, 2012 to 2016, https://mssoy.org/sites/default/files/documents/soy-yield-national-nass-2012-2016.pdf

Built with Claude.

## License

The code, tests and web page are under the MIT license. See [LICENSE](LICENSE). The county data isn't included, so it isn't covered.
