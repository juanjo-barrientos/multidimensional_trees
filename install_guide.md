# 💿 Guía de Instalación Completa - GeoIndex Explorer

## 📋 Requisitos del Sistema

### Requisitos Mínimos
- **Sistema Operativo**: Windows 10+, macOS 10.14+, o Linux (Ubuntu 18.04+)
- **Python**: Versión 3.8 o superior
- **RAM**: 2 GB mínimo (4 GB recomendado)
- **Espacio en Disco**: 500 MB
- **Navegador**: Chrome, Firefox, Edge o Safari (actualizado)

### Verificar Python Instalado
```bash
python --version
```
o
```bash
python3 --version
```

Si no tienes Python instalado, descárgalo desde: https://www.python.org/downloads/

---

## 🪟 Instalación en Windows

### Método 1: Instalación Estándar

#### Paso 1: Abrir PowerShell o CMD
- Presiona `Win + R`
- Escribe `cmd` o `powershell`
- Presiona Enter

#### Paso 2: Navegar al directorio del proyecto
```powershell
cd C:\ruta\a\tu\proyecto\geoindex_explorer
```

#### Paso 3: Crear entorno virtual (recomendado)
```powershell
python -m venv venv
```

#### Paso 4: Activar entorno virtual
```powershell
venv\Scripts\activate
```
Verás `(venv)` al inicio de la línea de comandos.

#### Paso 5: Instalar dependencias
```powershell
pip install -r requirements.txt
```

#### Paso 6: Ejecutar la aplicación
```powershell
streamlit run main.py
```

### Método 2: Script de Instalación Automática (Windows)

Crea un archivo `install.bat`:
```batch
@echo off
echo Instalando GeoIndex Explorer...
python -m venv venv
call venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
echo Instalacion completa!
pause
```

Luego crea `run.bat`:
```batch
@echo off
call venv\Scripts\activate
streamlit run main.py
```

Doble clic en `install.bat` para instalar y en `run.bat` para ejecutar.

---

## 🐧 Instalación en Linux (Ubuntu/Debian)

### Paso 1: Abrir Terminal
- Presiona `Ctrl + Alt + T`

### Paso 2: Actualizar sistema (opcional pero recomendado)
```bash
sudo apt update
sudo apt upgrade
```

### Paso 3: Instalar Python y pip (si no están instalados)
```bash
sudo apt install python3 python3-pip python3-venv
```

### Paso 4: Navegar al directorio del proyecto
```bash
cd ~/ruta/a/tu/proyecto/geoindex_explorer
```

### Paso 5: Crear entorno virtual
```bash
python3 -m venv venv
```

### Paso 6: Activar entorno virtual
```bash
source venv/bin/activate
```

### Paso 7: Instalar dependencias
```bash
pip install -r requirements.txt
```

### Paso 8: Ejecutar la aplicación
```bash
streamlit run main.py
```

### Script de Instalación Automática (Linux)

Crea un archivo `install.sh`:
```bash
#!/bin/bash
echo "Instalando GeoIndex Explorer..."
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
echo "¡Instalación completa!"
```

Haz el script ejecutable:
```bash
chmod +x install.sh
./install.sh
```

Crea `run.sh`:
```bash
#!/bin/bash
source venv/bin/activate
streamlit run main.py
```

```bash
chmod +x run.sh
./run.sh
```

---

## 🍎 Instalación en macOS

### Paso 1: Abrir Terminal
- Presiona `Cmd + Espacio`
- Escribe "Terminal"
- Presiona Enter

### Paso 2: Instalar Homebrew (si no está instalado)
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### Paso 3: Instalar Python (si no está instalado)
```bash
brew install python@3.11
```

### Paso 4: Navegar al directorio del proyecto
```bash
cd ~/ruta/a/tu/proyecto/geoindex_explorer
```

### Paso 5: Crear entorno virtual
```bash
python3 -m venv venv
```

### Paso 6: Activar entorno virtual
```bash
source venv/bin/activate
```

### Paso 7: Instalar dependencias
```bash
pip install -r requirements.txt
```

### Paso 8: Ejecutar la aplicación
```bash
streamlit run main.py
```

---

## 🔧 Solución de Problemas Comunes

### Error: "python no se reconoce como comando"

**Windows:**
```powershell
# Usa python3 en lugar de python
python3 --version
```

**Linux/Mac:**
```bash
# Usa python3 explícitamente
python3 -m pip install -r requirements.txt
```

### Error: "pip no se reconoce como comando"

**Instalar pip manualmente:**
```bash
# Linux/Mac
sudo apt install python3-pip

# Windows (ejecutar como administrador)
python -m ensurepip --upgrade
```

### Error: "No module named 'streamlit'"

**Solución:**
```bash
# Asegúrate de estar en el entorno virtual
# Reinstala las dependencias
pip install --force-reinstall -r requirements.txt
```

### Error: Permisos denegados (Linux/Mac)

**Solución:**
```bash
# No uses sudo con pip dentro del entorno virtual
# Si es necesario, usa:
pip install --user -r requirements.txt
```

### Error: "Port 8501 already in use"

**Solución:**
```bash
# Usa un puerto diferente
streamlit run main.py --server.port 8502
```

### Error: La aplicación no se abre en el navegador

**Solución manual:**
1. Mira en la terminal la URL que aparece
2. Copia la URL (generalmente `http://localhost:8501`)
3. Pégala en tu navegador manualmente

### Error con numpy o pandas en Windows

**Solución:**
```powershell
# Instala Visual C++ Build Tools
# Descarga desde: https://visualstudio.microsoft.com/visual-cpp-build-tools/
# O instala versiones precompiladas:
pip install --upgrade numpy pandas
```

---

## 🔐 Instalación en Entorno Corporativo/Universitario

Si estás detrás de un proxy o firewall:

```bash
# Configurar proxy (reemplaza con tus datos)
export HTTP_PROXY=http://proxy.ejemplo.com:8080
export HTTPS_PROXY=http://proxy.ejemplo.com:8080

# Instalar con proxy
pip install --proxy=http://proxy.ejemplo.com:8080 -r requirements.txt
```

---

## 📦 Crear Instalador Portable (Opcional)

### Para Windows - PyInstaller

```powershell
pip install pyinstaller
pyinstaller --onefile --windowed main.py
```

### Para crear un ZIP portable

```bash
# Incluye el entorno virtual
zip -r geoindex_portable.zip geoindex_explorer/
```

---

## 🧪 Verificar Instalación

Ejecuta este comando para verificar que todo está instalado:

```python
# test_install.py
import sys
print(f"Python: {sys.version}")

modules = ['streamlit', 'numpy', 'pandas', 'matplotlib', 'plotly', 'folium']
for module in modules:
    try:
        __import__(module)
        print(f"✅ {module}")
    except ImportError:
        print(f"❌ {module} - NO INSTALADO")
```

Ejecuta:
```bash
python test_install.py
```

---

## 🚀 Optimización Post-Instalación

### Configurar Streamlit (Opcional)

Crea `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"

[server]
headless = true
port = 8501
```

### Mejorar Rendimiento

```bash
# Limpiar caché de pip
pip cache purge

# Actualizar pip
pip install --upgrade pip
```

---

## 📊 Estructura de Archivos Después de Instalar

```
geoindex_explorer/
├── venv/                    # ← Creado después de instalación
│   ├── Scripts/  (Windows)
│   ├── bin/      (Linux/Mac)
│   └── Lib/
├── main.py
├── requirements.txt
├── structures/
├── utils/
└── data/
```

---

## 🔄 Actualizar el Proyecto

Si descargas una nueva versión:

```bash
# Activar entorno
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Actualizar dependencias
pip install --upgrade -r requirements.txt

# Limpiar caché de Streamlit
streamlit cache clear
```

---

## 🗑️ Desinstalación

### Método 1: Eliminar entorno virtual
```bash
# Desactivar entorno
deactivate

# Eliminar carpeta venv
rm -rf venv/           # Linux/Mac
rmdir /s venv\         # Windows
```

### Método 2: Desinstalar paquetes
```bash
pip uninstall -r requirements.txt -y
```

### Método 3: Eliminar todo
```bash
# Eliminar todo el directorio del proyecto
rm -rf geoindex_explorer/
```

---

## 📞 Soporte Adicional

### Recursos Útiles
- **Documentación Streamlit**: https://docs.streamlit.io
- **Foros de Python**: https://www.python.org/community/forums/
- **Stack Overflow**: https://stackoverflow.com/questions/tagged/python

### Información del Sistema

Para reportar problemas, incluye esta información:

```bash
python --version
pip --version
streamlit --version
# En Windows:
systeminfo | findstr /B /C:"OS"
# En Linux/Mac:
uname -a
```

---

## ✅ Checklist de Instalación

- [ ] Python 3.8+ instalado y verificado
- [ ] Proyecto descargado/clonado
- [ ] Entorno virtual creado
- [ ] Entorno virtual activado
- [ ] Dependencias instaladas sin errores
- [ ] Aplicación ejecutada exitosamente
- [ ] Navegador abre la aplicación
- [ ] Puedo generar datos
- [ ] Puedo construir estructuras
- [ ] Visualización funciona correctamente

---

**¡Feliz instalación! Si sigues estos pasos, tendrás GeoIndex Explorer funcionando en minutos! 🎉**