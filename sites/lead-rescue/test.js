const assert = require('assert');
const { parseCsv, loadLeads, selectLeads } = require('./build_leads.js');

const parsed = parseCsv('name,phone\n"A, B",123\nC,456\n');
assert.deepStrictEqual(parsed[1], ['A, B', '123'], 'CSV parser handles quoted commas');

const sourceLeads = loadLeads();
assert(sourceLeads.length >= 20, 'source lead CSV should have at least 20 rows');

const picked = selectLeads(sourceLeads, 20);
assert.strictEqual(picked.length, 20, 'selects 20 leads');
assert(picked.every((lead) => lead.phone), 'all selected leads have phone numbers');
assert(picked.every((lead) => lead.google_maps_url), 'all selected leads have Google Maps URLs');
assert(picked.every((lead) => lead.outreach_status === 'Needs manual GBP check'), 'all selected leads require manual verification');
assert(picked[0].outreach_score >= picked[picked.length - 1].outreach_score, 'leads sorted by score');

console.log('All Lead Rescue outreach pack tests passed.');
