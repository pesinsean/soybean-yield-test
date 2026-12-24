// Checks that what the page says matches results.json. Run: node tests/results.test.js
const assert = require('assert'),
  R = require('../results.js'),
  J = require('../results.json');
let n = 0;
const t = (name, f) => {
    f();
    n++;
    console.log('ok', name);
  },
  r = Math.round;
t('results.js and results.json hold the same numbers', () => assert.deepEqual(R, J));
t('the usual test: model misses by 11%, simple average by 18%', () =>
  assert.deepEqual([r(R.mixed.model.miss), r(R.mixed.simple.miss)], [11, 18]),
);
t('new counties: 11% and 17%', () =>
  assert.deepEqual([r(R.new_county.model.miss), r(R.new_county.simple.miss)], [11, 17]),
);
t('new years: 17% for both', () =>
  assert.deepEqual([r(R.new_year.all.model.miss), r(R.new_year.all.simple.miss)], [17, 17]),
);
t('earlier years only: 13% and 15%, too low every year', () => {
  assert.deepEqual([r(R.next_year.all.model.miss), r(R.next_year.all.simple.miss)], [13, 15]);
  for (const y of [2014, 2015, 2016, 2017]) assert.ok(R.next_year[y].model.bias < 0);
});
t('warming: one loss, five gains of 1% to 3%', () => {
  const v = Object.values(R.warming);
  assert.equal(v.filter((x) => x < 0).length, 1);
  for (const x of v.filter((x) => x > 0)) assert.ok(r(x) >= 1 && r(x) <= 3);
});
t('every record is predicted once', () => assert.equal(R.new_year.all.model.n, R.rows));
t('2016 had the best average yield', () =>
  assert.equal(
    R.years.reduce((a, b) => (R.new_year[b].yield > R.new_year[a].yield ? b : a)),
    2016,
  ),
);
console.log(n + ' checks passed');
