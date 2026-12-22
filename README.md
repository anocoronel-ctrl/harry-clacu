# Calculadora

Aplicación de calculadora hecha con Python, Kivy y KivyMD, preparada para compilarse como APK con Buildozer.

## Compilar el APK

Buildozer compila Android en Linux. En Windows, usa WSL2 con Ubuntu y ejecuta estos comandos desde la carpeta del proyecto:

El APK requiere Android 7.0 (API 24) o posterior.

```bash
sudo apt update
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip python3-venv \
  build-essential autoconf libtool pkg-config zlib1g-dev libncurses5-dev \
  libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install buildozer cython==0.29.36
buildozer android debug
```

La primera compilación descarga Android SDK/NDK y puede tardar varios minutos. El APK se genera en `bin/`.

## Compilación automática en GitHub

Al subir el proyecto a GitHub, el flujo de trabajo de Android compilará un APK de depuración. Cuando termine:

1. Abre la pestaña **Actions** del repositorio.
2. Selecciona la ejecución **Build Android APK**.
3. Descarga el artefacto `calculadora-debug-apk`.

También puedes iniciar la compilación manualmente desde **Actions → Build Android APK → Run workflow**.

## Antes de publicar

En `buildozer.spec`, cambia `package.domain = org.example` por un dominio que controles (por ejemplo, `com.tunombre`). El identificador del paquete debe ser único. Para distribuir en Google Play se requiere configurar una firma de lanzamiento; el APK producido por este flujo es de depuración.
