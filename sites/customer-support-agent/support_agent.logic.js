function normalise(text) {
  return String(text || '').toLowerCase();
}

function tokens(text) {
  return normalise(text)
    .replace(/[^a-z0-9$]+/g, ' ')
    .split(/\s+/)
    .filter((word) => word.length > 2 && !['the', 'and', 'for', 'you', 'can', 'this', 'that', 'with', 'have'].includes(word));
}

function classifyIntent(message) {
  const text = normalise(message);
  const patterns = [
    ['pricing', ['price', 'pricing', 'cost', 'quote', 'how much', 'rate', 'rates', 'aud']],
    ['booking', ['book', 'booking', 'appointment', 'available', 'tomorrow', 'today', 'come out', 'onsite', 'visit']],
    ['technical_support', ['broken', 'down', 'not working', 'error', 'fault', 'sensor', 'dashboard', 'website', 'form', 'offline', 'fix']],
    ['refund_or_complaint', ['refund', 'angry', 'annoyed', 'complaint', 'unhappy', 'not happy', 'cancel']],
  ];
  for (const [intent, words] of patterns) {
    if (words.some((word) => text.includes(word))) return intent;
  }
  return 'general_question';
}

function scoreUrgency(message) {
  const text = normalise(message);
  const high = ['everything is down', 'site is down', 'website is down', 'cannot contact', 'no orders', 'urgent', 'emergency', 'offline', 'stopped working'];
  if (high.some((phrase) => text.includes(phrase))) return 'high';
  const medium = ['annoyed', 'frustrated', 'not fixed', 'asap', 'today', 'broken', 'issue'];
  if (medium.some((phrase) => text.includes(phrase))) return 'medium';
  return 'low';
}

function retrieveKnowledge(message, knowledgeBase, limit = 3) {
  const queryTokens = new Set(tokens(message));
  return [...knowledgeBase]
    .map((item) => {
      const searchable = `${item.title || ''} ${(item.tags || []).join(' ')} ${item.answer || ''}`;
      const itemTokens = new Set(tokens(searchable));
      let score = 0;
      for (const token of queryTokens) {
        if (itemTokens.has(token)) score += 2;
        if ((item.tags || []).map(normalise).includes(token)) score += 3;
      }
      return { ...item, score };
    })
    .sort((a, b) => b.score - a.score || String(a.id).localeCompare(String(b.id)))
    .slice(0, limit);
}

function questionsFor(intent, urgency) {
  const common = ['What is the best contact number?', 'What suburb/timezone are you in?'];
  const byIntent = {
    pricing: ['Is this remote support or onsite support?', 'What result do you need from the job?'],
    booking: ['What time windows work for you?', 'Is this urgent today or flexible this week?'],
    technical_support: ['What changed just before it stopped working?', 'Can you send a screenshot/photo of the fault?'],
    refund_or_complaint: ['What outcome would make this right?', 'Do you have the job/order reference?'],
    general_question: ['What are you trying to get done?', 'Is there a deadline?'],
  };
  const urgent = urgency === 'high' ? ['Is the business currently unable to take enquiries/orders?'] : [];
  return [...urgent, ...(byIntent[intent] || byIntent.general_question), ...common].slice(0, 4);
}

function draftReply(message, knowledgeBase) {
  const intent = classifyIntent(message);
  const urgency = scoreUrgency(message);
  const hits = retrieveKnowledge(message, knowledgeBase, 2);
  const answerLines = hits.filter((hit) => hit.score > 0).map((hit) => `- ${hit.answer}`);
  const questions = questionsFor(intent, urgency);
  const urgentLine = urgency === 'high'
    ? '\nI am escalating this as urgent because it sounds like it may be blocking enquiries, sales, or operations.\n'
    : '';
  const reply = [
    'Thanks for the message — I can help with this.',
    urgentLine.trim(),
    answerLines.length ? `Useful info now:\n${answerLines.join('\n')}` : 'I need a little more detail so I can give the right answer.',
    `To move this forward, please reply with:\n${questions.map((q) => `- ${q}`).join('\n')}`,
    'Once I have that, I can confirm the next step and whether this is remote, onsite, or needs escalation.',
  ].filter(Boolean).join('\n\n');
  return { intent, urgency, hits, questions, reply };
}

function createTicket(customer, message, knowledgeBase, now = new Date()) {
  const result = draftReply(message, knowledgeBase);
  const stamp = now.toISOString().slice(0, 10).replace(/-/g, '');
  const shortHash = Math.abs([...String(customer + message)].reduce((acc, ch) => ((acc << 5) - acc + ch.charCodeAt(0)) | 0, 0)).toString().slice(0, 5).padStart(5, '0');
  return {
    id: `CSA-${stamp}-${shortHash}`,
    customer,
    message,
    summary: summarizeConversation(message),
    status: 'drafted',
    intent: result.intent,
    urgency: result.urgency,
    knowledge_ids: result.hits.map((hit) => hit.id),
    questions: result.questions,
    reply: result.reply,
    created_at: now.toISOString(),
    manual_review_required: true,
  };
}

function summarizeConversation(message) {
  const clean = String(message || '').trim().replace(/\s+/g, ' ');
  const key = clean.slice(0, 180);
  return key || 'No customer message supplied';
}

const DEFAULT_KB = [
  {
    id: 'hours',
    title: 'Business hours',
    tags: ['hours', 'open', 'availability'],
    answer: 'We are available Monday to Friday, 8am to 5pm AWST. Urgent faults can be triaged after hours by arrangement.',
  },
  {
    id: 'pricing',
    title: 'Pricing',
    tags: ['price', 'pricing', 'cost', 'quote', 'onsite', 'remote'],
    answer: 'Remote support starts from AUD $49. Onsite Perth support starts from AUD $120 depending on travel and scope.',
  },
  {
    id: 'lead-rescue',
    title: 'Lead rescue faults',
    tags: ['website', 'form', 'lead', 'email', 'enquiry', 'orders'],
    answer: 'For website/contact-form faults, send the URL, what the customer sees, when it last worked, and where notifications should arrive.',
  },
  {
    id: 'hydro-sensor',
    title: 'Hydroponics sensor support',
    tags: ['hydroponics', 'sensor', 'ph', 'ec', 'dashboard'],
    answer: 'For hydroponics sensors, capture pH, EC, temperature, power state, photos, and the latest dashboard reading before booking support.',
  },
];

if (typeof window !== 'undefined') {
  window.CustomerSupportAgent = { classifyIntent, scoreUrgency, retrieveKnowledge, draftReply, createTicket, summarizeConversation, DEFAULT_KB };
}

module.exports = { classifyIntent, scoreUrgency, retrieveKnowledge, draftReply, createTicket, summarizeConversation, DEFAULT_KB };
