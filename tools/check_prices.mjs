// Run with Node.js. These simple CSV files contain no commas within fields.
import { readFileSync } from 'node:fs';

function checkPrices(files) {
  function rows(file) {
    const [header, ...lines] = files[file].trim().split(/\r?\n/);
    const fields = header.split(',');
    return lines.map(line => {
      const cols = line.split(',');
      if (cols.length !== fields.length) throw Error('Unexpected columns in ' + file);
      return Object.fromEntries(fields.map((f, i) => [f, cols[i]]));
    });
  }
  function check(condition, message) {
    if (!condition) throw Error(message);
  }
  const parts = rows('models/parts.csv');
  const estimates = rows('quotes/pla-estimates.csv');
  const quotes = rows('quotes/calculators.csv');
  const result = [];
  const variants = ['0.5', '0.8', '1.0'];
  const cents = n => Math.round(n * 100);
  check(parts.length === 6 && estimates.length === 3, 'Unexpected number of parts or scenarios');
  for (const w of variants) {
    const group = parts.filter(p => p.wall_mm === w);
    const e = estimates.find(r => r.wall_mm === w);
    check(e && group.length === 2 && ['upper', 'lower'].every(name =>
      group.some(p => p.part === name && p.quantity_for_pair === '2')), 'Wrong BOM for ' + w);
    const v = group.reduce((a, p) => a + Number(p.volume_cm3_each) * Number(p.quantity_for_pair), 0);
    const g = 1.24 * v;
    check(v.toFixed(5) === e.volume_cm3_set, 'Volume ' + w);
    const expected = {
      al_g_set: 2.68 * v, pla_g_set: g, own_filament_eur: g * 0.02,
      '3dzelle_estimate_shipped_eur': Math.max(20, g * 0.27) + 6.99,
      schumacher_estimate_shipped_eur: Math.max(15, g * 0.30) + 6.50 + 6.90
    };
    for (const [k, n] of Object.entries(expected)) check(n.toFixed(2) === e[k], w + ' ' + k);
    result.push([w, '3DZelle PLA estimate, shipped', e['3dzelle_estimate_shipped_eur']]);
    for (const vendor of ['Unionfab', 'PCBWay']) {
      check(quotes.filter(q => q.supplier === vendor && q.format === 'STEP' &&
        q.wall_mm === w).length === 1, 'Expected one STEP quote per supplier and wall');
    }
  }
  for (const q of quotes) {
    check(q.n_lower === '2' && q.n_upper === '2', 'Quantities');
    check(cents(q.lower_lot_usd) + cents(q.upper_lot_usd) === cents(q.production_usd), 'Lots');
    const ships = q.shipping_de_usd !== '';
    check(ships === (q.supplier === 'PCBWay'), 'Shipping data');
    check(cents(q.production_usd) + (ships ? cents(q.shipping_de_usd) : 0) === cents(q.subtotal_usd), 'Subtotal');
    result.push([q.wall_mm, q.supplier + ' ' + q.format + (ships ? ' shipped' : ' excl. shipping'),
      (Number(q.subtotal_usd) * 1.19 / 1.0695).toFixed(2)]);
  }
  return result;
}

const files = ["models/parts.csv","quotes/pla-estimates.csv","quotes/calculators.csv"];
const data = Object.fromEntries(files.map(f => [f, readFileSync(new URL('../' + f, import.meta.url), 'utf8')]));
console.table(checkPrices(data).map(([wall_mm, scenario, eur]) => ({wall_mm, scenario, eur})));
