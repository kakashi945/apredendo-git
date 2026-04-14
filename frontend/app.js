const qs = (selector) => document.querySelector(selector);

const byId = {
  apiUrl: qs('#apiUrl'),
  userResult: qs('#userResult'),
  venueResult: qs('#venueResult'),
  checkinResult: qs('#checkinResult'),
  discoverResult: qs('#discoverResult'),
  swipeResult: qs('#swipeResult'),
  partnerResult: qs('#partnerResult'),
  cards: qs('#cards'),
};

const getApiBase = () => byId.apiUrl.value.trim().replace(/\/$/, '');

async function api(path, options = {}) {
  const base = getApiBase();
  const response = await fetch(`${base}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...options,
  });

  const text = await response.text();
  const data = text ? JSON.parse(text) : null;
  if (!response.ok) {
    throw new Error(data?.detail || 'Erro na API');
  }
  return data;
}

function serialize(form) {
  const fd = new FormData(form);
  return Object.fromEntries(fd.entries());
}

function numberize(payload, keys) {
  for (const key of keys) {
    if (payload[key] !== undefined) payload[key] = Number(payload[key]);
  }
  return payload;
}

qs('#userForm').addEventListener('submit', async (event) => {
  event.preventDefault();
  try {
    const payload = serialize(event.target);
    const photos = payload.photos ? payload.photos.split(',').map((p) => p.trim()).filter(Boolean) : [];
    delete payload.photos;
    const data = await api('/users', {
      method: 'POST',
      body: JSON.stringify({ ...payload, photos }),
    });
    byId.userResult.textContent = `Usuário criado com sucesso. user_id=${data.id}`;
  } catch (error) {
    byId.userResult.textContent = error.message;
  }
});

qs('#venueForm').addEventListener('submit', async (event) => {
  event.preventDefault();
  try {
    const payload = numberize(serialize(event.target), ['latitude', 'longitude', 'radius_meters']);
    const data = await api('/venues', { method: 'POST', body: JSON.stringify(payload) });
    byId.venueResult.textContent = `Local criado. venue_id=${data.id}`;
    qs('#qrVenueId').value = data.id;
  } catch (error) {
    byId.venueResult.textContent = error.message;
  }
});

qs('#generateQrBtn').addEventListener('click', async () => {
  try {
    const venueId = Number(qs('#qrVenueId').value);
    if (!venueId) throw new Error('Informe um venue_id válido');
    const data = await api(`/venues/${venueId}/qr-tokens`, {
      method: 'POST',
      body: JSON.stringify({ expires_in_minutes: 15 }),
    });
    byId.venueResult.textContent = `QR gerado: ${data.token}`;
  } catch (error) {
    byId.venueResult.textContent = error.message;
  }
});

qs('#checkinForm').addEventListener('submit', async (event) => {
  event.preventDefault();
  try {
    const payload = numberize(serialize(event.target), ['user_id', 'latitude', 'longitude']);
    const data = await api('/checkins/scan', { method: 'POST', body: JSON.stringify(payload) });
    byId.checkinResult.textContent = data.message;
  } catch (error) {
    byId.checkinResult.textContent = error.message;
  }
});

qs('#discoverBtn').addEventListener('click', async () => {
  byId.cards.innerHTML = '';
  try {
    const venueId = Number(qs('#discoverVenueId').value);
    const userId = Number(qs('#discoverUserId').value);
    if (!venueId || !userId) throw new Error('Preencha venue_id e seu user_id');

    const users = await api(`/venues/${venueId}/discover?user_id=${userId}`);
    if (!users.length) {
      byId.discoverResult.textContent = 'Nenhum usuário ativo neste local agora.';
      return;
    }

    users.forEach((user) => {
      const card = document.createElement('article');
      card.className = 'user-card';
      card.innerHTML = `
        <h3>${user.name} (#${user.id})</h3>
        <p>${user.bio || 'Sem bio no momento.'}</p>
      `;
      byId.cards.appendChild(card);
    });

    byId.discoverResult.textContent = `${users.length} perfis encontrados.`;
  } catch (error) {
    byId.discoverResult.textContent = error.message;
  }
});

qs('#swipeForm').addEventListener('submit', async (event) => {
  event.preventDefault();
  try {
    const payload = numberize(serialize(event.target), ['user_id', 'target_user_id', 'venue_id']);
    const data = await api('/swipes', { method: 'POST', body: JSON.stringify(payload) });
    byId.swipeResult.textContent = data.message;
  } catch (error) {
    byId.swipeResult.textContent = error.message;
  }
});

qs('#partnerMsgForm').addEventListener('submit', async (event) => {
  event.preventDefault();
  try {
    const payload = numberize(serialize(event.target), ['venue_id', 'match_id']);
    const data = await api('/partner/messages', { method: 'POST', body: JSON.stringify(payload) });
    byId.partnerResult.textContent = `Mensagem #${data.id} enviada.`;
  } catch (error) {
    byId.partnerResult.textContent = error.message;
  }
});
