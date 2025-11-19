// ======================================
// PROJECT YUKI - MUSIC LIBRARY
// ======================================

const API_URL = 'http://localhost:5000/api';
let allSongs = [];
let currentFilter = 'all';

// Verificar autenticación
const userId = localStorage.getItem('userId');
const username = localStorage.getItem('username');
const userRole = localStorage.getItem('userRole');
const firstName = localStorage.getItem('firstName');

if (!userId) {
  window.location.href = 'index.html';
}

// Mostrar bienvenida
const welcomeText = document.getElementById('welcomeText');
if (welcomeText) {
  welcomeText.textContent = `Bienvenido, ${firstName || username} | ${userRole}`;
}

// Cargar canciones al iniciar
document.addEventListener('DOMContentLoaded', () => {
  loadSongs();
});

// Función para cargar todas las canciones
async function loadSongs() {
  const container = document.getElementById('songsContainer');
  
  try {
    const response = await fetch(`${API_URL}/songs/?role=${userRole}`);
    const data = await response.json();

    if (response.ok) {
      allSongs = data;
      displaySongs(allSongs);
    } else {
      container.innerHTML = `
        <div class="no-results">
          ❌ Error al cargar las canciones: ${data.error || 'Error desconocido'}
        </div>
      `;
    }
  } catch (err) {
    console.error('Error:', err);
    container.innerHTML = `
      <div class="no-results">
        ❌ Error de conexión. Verifica que el servidor esté corriendo.
      </div>
    `;
  }
}

// Función para mostrar canciones
function displaySongs(songs) {
  const container = document.getElementById('songsContainer');

  if (songs.length === 0) {
    container.innerHTML = `
      <div class="no-results">
        🎵 No se encontraron canciones
      </div>
    `;
    return;
  }

  const songGrid = document.createElement('div');
  songGrid.className = 'song-grid';

  songs.forEach(song => {
    const songCard = document.createElement('div');
    songCard.className = 'song-card';
    
    // Verificar si el usuario puede editar esta canción
    const canEdit = userRole === 'Manager' || (userRole === 'Musician' && song.artist?.id == userId);
    
    // Escapar comillas simples en el título para evitar errores de JavaScript
    const safeSongTitle = song.title.replace(/'/g, "\\'");
    
    songCard.innerHTML = `
      <div class="song-title">${song.title}</div>
      <div class="song-artist">
        🎤 <a href="artist-profile.html?id=${song.artist?.id || 0}" 
             style="color: var(--neon-orange); text-decoration: none; cursor: pointer;"
             onmouseover="this.style.textDecoration='underline'"
             onmouseout="this.style.textDecoration='none'">
          ${song.artist?.name || 'Artista Desconocido'}
        </a>
      </div>
      
      ${song.album ? `<div class="album-badge">💿 ${song.album.title}</div>` : ''}
      
      <div class="song-info">
        <span class="song-genre">${song.genre || 'Unknown'}</span>
        <span class="song-plays">▶️ ${song.playCount || 0} plays</span>
      </div>
      
      ${canEdit ? `
        <button class="btn" onclick="editSong(${song.id})" style="width: 100%; margin-top: 10px; font-size: 12px; padding: 8px;">
          ✏️ Editar
        </button>
      ` : ''}
      
      ${userRole === 'Manager' ? `
        <button class="btn btn-orange" onclick="toggleVisibility(${song.id}, ${song.isVisible})" style="width: 100%; margin-top: 8px; font-size: 12px; padding: 8px;">
          ${song.isVisible ? '👁️ Ocultar' : '🚫 Mostrar'}
        </button>
        <button class="btn" onclick="deleteSong(${song.id}, '${safeSongTitle}')" style="width: 100%; margin-top: 8px; font-size: 12px; padding: 8px; background: var(--neon-red); border-color: var(--neon-red);">
          🗑️ Eliminar
        </button>
      ` : ''}
      
      <button class="play-button" onclick="playSong(${song.id}, '${safeSongTitle}')">
        ▶
      </button>
    `;

    songGrid.appendChild(songCard);
  });

  container.innerHTML = '';
  container.appendChild(songGrid);
}

// Función para editar canción
function editSong(songId) {
  window.location.href = `edit-song-modal.html?id=${songId}`;
}

// Función para cambiar visibilidad
async function toggleVisibility(songId, currentState) {
  if (!confirm(`¿Estás seguro que deseas ${currentState ? 'ocultar' : 'mostrar'} esta canción?`)) {
    return;
  }

  try {
    const response = await fetch(`${API_URL}/songs/${songId}/visibility`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user_role: userRole })
    });

    const data = await response.json();

    if (response.ok) {
      alert(data.message);
      loadSongs(); // Recargar lista
    } else {
      alert('Error: ' + data.error);
    }
  } catch (err) {
    console.error('Error:', err);
    alert('Error de conexión');
  }
}

// Función para eliminar canción
async function deleteSong(songId, title) {
  if (!confirm(`¿Estás seguro que deseas ELIMINAR la canción "${title}"?\n\nEsta acción no se puede deshacer.`)) {
    return;
  }

  try {
    const response = await fetch(`${API_URL}/songs/${songId}`, {
      method: 'DELETE',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user_role: userRole })
    });

    const data = await response.json();

    if (response.ok) {
      alert('✅ ' + data.message);
      loadSongs(); // Recargar lista
    } else {
      alert('Error: ' + data.error);
    }
  } catch (err) {
    console.error('Error:', err);
    alert('Error de conexión');
  }
}

// Función para reproducir canción
async function playSong(songId, title) {
  try {
    // Validar que songId existe
    if (!songId) {
      alert('Error: ID de canción no válido');
      return;
    }

    console.log('Reproduciendo canción ID:', songId);

    // Registrar reproducción
    await fetch(`${API_URL}/songs/${songId}/play`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user_id: userId })
    });

    // Guardar canción actual en localStorage para el reproductor
    localStorage.setItem('currentSongId', songId);
    localStorage.setItem('currentSongTitle', title);

    // Redirigir al reproductor CON EL ID
    window.location.href = `player.html?id=${songId}`;
  } catch (err) {
    console.error('Error:', err);
    alert('Error al reproducir la canción');
  }
}

// Función para buscar canciones
function searchSongs() {
  const searchInput = document.getElementById('searchInput');
  const query = searchInput.value.trim().toLowerCase();

  if (!query) {
    displaySongs(allSongs);
    return;
  }

  const filtered = allSongs.filter(song => 
    song.title.toLowerCase().includes(query) ||
    (song.artist?.name && song.artist.name.toLowerCase().includes(query)) ||
    (song.genre && song.genre.toLowerCase().includes(query))
  );

  displaySongs(filtered);
}

// Permitir buscar con Enter
document.getElementById('searchInput')?.addEventListener('keyup', (e) => {
  if (e.key === 'Enter') {
    searchSongs();
  }
});

// Filtrar por género
function filterByGenre(genre) {
  // Actualizar tabs activos
  document.querySelectorAll('.filter-tab').forEach(tab => {
    tab.classList.remove('active');
  });
  event.target.classList.add('active');

  currentFilter = genre;

  if (genre === 'all') {
    displaySongs(allSongs);
  } else {
    const filtered = allSongs.filter(song => song.genre === genre);
    displaySongs(filtered);
  }
}

// Función de logout
function logout() {
  if (confirm('¿Estás seguro que deseas salir?')) {
    localStorage.clear();
    window.location.href = 'index.html';
  }
}