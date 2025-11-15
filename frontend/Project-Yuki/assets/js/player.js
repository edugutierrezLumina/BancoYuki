// ======================================
// PROJECT YUKI - MUSIC PLAYER
// ======================================

const API_URL = 'http://localhost:5000/api';

// Verificar autenticación
const userId = localStorage.getItem('userId');
const userRole = localStorage.getItem('userRole');

if (!userId) {
  window.location.href = 'index.html';
}

// Obtener ID de la canción desde URL
const urlParams = new URLSearchParams(window.location.search);
const songId = urlParams.get('id') || localStorage.getItem('currentSongId');

if (!songId) {
  window.location.href = 'library.html';
}

// Cargar datos de la canción
document.addEventListener('DOMContentLoaded', () => {
  loadSongData();
});

async function loadSongData() {
  const container = document.getElementById('playerContent');

  try {
    const response = await fetch(`${API_URL}/songs/${songId}?role=${userRole}&user_id=${userId}`);
    const song = await response.json();

    if (response.ok) {
      displayPlayer(song);
    } else {
      container.innerHTML = `
        <div class="no-results">
          ❌ Error: ${song.error || 'Canción no encontrada'}
        </div>
      `;
    }
  } catch (err) {
    console.error('Error:', err);
    container.innerHTML = `
      <div class="no-results">
        ❌ Error de conexión con el servidor
      </div>
    `;
  }
}

function displayPlayer(song) {
  const container = document.getElementById('playerContent');

  const playerHTML = `
    <div class="stats-bar">
      <div class="stat-item">
        <div class="stat-value">${song.playCount || 0}</div>
        <div class="stat-label">Reproducciones</div>
      </div>
      <div class="stat-item">
        <div class="stat-value">${formatDuration(song.duration)}</div>
        <div class="stat-label">Duración</div>
      </div>
      <div class="stat-item">
        <div class="stat-value">${song.genre || 'N/A'}</div>
        <div class="stat-label">Género</div>
      </div>
    </div>

    <div class="player-main">
      <!-- Panel Visual -->
      <div class="player-visual">
        <div class="song-cover">🎵</div>
        
        <div class="song-details">
          <div class="song-title-player">${song.title}</div>
          <div class="song-artist-player">🎤 ${song.artist?.name || 'Artista Desconocido'}</div>
          
          ${song.album ? `
            <div style="margin-top: 15px;">
              <span style="color: var(--text-secondary); font-size: 14px;">
                💿 ${song.album.title}
              </span>
            </div>
          ` : ''}
        </div>

        <div class="player-controls">
          <button class="control-btn" title="Anterior">⏮</button>
          <button class="control-btn play-main" onclick="togglePlay()" title="Reproducir/Pausar">▶</button>
          <button class="control-btn" title="Siguiente">⏭</button>
        </div>

        <div style="margin-top: 30px; padding: 15px; background: rgba(0, 243, 255, 0.05); border-radius: 10px;">
          <p style="color: var(--text-secondary); font-size: 14px;">
            ℹ️ Esta es una demo. El reproductor de audio real requiere archivos MP3.
          </p>
        </div>
      </div>

      <!-- Panel de Letras -->
      <div class="lyrics-panel">
        <div class="lyrics-title">📜 LETRAS</div>
        ${song.lyrics ? `
          <div class="lyrics-content">${song.lyrics}</div>
        ` : `
          <div class="no-lyrics">
            🎼 No hay letras disponibles para esta canción
          </div>
        `}
      </div>
    </div>
  `;

  container.innerHTML = playerHTML;
}

function formatDuration(seconds) {
  if (!seconds) return '--:--';
  const mins = Math.floor(seconds / 60);
  const secs = seconds % 60;
  return `${mins}:${secs.toString().padStart(2, '0')}`;
}

let isPlaying = false;

function togglePlay() {
  const playBtn = document.querySelector('.play-main');
  
  if (isPlaying) {
    playBtn.textContent = '▶';
    isPlaying = false;
  } else {
    playBtn.textContent = '⏸';
    isPlaying = true;
    
    // Aquí iría la lógica real de reproducción de audio
    // Por ahora es solo visual
  }
}

function logout() {
  if (confirm('¿Estás seguro que deseas salir?')) {
    localStorage.clear();
    window.location.href = 'index.html';
  }
}