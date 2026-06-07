const assert = require('assert');
const {
  classifyIntent,
  scoreUrgency,
  retrieveKnowledge,
  draftReply,
  createTicket,
  summarizeConversation,
} = require('./support_agent.logic.js');

const kb = [
  {
    id: 'hours',
    title: 'Business hours',
    tags: ['hours', 'open', 'availability'],
    answer: 'We are available Monday to Friday, 8am to 5pm AWST. Urgent faults can be triaged after hours by arrangement.',
  },
  {
    id: 'pricing',
    title: 'Pricing',
    tags: ['price', 'cost', 'quote', 'onsite'],
    answer: 'Remote support starts from AUD $49. Onsite Perth support starts from AUD $120 depending on travel and scope.',
  },
  {
    id: 'hydro-sensor',
    title: 'Hydroponics sensor support',
    tags: ['hydroponics', 'sensor', 'ph', 'ec', 'dashboard'],
    answer: 'For hydroponics sensors, capture pH, EC, temperature, power state, photos, and the latest dashboard reading before booking support.',
  },
];

function test(name, fn) {
  try {
    fn();
    console.log(`[PASS] ${name}`);
  } catch (error) {
    console.error(`[FAIL] ${name}`);
    throw error;
  }
}

test('classifies pricing/support/booking intents', () => {
  assert.equal(classifyIntent('How much does onsite support cost?'), 'pricing');
  assert.equal(classifyIntent('Can you book me in tomorrow?'), 'booking');
  assert.equal(classifyIntent('My dashboard is down and sensors stopped'), 'technical_support');
});

test('scores urgency from outage and angry language', () => {
  assert.equal(scoreUrgency('Everything is down, no orders can come through'), 'high');
  assert.equal(scoreUrgency('I am annoyed this has not been fixed'), 'medium');
  assert.equal(scoreUrgency('What are your opening hours?'), 'low');
});

test('retrieves relevant knowledge by tags and text overlap', () => {
  const hits = retrieveKnowledge('hydroponics pH sensor dashboard problem', kb, 2);
  assert.equal(hits[0].id, 'hydro-sensor');
  assert.equal(hits.length, 2);
});

test('drafts reply with answer, questions and escalation when urgent', () => {
  const result = draftReply('Everything is down and I need onsite help', kb);
  assert.equal(result.intent, 'booking');
  assert.equal(result.urgency, 'high');
  assert.match(result.reply, /Thanks for the message/);
  assert.match(result.reply, /escalating this as urgent/i);
  assert.ok(result.questions.length >= 2);
});

test('creates stable ticket object for manual review', () => {
  const ticket = createTicket('cust@example.com', 'Need a quote for onsite Perth support', kb, new Date('2026-06-05T08:00:00+08:00'));
  assert.equal(ticket.customer, 'cust@example.com');
  assert.equal(ticket.status, 'drafted');
  assert.equal(ticket.intent, 'pricing');
  assert.ok(ticket.id.startsWith('CSA-20260605-'));
  assert.ok(ticket.reply.includes('AUD'));
});

test('summarizes conversation into useful operator notes', () => {
  const summary = summarizeConversation('Hi, my website form is broken and customers cannot contact me. Can you fix it today?');
  assert.match(summary, /website form/i);
  assert.match(summary, /today/i);
});

console.log('All customer support agent tests passed.');
