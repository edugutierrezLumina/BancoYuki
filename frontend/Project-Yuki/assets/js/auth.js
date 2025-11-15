// ======================================
// PROJECT YUKI - AUTHENTICATION
// ======================================

const API_URL = 'http://localhost:5000/api';

// LOGIN
const loginForm = document.getElementById('loginForm');
if (loginForm) {
  loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value.trim();
    const errorMsg = document.getElementById('errorMsg');

    errorMsg.style.display = 'none';

    try {
      const response = await fetch(`${API_URL}/auth/login`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, password })
      });

      const data = await response.json();

      if (response.ok) {
        // Guardar datos en localStorage
        localStorage.setItem('userId', data.user.id);
        localStorage.setItem('username', data.user.username);
        localStorage.setItem('userRole', data.user.role);
        localStorage.setItem('firstName', data.user.firstName || '');
        localStorage.setItem('lastName', data.user.lastName || '');
        localStorage.setItem('email', data.user.email);

        console.log('Login exitoso:', data.user);

        // Redirigir según el rol
        switch(data.user.role) {
          case 'Manager':
          case 'Content_Admin':
            window.location.href = 'admin.html';
            break;
          case 'Musician':
            window.location.href = 'musician.html';
            break;
          case 'Listener':
          default:
            window.location.href = 'library.html';
        }
      } else {
        errorMsg.textContent = data.error || 'Credenciales incorrectas';
        errorMsg.style.display = 'block';
      }
    } catch (err) {
      console.error('Error:', err);
      errorMsg.textContent = '❌ Error de conexión. Verifica que el servidor esté corriendo.';
      errorMsg.style.display = 'block';
    }
  });
}

// REGISTER
const registerForm = document.getElementById('registerForm');
if (registerForm) {
  registerForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const firstName = document.getElementById('firstName').value.trim();
    const lastName = document.getElementById('lastName').value.trim();
    const email = document.getElementById('email').value.trim();
    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value.trim();
    const confirmPassword = document.getElementById('confirmPassword').value.trim();

    const errorMsg = document.getElementById('errorMsg');
    const successMsg = document.getElementById('successMsg');

    errorMsg.style.display = 'none';
    successMsg.style.display = 'none';

    // Validaciones
    if (password !== confirmPassword) {
      errorMsg.textContent = 'Las contraseñas no coinciden';
      errorMsg.style.display = 'block';
      return;
    }

    if (password.length < 6) {
      errorMsg.textContent = 'La contraseña debe tener al menos 6 caracteres';
      errorMsg.style.display = 'block';
      return;
    }

    try {
      const response = await fetch(`${API_URL}/auth/register`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          firstName,
          lastName,
          email,
          username,
          password
        })
      });

      const data = await response.json();

      if (response.ok) {
        successMsg.textContent = '✅ Cuenta creada exitosamente. Redirigiendo...';
        successMsg.style.display = 'block';
        
        setTimeout(() => {
          window.location.href = 'index.html';
        }, 2000);
      } else {
        errorMsg.textContent = data.error || 'Error al crear la cuenta';
        errorMsg.style.display = 'block';
      }
    } catch (err) {
      console.error('Error:', err);
      errorMsg.textContent = '❌ Error de conexión. Verifica que el servidor esté corriendo.';
      errorMsg.style.display = 'block';
    }
  });
}

// LOGOUT
function logout() {
  if (confirm('¿Estás seguro que deseas salir?')) {
    localStorage.clear();
    window.location.href = 'index.html';
  }
}

// Verificar autenticación (CORREGIDO)
function checkAuth() {
  const userId = localStorage.getItem('userId');
  const currentPage = window.location.pathname;
  
  // Páginas públicas que no requieren autenticación
  const publicPages = ['index.html', 'register.html'];
  const isPublicPage = publicPages.some(page => currentPage.includes(page)) || currentPage.endsWith('/');
  
  // Si no está autenticado y no está en una página pública
  if (!userId && !isPublicPage) {
    console.warn('Usuario no autenticado. Redirigiendo al login...');
    window.location.href = 'index.html';
  }
}

// Ejecutar verificación al cargar la página
checkAuth();