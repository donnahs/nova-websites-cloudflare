const fs = require('fs');
const path = require('path');

const SOURCE_CSV = '/home/donnahs/projects/_active/perth-no-website-leads/perth_no_website_leads_outreach_priority.csv';
const OUT_DIR = __dirname;
const OUT_CSV = path.join(OUT_DIR, 'data', 'lead-rescue-20.csv');
const OUT_JSON = path.join(OUT_DIR, 'data', 'lead-rescue-20.json');

const preferredCategories = new Set([
  'car_repair',
  'electrician',
  'plumber',
  'hvac',
  'air_conditioning',
  'builder',
  'construction',
  'locksmith',
  'veterinary',
  'fitness_centre',
  'hairdresser',
  'beauty',
]);

function parseCsv(text) {
  const rows = [];
  let cell = '';
  let row = [];
  let quoted = false;
  for (let i = 0; i < text.length; i += 1) {
    const char = text[i];
    const next = text[i + 1];
    if (char === '"' && quoted && next === '"') {
      cell += '"';
      i += 1;
    } else if (char === '"') {
      quoted = !quoted;
    } else if (char === ',' && !quoted) {
      row.push(cell);
      cell = '';
    } else if ((char === '\n' || char === '\r') && !quoted) {
      if (char === '\r' && next === '\n') i += 1;
      row.push(cell);
      if (row.some((value) => value.trim())) rows.push(row);
      row = [];
      cell = '';
    } else {
      cell += char;
    }
  }
  if (cell || row.length) {
    row.push(cell);
    rows.push(row);
  }
  return rows;
}

function csvEscape(value) {
  const s = String(value ?? '');
  if (/[",\n\r]/.test(s)) return `"${s.replace(/"/g, '""')}"`;
  return s;
}

function slugStatus(row) {
  if (row.category === 'car_repair') return 'priority-auto';
  if (['electrician', 'plumber', 'hvac', 'air_conditioning'].includes(row.category)) return 'priority-tradie';
  if (['hairdresser', 'beauty', 'fitness_centre'].includes(row.category)) return 'booking-business';
  if (['veterinary', 'clinic', 'doctors', 'dentist'].includes(row.category)) return 'high-value-bookings';
  return 'service-business';
}

function loadLeads() {
  const text = fs.readFileSync(SOURCE_CSV, 'utf8');
  const [headers, ...data] = parseCsv(text);
  return data.map((values) => Object.fromEntries(headers.map((h, i) => [h, values[i] || ''])));
}

function selectLeads(leads, limit = 20) {
  const scored = leads
    .filter((lead) => lead.name && lead.phone && lead.google_maps_url && lead.verification_status.includes('needs'))
    .map((lead) => {
      const categoryScore = preferredCategories.has(lead.category) ? 30 : 0;
      const mattFitScore = /repair|auto|electric|plumb|hvac|builder|construction|locksmith/i.test(`${lead.category} ${lead.name} ${lead.pitch_angle}`) ? 35 : 0;
      const phoneScore = lead.phone ? 20 : 0;
      const suburbScore = lead.suburb ? 10 : 0;
      const serviceScore = /repair|auto|electric|plumb|hair|beauty|fitness|vet|clinic|lawyer|builder|service/i.test(`${lead.category} ${lead.pitch_angle}`) ? 20 : 0;
      const score = categoryScore + mattFitScore + phoneScore + suburbScore + serviceScore;
      return { ...lead, outreach_score: score, outreach_status: 'Needs manual GBP check', segment: slugStatus(lead) };
    })
    .sort((a, b) => b.outreach_score - a.outreach_score || a.name.localeCompare(b.name));

  const picked = [];
  const seen = new Set();
  for (const lead of scored) {
    const key = lead.name.toLowerCase();
    if (seen.has(key)) continue;
    seen.add(key);
    picked.push(lead);
    if (picked.length === limit) break;
  }
  return picked;
}

function writeOutputs(leads) {
  fs.mkdirSync(path.join(OUT_DIR, 'data'), { recursive: true });
  const headers = [
    'name', 'category', 'phone', 'address', 'suburb', 'segment', 'outreach_score',
    'outreach_status', 'google_maps_url', 'web_search_url', 'pitch_angle', 'lead_reason', 'notes'
  ];
  const csv = [headers.join(','), ...leads.map((lead) => headers.map((h) => csvEscape(h === 'notes' ? '' : lead[h])).join(','))].join('\n');
  fs.writeFileSync(OUT_CSV, csv);
  fs.writeFileSync(OUT_JSON, JSON.stringify(leads, null, 2));
  return { csv: OUT_CSV, json: OUT_JSON };
}

if (require.main === module) {
  const leads = selectLeads(loadLeads(), 20);
  const outputs = writeOutputs(leads);
  console.log(`[OK] selected ${leads.length} leads`);
  console.log(`[OK] wrote ${outputs.csv}`);
  console.log(`[OK] wrote ${outputs.json}`);
  console.log(`[TOP] ${leads[0]?.name} - ${leads[0]?.phone}`);
}

module.exports = { parseCsv, loadLeads, selectLeads, writeOutputs };
