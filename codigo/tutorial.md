# ✋ Tutorial: Control de Volumen con Detección de Manos y MongoDB

Bienvenido/a al proyecto de Control de Volumen por Gestos. Esta aplicación te permite ajustar el volumen general de tu sistema operativo Windows utilizando la webcam y el movimiento de tus dedos. Además, registra métricas de uso y eventos de cambio de volumen en una base de datos en la nube (MongoDB Atlas).

Este proyecto está desarrollado aplicando la **Arquitectura MVC (Modelo-Vista-Controlador)** y el **Patrón DAO (Data Access Object)** para asegurar un código limpio, modular y escalable.

---

## 📋 Requisitos Previos

Antes de empezar, asegúrate de tener instalado en tu sistema:
* **Python 3.11 o 3.12** (Las versiones 3.13 o 3.14 pueden presentar incompatibilidades con las librerías de visión artificial).
* **Webcam** conectada y funcional.
* Una cuenta gratuita en **MongoDB Atlas** para almacenar los datos.

---

## 🚀 Guía de Instalación Paso a Paso

### 1. Clonar o descargar el proyecto
Abre tu terminal, navega hasta la carpeta donde quieras guardar el proyecto y clónalo (o descarga el .zip y descomprímelo).

### 2. Crear un Entorno Virtual (Recomendado)
Para no interferir con otras librerías de tu sistema, es una buena práctica crear un entorno virtual:

```bash
# Crear el entorno virtual llamado 'venv'
python -m venv venv

# Activar el entorno virtual (En Windows)
.\venv\Scripts\activate
```

### 3. Instalar las dependencias
Con el entorno virtual activado, instala todas las librerías necesarias ejecutando:

```bash
pip install -r requirements.txt
```
*(Esto instalará OpenCV, MediaPipe, Pycaw, PyMongo y Python-dotenv).*

### 4. Configurar las Variables de Entorno
Por seguridad, las credenciales de la base de datos no están en el código. 
1. Crea un archivo llamado `.env` en la misma carpeta que `main.py`.
2. Añade tu cadena de conexión de MongoDB Atlas de la siguiente manera:

```env
MONGODB_URI="mongodb+srv://TU_USUARIO:TU_PASSWORD@tucluster.mongodb.net/?retryWrites=true&w=majority"
DATABASE_NAME="hand_tracking_db"
```
> **Nota:** Nunca subas el archivo `.env` a repositorios públicos. Asegúrate de que esté incluido en tu `.gitignore`.

---

## 🎮 Cómo Usar la Aplicación

Una vez configurado todo, ejecuta el archivo principal:

```bash
python main.py
```

### Controles por Gestos:
1. **Detección:** Pon tu mano frente a la cámara. Verás cómo se dibujan los puntos de seguimiento en tus dedos.
2. **Seleccionar Volumen:** Junta o separa el **dedo pulgar y el dedo índice**. Verás una línea que los conecta y una barra visual que indica el porcentaje de volumen (0% a 100%).
3. **Aplicar Cambio (Gesto Intencional):** El volumen de tu PC **NO** cambiará hasta que bajes el **dedo meñique**. Esto actúa como un botón de "Aceptar" para evitar que el volumen se vuelva loco si simplemente estás moviendo la mano.
4. **Salir:** Para cerrar la aplicación y guardar los datos de la sesión, pulsa la tecla **`q`** en tu teclado.

---

## 📊 Base de Datos y Analítica

La aplicación guarda datos automáticamente en MongoDB Atlas:
* **Colección `sessions`:** Guarda el momento exacto en el que abriste la app, cuándo la cerraste y la duración total en segundos.
* **Colección `volume_events`:** Cada vez que cambias el volumen (con el meñique bajado), se guarda el nivel de volumen, la distancia entre los dedos y la hora exacta.

Puedes verificar el estado de la conexión en la propia pantalla de la cámara (Indicador **DB: OK** o **DB: --**).