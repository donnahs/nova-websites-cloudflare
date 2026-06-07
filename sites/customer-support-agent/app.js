const presets = {
  lead: 'Hi, my website contact form is broken and customers cannot contact me. Can you fix it today?',
  pricing: 'How much does onsite Perth support cost and can I get a quote before booking?',
  hydro: 'My hydroponics pH sensor dashboard has stopped updating. The EC reading looks wrong too.',
  complaint: 'I am annoyed this still is not fixed. I need someone to call me and sort it out.',
};

const $ = (id) => document.getElementById(id);
const agent = window.CustomerSupportAgent;

function badge(value) {
  return `<span class="badge ${value}">${value}</span>`;
}

function render() {
  const ticket = agent.createTicket($('customer').value, $('message').value, agent.DEFAULT_KB, new Date());
  $('ticketMeta').innerHTML = `
    <dt>ID</dt><dd>${ticket.id}</dd>
    <dt>Intent</dt><dd>${badge(ticket.intent)}</dd>
    <dt>Urgency</dt><dd>${badge(ticket.urgency)}</dd>
    <dt>Status</dt><dd>${ticket.status}</dd>
    <dt>Review</dt><dd>${ticket.manual_review_required ? 'manual approval required' : 'auto-send allowed'}</dd>
  `;
  $('reply').textContent = ticket.reply;
  $('knowledge').innerHTML = ticket.knowledge_ids.map((id) => {
    const item = agent.DEFAULT_KB.find((row) => row.id === id);
    return `<li><strong>${item?.title || id}</strong><br>${item?.answer || ''}</li>`;
  }).join('');
  $('json').textContent = JSON.stringify(ticket, null, 2);
}

$('preset').addEventListener('change', () => {
  $('message').value = presets[$('preset').value];
  render();
});
$('run').addEventListener('click', render);
$('copyReply').addEventListener('click', async () => {
  await navigator.clipboard.writeText($('reply').textContent);
  $('copyReply').textContent = 'Copied';
  setTimeout(() => $('copyReply').textContent = 'Copy reply', 1000);
});

$('message').value = presets.lead;
render();
