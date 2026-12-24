// Checks the JavaScript files and the scripts inside index.html. Run: npm run lint
const js = require('@eslint/js'),
  html = require('eslint-plugin-html'),
  globals = require('globals');

module.exports = [
  js.configs.recommended,
  { files: ['**/*.js'], languageOptions: { sourceType: 'commonjs', globals: globals.node } },
  {
    files: ['**/*.html'],
    plugins: { html },
    languageOptions: { sourceType: 'script', globals: { ...globals.browser, RESULTS: 'readonly' } },
  },
  // Pages still work when the browser blocks saved settings, so those catches are empty.
  { rules: { 'no-empty': ['error', { allowEmptyCatch: true }] } },
];
