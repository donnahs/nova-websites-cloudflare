const script = `Hey [Name], I am local in Perth. I was checking local service businesses and noticed [Business] may be able to capture more quote requests from the traffic/calls you already get.

I build simple Lead Rescue systems: quote page, instant alerts, lead log, follow-up reminders, and AI-assisted reply drafts with manual approval.

I am doing a few $299 Lead Rescue Audits this week. You get a 10-point check, 3 quick fixes, and one practical automation idea.

Want me to send a quick example?`;

let leads = [];
let currentFilter = 'all';

function escapeHtml(text) {
  return String(text || '').replace(/[&<>"]/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[char]));
}

function personalise(lead) {
  return script
    .replace('[Name]', lead.name.split(' ')[0])
    .replace('[Business]', lead.name);
}

function render() {
  const list = document.querySelector('#leadList');
  const visible = currentFilter === 'all' ? leads : leads.filter((lead) => lead.segment === currentFilter);
  list.innerHTML = visible.map((lead, index) => `
    <article class="lead-card">
      <p class="eyebrow">#${index + 1} · ${escapeHtml(lead.segment)}</p>
      <h3>${escapeHtml(lead.name)}</h3>
      <div class="badges">
        <span class="badge hot">score ${escapeHtml(lead.outreach_score)}</span>
        <span class="badge">${escapeHtml(lead.category)}</span>
        <span class="badge">manual GBP check</span>
      </div>
      <p><strong>Phone:</strong> ${escapeHtml(lead.phone)}</p>
      <p><strong>Address:</strong> ${escapeHtml([lead.address, lead.suburb].filter(Boolean).join(', '))}</p>
      <p><strong>Pitch:</strong> ${escapeHtml(lead.pitch_angle)}</p>
      <div class="card-actions">
        <a class="button ghost" href="${lead.google_maps_url}" target="_blank" rel="noreferrer">Maps</a>
        <a class="button ghost" href="${lead.web_search_url}" target="_blank" rel="noreferrer">Web check</a>
        <button data-copy="${escapeHtml(lead.name)}">Copy msg</button>
      </div>
    </article>
  `).join('');

  list.querySelectorAll('[data-copy]').forEach((button) => {
    button.addEventListener('click', async () => {
      const lead = leads.find((item) => item.name === button.dataset.copy);
      await navigator.clipboard.writeText(personalise(lead));
      button.textContent = 'Copied';
      setTimeout(() => { button.textContent = 'Copy msg'; }, 1200);
    });
  });
}

async function start() {
  const res = await fetch('data/lead-rescue-20.json');
  leads = await res.json();
  render();
}

document.querySelectorAll('[data-filter]').forEach((button) => {
  button.addEventListener('click', () => {
    currentFilter = button.dataset.filter;
    render();
  });
});

document.querySelector('#copyBest').addEventListener('click', async () => {
  await navigator.clipboard.writeText(script);
  document.querySelector('#copyBest').textContent = 'Copied';
  setTimeout(() => { document.querySelector('#copyBest').textContent = 'Copy first-message script'; }, 1200);
});

start().catch((error) => {
  document.querySelector('#leadList').innerHTML = `<p>Could not load leads: ${escapeHtml(error.message)}</p>`;
});
