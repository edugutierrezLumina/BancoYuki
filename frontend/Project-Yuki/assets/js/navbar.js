// ======================================
// NAVBAR DINÁMICA SEGÚN ROL
// ======================================

function setupNavbar() {
  const userId = localStorage.getItem('userId');
  const userRole = localStorage.getItem('userRole');
  
  if (!userId) return;

  // Obtener navbar
  const navbar = document.querySelector('.navbar');
  if (!navbar) return;

  // Determinar el panel según el rol
  let panelUrl = 'library.html';
  let panelText = 'MI PANEL';

  switch(userRole) {
    case 'Manager':
      panelUrl = 'admin.html';
      panelText = 'PANEL ADMIN';
      break;
    case 'Moderator':
      panelUrl = 'moderator.html';
      panelText = 'PANEL MODERADOR';
      break;
    case 'Musician':
      panelUrl = 'musician.html';
      panelText = 'MI PANEL';
      break;
    case 'Listener':
      panelUrl = 'library.html';
      panelText = 'BIBLIOTECA';
      break;
  }

  // Actualizar los links del navbar
  const navLinks = navbar.querySelector('.nav-links');
  if (navLinks) {
    // Para Listener, solo mostrar BIBLIOTECA y SALIR (sin duplicar)
    if (userRole === 'Listener') {
      navLinks.innerHTML = `
        <li><a href="library.html">BIBLIOTECA</a></li>
        <li><a href="#" onclick="logout()" style="color: var(--neon-red);">SALIR</a></li>
      `;
    } else {
      navLinks.innerHTML = `
        <li><a href="${panelUrl}">${panelText}</a></li>
        <li><a href="library.html">BIBLIOTECA</a></li>
        <li><a href="#" onclick="logout()" style="color: var(--neon-red);">SALIR</a></li>
      `;
    }
  }
}

// Ejecutar al cargar la página
document.addEventListener('DOMContentLoaded', setupNavbar);