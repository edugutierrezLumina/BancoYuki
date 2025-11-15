# 🎵 PROJECT YUKI - Music Library System

Sistema de biblioteca musical con gestión de usuarios, canciones, álbumes y reproductor de audio. Desarrollado con Flask (Backend) y HTML/CSS/JavaScript (Frontend).

---

## 📋 Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Navegador web moderno (Chrome, Firefox, Edge)

---

## 🚀 Instalación y Configuración

### 1. Clonar el Repositorio

git clone https://github.com/edugutierrezLumina/BancoYuki.git
cd BancoYuki

text

---

### 2. Instalar Dependencias del Backend

Navega a la carpeta del backend e instala las dependencias:

cd backend
pip install flask flask-cors sqlalchemy werkzeug

text

**Dependencias necesarias:**
- `flask`: Framework web
- `flask-cors`: Manejo de CORS para peticiones del frontend
- `sqlalchemy`: ORM para base de datos
- `werkzeug`: Utilidades para seguridad (hashing de contraseñas)

---

### 3. Inicializar la Base de Datos

Ejecuta el script de inicialización para crear la base de datos y los usuarios de prueba:

python init_data.py

text

**Usuarios creados automáticamente:**

| Rol | Usuario | Contraseña |
|-----|---------|------------|
| Manager | `manager` | `manager123` |
| Moderator | `moderator` | `mod123` |
| Musician | `morat` | `morat123` |
| Musician | `gruponiche` | `niche123` |
| Musician | `joji` | `joji123` |
| Musician | `sabrinacarpenter` | `sabrina123` |
| Listener | `listener1` | `listener123` |

---

### 4. Ejecutar el Backend

Desde la carpeta `backend`, inicia el servidor Flask:

python app.py

text

El backend estará corriendo en: [**http://localhost:5000**](http://localhost:5000)

---

### 5. Ejecutar el Frontend

Abre **una nueva terminal** (deja el backend corriendo), navega a la carpeta del frontend y ejecuta:

cd frontend
python -m http.server 3000

text

El frontend estará disponible en: [**http://localhost:3000/Project-Yuki/**](http://localhost:3000/Project-Yuki/)

---

## 🌐 Acceder a la Aplicación

1. Abre tu navegador
2. Ve a: [**http://localhost:3000/Project-Yuki/**](http://localhost:3000/Project-Yuki/)
3. Usa las credenciales de arriba para iniciar sesión

---

## 🎯 Funcionalidades por Rol

### 👨‍💼 Manager (Gerente)
- ✅ Ver panel de control con estadísticas
- ✅ Crear nuevos músicos
- ✅ Gestionar géneros musicales
- ✅ Editar, ocultar y eliminar canciones
- ✅ Ver lista completa de usuarios

### 🛡️ Moderator (Moderador)
- ✅ Moderar contenido
- ✅ Ver canciones ocultas
- ✅ Gestionar reportes

### 🎤 Musician (Músico)
- ✅ Subir nuevas canciones (MP3/MP4)
- ✅ Editar sus propias canciones
- ✅ Ver estadísticas de reproducción
- ✅ Gestionar su perfil

### 👂 Listener (Oyente)
- ✅ Buscar y reproducir canciones
- ✅ Ver perfiles de artistas
- ✅ Acceder a la biblioteca completa
- ✅ Reproductor de audio con contador de reproducciones

---

## 📁 Estructura del Proyecto

BancoYuki/
├── backend/
│ ├── app.py # Servidor principal Flask
│ ├── init_data.py # Script de inicialización de BD
│ ├── database.py # Configuración de SQLAlchemy
│ ├── models.py # Modelos de base de datos
│ └── routes/
│ ├── auth.py # Rutas de autenticación
│ ├── songs.py # Rutas de canciones
│ ├── users.py # Rutas de usuarios
│ └── upload.py # Rutas de subida de archivos
│
└── frontend/
└── Project-Yuki/
├── index.html # Página de login
├── library.html # Biblioteca de música
├── player.html # Reproductor
├── admin.html # Panel de administración
├── musician.html # Panel de músicos
├── upload-song.html # Subir canciones
└── assets/
├── css/
│ └── tron.css
└── js/
├── auth.js
├── library.js
└── navbar.js

text

---

## 🔧 Comandos Útiles

### Reiniciar la Base de Datos

Si necesitas borrar todos los datos y empezar de nuevo:

cd backend
Remove-Item music_library.db # En Windows

rm music_library.db # En Linux/Mac
python init_data.py

text

---

### Detener los Servidores

En ambas terminales, presiona:
Ctrl + C

text

---

## 🐛 Solución de Problemas

### Error: "Address already in use"
Alguien está usando el puerto. Cambia el puerto:

**Backend:**
En app.py, cambiar:
app.run(debug=True, port=5001) # Cambiar 5000 por 5001

text

**Frontend:**
python -m http.server 3001 # Cambiar 3000 por 3001

text

---

### Error: "No module named 'flask'"
Reinstala las dependencias:
pip install --upgrade flask flask-cors sqlalchemy werkzeug

text

---

### El reproductor no suena
Las canciones de prueba usan URLs externas. Para usar archivos MP3 locales:
1. Crea la carpeta `backend/uploads/songs/`
2. Sube canciones desde el panel de músico
3. Los archivos se guardarán automáticamente

---

## 📝 Notas Adicionales

- La base de datos se crea automáticamente en `backend/music_library.db`
- Los archivos subidos se guardan en `backend/uploads/songs/`
- El sistema usa SQLite (no requiere instalación de servidor de BD)
- Las contraseñas están hasheadas con `pbkdf2:sha256`

---

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

---

## 📧 Contacto

**Desarrollador:** Eduardo Gutiérrez  
**Repositorio:** [https://github.com/edugutierrezLumina/BancoYuki](https://github.com/edugutierrezLumina/BancoYuki)

---

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la Licencia MIT.

---

**¡Disfruta de PROJECT YUKI! 🎵🚀**
💾 Cómo guardar este README
Crea un archivo llamado README.md en la raíz de tu proyecto:

bash
cd "E:\VS Code\Sena"
Luego copia y pega el contenido de arriba en ese archivo y guárdalo.
