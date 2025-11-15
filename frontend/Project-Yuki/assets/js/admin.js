// ======================================
// PROJECT YUKI - ADMIN PANEL
// ======================================

const API_URL = 'http://localhost:5000/api';

// Verificar autenticación
const userId = localStorage.getItem('userId');
const username = localStorage.getItem('username');
const userRole = localStorage.getItem('userRole');
const firstName = localStorage.getItem('firstName');

if (!userId || (userRole !== 'Manager' && userRole !== 'Content_Admin')) {
  window.location.href = 'index.html';
}

// Mostrar rol
const adminRoleText = document.getElementById('adminRole');
if (adminRoleText) {
  adminRoleText.textContent = `${firstName || username} | ${userRole}`;
}

// Cargar métricas al iniciar
document.addEventListener('DOMContentLoaded', () => {
  loadOverviewMetrics();
});

async function loadOverviewMetrics() {
  const statsGrid = document.getElementById('statsGrid');
  const topSongsSection = document.getElementById('topSongsSection');

  try {
    const response = await fetch(`${API_URL}/metrics/overview?role=${userRole}`);
    const data = await response.json();

    if (response.ok) {
      // Mostrar estadísticas en cards
      statsGrid.innerHTML = `
        <div class="stat-card">
          <div class="stat-number">${data.totalUsers || 0}</div>
          <div class="stat-label">Total Usuarios</div>
        </div>
        <div class="stat-card">
          <div class="stat-number">${data.totalMusicians || 0}</div>
          <div class="stat-label">Músicos</div>
        </div>
        <div class="stat-card">
          <div class="stat-number">${data.totalListeners || 0}</div>
          <div class="stat-label">Listeners</div>
        </div>
        <div class="stat-card">
          <div class="stat-number">${data.totalSongs || 0}</div>
          <div class="stat-label">Canciones</div>
        </div>
        <div class="stat-card">
          <div class="stat-number">${data.totalAlbums || 0}</div>
          <div class="stat-label">Álbumes</div>
        </div>
        <div class="stat-card">
          <div class="stat-number">${data.totalPlays || 0}</div>
          <div class="stat-label">Reproducciones</div>
        </div>
      `;

      // Mostrar top canciones
      if (data.topSongs && data.topSongs.length > 0) {
        topSongsSection.innerHTML = '<div class="data-table">';
        topSongsSection.innerHTML += `
          <table class="table">
            <thead>
              <tr>
                <th>#</th>
                <th>Canción</th>
                <th>Artista</th>
                <th>Reproducciones</th>
              </tr>
            </thead>
            <tbody>
        `;

        data.topSongs.forEach((song, index) => {
          topSongsSection.innerHTML += `
            <tr>
              <td>${index + 1}</td>
              <td>${song.title}</td>
              <td>${song.artist}</td>
              <td>${song.playCount}</td>
            </tr>
          `;
        });

        topSongsSection.innerHTML += '</tbody></table></div>';
      } else {
        topSongsSection.innerHTML = '<p style="text-align:center; color:var(--text-secondary);">No hay canciones aún</p>';
      }

    } else {
      statsGrid.innerHTML = `<p style="color:var(--neon-red);">Error: ${data.error}</p>`;
    }
  } catch (err) {
    console.error('Error:', err);
    statsGrid.innerHTML = '<p style="color:var(--neon-red);">Error de conexión con el servidor</p>';
  }
}

function showSection(section) {
  const dynamicSection = document.getElementById('dynamicSection');
  
  switch(section) {
    case 'songs':
      dynamicSection.innerHTML = '<h2 class="section-title">🎵 GESTIÓN DE CANCIONES</h2><p style="text-align:center;">Funcionalidad en desarrollo</p>';
      break;
    case 'users':
      dynamicSection.innerHTML = '<h2 class="section-title">👥 GESTIÓN DE USUARIOS</h2><p style="text-align:center;">Funcionalidad en desarrollo</p>';
      break;
    case 'requests':
      dynamicSection.innerHTML = '<h2 class="section-title">📝 PETICIONES DE MÚSICOS</h2><p style="text-align:center;">Funcionalidad en desarrollo</p>';
      break;
  }
}

function logout() {
  if (confirm('¿Estás seguro que deseas salir?')) {
    localStorage.clear();
    window.location.href = 'index.html';
  }
}