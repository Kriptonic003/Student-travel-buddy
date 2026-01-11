const map = L.map('map').setView([9.9312, 76.2673], 11);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);

const findBtn = document.getElementById('findBtn');
const results = document.getElementById('results');

const chatInput = document.getElementById('chatInput');
const chatSend = document.getElementById('chatSend');
const chatMessages = document.getElementById('chatMessages');

let userLocation = null;
let markers = [];

// Get current location
navigator.geolocation.getCurrentPosition(
  pos => {
    userLocation = {
      lat: pos.coords.latitude,
      lon: pos.coords.longitude,
    };
  },
  err => alert('Location permission denied')
);

// Find nearby places
findBtn.onclick = async () => {
  if (!userLocation) {
    alert('Waiting for location...');
    return;
  }

  results.innerHTML = '🔄 Loading places...';
  markers.forEach(m => map.removeLayer(m));
  markers = [];

  try {
    const res = await fetch('http://127.0.0.1:8000/suggest', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(userLocation),
    });

    if (!res.ok) throw new Error('Backend not reachable');

    const data = await res.json();
    results.innerHTML = '';

    data.places.forEach(p => {
      results.innerHTML += `
        <div class="place">
          <b>${p.name}</b><br>
          Distance: ${p.distance} km<br>
          Travel: ${p.travel_mode} (${p.cost})
        </div>
      `;

      markers.push(
        L.marker([p.coordinates[1], p.coordinates[0]])
          .addTo(map)
          .bindPopup(p.name)
      );
    });
  } catch (e) {
    console.error(e);
    results.innerHTML = '❌ Backend not running';
  }
};

// Chat with Gemini
chatSend.onclick = async () => {
  const msg = chatInput.value.trim();
  if (!msg) return;

  chatMessages.innerHTML += `<p><b>You:</b> ${msg}</p>`;
  chatInput.value = '';

  const res = await fetch('http://127.0.0.1:8000/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message: msg }),
  });

  const data = await res.json();
  chatMessages.innerHTML += `<p><b>AI:</b> ${data.reply}</p>`;
};
