# DCSH01 - Desarrollo de Software para Hardware
## Evaluación Sumativa 4.2: Visualización de Datos X-Y con Flask

**Institución:** INACAP  
**Asignatura:** Desarrollo de Software para Hardware (DCSH01)  
**Alumno:** Vicente Orlando Sandoval Contreras  
**RUT:** 19.893.817-3  
**Carrera:** Ingeniería en Electrónica / Automatización y Control Industrial  

---

## 📝 Descripción del Proyecto

Este proyecto consiste en el desarrollo y personalización de una aplicación web embebida utilizando el microframework **Flask (Python)**. El sistema está diseñado para recibir de forma remota coordenadas dinámicas de los ejes **X** e **Y** transmitidas mediante un protocolo de red TCP desde una aplicación móvil (APK) hacia un socket en el servidor web.

La interfaz de usuario procesa estas variables físicas y las mapea en tiempo real dentro de estructuras de visualización geométrica interactiva a lo largo de tres vistas independientes distribuidas en pestañas.

---

## 🚀 Arquitectura y Pestañas de Visualización (Etapa 2)

El sistema integra un menú de navegación limpio que interconecta tres representaciones distintas de los datos recibidos, cumpliendo el requerimiento de navegación fluida entre vistas:

1. **Matriz Completa (Página Principal):** Muestra una cuadrícula bidimensional expandida de $4 \times 4$. Un recuadro iluminado en azul se desplaza de forma interactiva mapeando la posición exacta de la intersección de ambas coordenadas (X, Y).
2. **Solo Filas:** Una vista alternativa orientada al análisis del eje Y. Isonomiza la pantalla aislando los datos en bloques horizontales, donde la fila calculada se ilumina dinámicamente indicando la franja espacial del dispositivo.
3. **Solo Columnas:** Una vista alternativa orientada al análisis del eje X. La interfaz distribuye el espacio de forma vertical, destacando de manera independiente la columna activa (en color verde) según el desplazamiento lateral del sensor.

---

## 🛠️ Restricciones Técnicas Obligatorias Cumplidas

Para la asignación completa del puntaje según la rúbrica de evaluación, el software se construyó bajo condiciones estrictas de diseño:

* **🚫 Cero JavaScript:** No se empleó ninguna etiqueta `<script>` ni lógica en el lado del cliente. El refresco automático (cada 2 segundos) y el cambio de pestañas se controlan nativamente desde el servidor mediante Flask y reyecciones dinámicas de parámetros de consulta (`?tab=`) con el motor de plantillas **Jinja**.
* **🎨 CSS Embebido:** Todo el código de estilos visuales se encuentra definido de forma exclusiva dentro de la etiqueta `<head>` del archivo HTML.
* **🆔 Selectores de ID Únicos:** En cumplimiento estricto con la pauta, no se utilizaron atributos ni selectores de clases (`class`). Todas las referencias decorativas y lógicas en CSS se aplican empleando únicamente selectores por `id`.

---
