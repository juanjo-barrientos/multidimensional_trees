# 🚀 Guía de Inicio Rápido - GeoIndex Explorer

## ⚡ Instalación en 3 pasos

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Ejecutar la aplicación
```bash
streamlit run main.py
```

### 3. ¡Listo! 
La aplicación se abrirá automáticamente en tu navegador.

---

## 🎯 Primer Uso - Tutorial de 2 Minutos

### Paso 1: Generar Datos (30 segundos)
1. En el panel lateral izquierdo, busca la sección **"1. Datos"**
2. Deja seleccionado "Generar Sintéticos"
3. Ajusta el slider a **100 puntos**
4. Selecciona distribución: **"Clusters"**
5. Haz clic en el botón **"Generar Datos"**
6. ✅ Verás el mensaje "100 puntos generados"

### Paso 2: Construir Estructuras (30 segundos)
1. En la sección **"2. Estructuras"**
2. Selecciona todas las estructuras disponibles:
   - ✅ KD-Tree
   - ✅ Quadtree
   - ✅ Grid File
   - ✅ R-Tree
3. Haz clic en **"Construir Estructuras"**
4. ✅ Verás "4 estructuras construidas"

### Paso 3: Visualizar (30 segundos)
1. Ve a la pestaña **"📊 Visualización"** en el área principal
2. Observa las 4 visualizaciones de las estructuras
3. Nota las diferentes formas de partición del espacio

### Paso 4: Ejecutar Consulta (30 segundos)
1. Ve a la pestaña **"🔍 Consultas"**
2. Deja seleccionado "Consulta por Rango"
3. Mantén los valores por defecto del rango
4. Haz clic en **"🔍 Ejecutar Consulta por Rango"**
5. ¡Explora los resultados en el mapa interactivo!

### Paso 5: Ver Métricas (30 segundos)
1. Ve a la pestaña **"📈 Métricas"**
2. Observa los 4 indicadores principales en la parte superior
3. Revisa la tabla comparativa
4. Analiza los gráficos de barras comparativos

---

## 🎮 Funciones Principales

### 🗺️ Visualización
- **Mapas interactivos**: Zoom, pan, y tooltips en cada punto
- **Divisiones espaciales**: Líneas y rectángulos que muestran la estructura
- **Resultados resaltados**: Puntos encontrados en color verde brillante

### 🔍 Tipos de Consulta

#### 1. Consulta por Rango
- Define un rectángulo con coordenadas min/max
- Encuentra todos los puntos dentro del rango
- **Usa cuando**: Necesitas buscar en una región específica

#### 2. Vecino Más Cercano
- Ingresa una coordenada de consulta
- Encuentra el punto más cercano
- **Usa cuando**: Necesitas el punto más próximo a una ubicación

#### 3. Consulta de Punto
- Selecciona un punto de la lista
- Busca ese punto exacto en la estructura
- **Usa cuando**: Verificas si un punto específico está indexado

---

## 📊 Entendiendo las Métricas

| Métrica | Significado | Mejor = |
|---------|-------------|---------|
| **Tiempo de Construcción** | Cuánto tarda en indexar los datos | ⬇️ Menor |
| **Tiempo de Consulta** | Cuánto tarda en buscar | ⬇️ Menor |
| **Comparaciones** | Cuántos nodos/celdas visita | ⬇️ Menor |
| **Resultados** | Puntos encontrados | ✅ Correcto |
| **Memoria** | Espacio usado en KB | ⬇️ Menor |

---

## 💡 Tips y Trucos

### Para Mejores Visualizaciones
- Usa entre 50-150 puntos para visualizaciones claras
- Prueba distribución "Clusters" para ver diferencias marcadas
- En Grid File, ajusta el tamaño de grid entre 8-12

### Para Comparaciones Justas
- Usa los mismos datos para todas las estructuras
- Ejecuta la misma consulta en todas
- Observa qué estructura es mejor para cada caso

### Para Aprender Más
- Cambia la distribución de datos y observa el impacto
- Prueba con 10 puntos primero, luego 100, luego 500
- Compara consultas pequeñas vs. grandes rangos

---

## 🆘 Problemas Comunes

### "No hay datos para visualizar"
➡️ **Solución**: Genera o carga datos primero (Paso 1)

### "No hay estructuras construidas"
➡️ **Solución**: Construye estructuras primero (Paso 2)

### "No hay métricas disponibles"
➡️ **Solución**: Ejecuta una consulta primero (Paso 4)

### El mapa no se ve
➡️ **Solución**: Espera unos segundos, Folium puede tardar en cargar

---

## 🎓 Casos de Uso Educativos

### Experimento 1: Datos Uniformes vs Clusters (5 min)
1. Genera 100 puntos **uniformes**
2. Construye todas las estructuras
3. Ejecuta una consulta por rango
4. Anota los tiempos
5. Repite con distribución **clusters**
6. **Compara**: ¿Cuál estructura es más eficiente con cada distribución?

### Experimento 2: Escalabilidad (10 min)
1. Prueba con 50 puntos → anota tiempos
2. Prueba con 100 puntos → anota tiempos
3. Prueba con 200 puntos → anota tiempos
4. **Analiza**: ¿Cómo escala cada estructura?

### Experimento 3: Tipos de Consulta (10 min)
1. Usa los mismos 100 puntos
2. Construye todas las estructuras
3. Prueba los 3 tipos de consulta
4. **Compara**: ¿Qué estructura es mejor para cada tipo?

---

## 📱 Datos de Ejemplo Incluidos

### Ciudades de Colombia
- 10 ciudades principales
- Coordenadas reales (lat/lon)
- **Cómo usar**:
  1. Selecciona "Datos de Ejemplo (Ciudades)"
  2. Clic en "Cargar Datos de Ciudades"
  3. ¡Explora con datos reales!

---

## 🔥 Atajos de Teclado

- `Ctrl + R` - Recargar la aplicación
- `Ctrl + C` - Detener el servidor (en terminal)
- `Ctrl + +/-` - Zoom en el navegador

---

## 📞 ¿Necesitas Ayuda?

1. **Lee el README.md** para información detallada
2. **Revisa la sección de Problemas Comunes** arriba
3. **Experimenta**: ¡La mejor forma de aprender es probando!

---

## ✅ Checklist de Primera Ejecución

- [ ] Instalé las dependencias
- [ ] Ejecuté `streamlit run main.py`
- [ ] Generé datos sintéticos
- [ ] Construí al menos 2 estructuras
- [ ] Visualicé las estructuras
- [ ] Ejecuté una consulta por rango
- [ ] Revisé las métricas comparativas
- [ ] Probé el mapa interactivo
- [ ] ¡Entiendo cómo funcionan los índices espaciales!

---

**¡Feliz exploración! 🎉**

*Tiempo estimado para completar todo: 15-20 minutos*