# Monitoreo de Sensor X-Y — Evaluación Sumativa 4.2

## Información del Alumno
* **Nombre:** Vicente Orlando Sandoval Contreras
* **Asignatura:** Desarrollo de Software para Hardware (DCSH01)
* **Institución:** UNIVERSIDAD TECNOLÓGICA DE CHILE — INACAP
* **Fecha de Entrega:** Junio 2026

---

## 1. Descripción del Proyecto
Esta aplicación web corresponde al desarrollo de la **Evaluación Sumativa 4.2** para la asignatura de Desarrollo de Software para Hardware. El sistema está diseñado para recibir parámetros de coordenadas espaciales ($X$ e $Y$) emitidas desde un dispositivo móvil mediante una aplicación nativa (APK), mapeando y representando posicionalmente dichas variables físicas en tiempo real en un entorno web administrado con Flask.

La interfaz implementa un enfoque de diseño oscuro optimizado para la legibilidad del usuario, logrando una interacción limpia a través de componentes reactivos estilizados mediante hojas de estilo incrustadas.

---

## 2. Tecnologías Utilizadas y Restricciones Técnicas
En estricto cumplimiento con las restricciones obligatorias descritas en la pauta de evaluación, el proyecto se construyó bajo los siguientes parámetros técnicos:

* **Backend (Servidor Web):** Python utilizando el microframework Flask como base para la lógica de red y recepción de datos.
* **Frontend:** Estructuración semántica utilizando HTML5 y el motor de plantillas Jinja para renderizar las coordenadas y la lógica del tablero.
* **Estilos (CSS3):** 
  * Todo el código CSS se encuentra exclusivamente definido dentro de la etiqueta `<head>` del documento HTML.
  * Se omitió por completo el uso de clases (`.class`); todas las referencias, reglas de diseño y selectores se implementaron únicamente utilizando identificadores (`#id`).
* **Interactividad:** No se utiliza lenguaje JavaScript (`<script>`) en ninguna parte del proyecto, confiando la lógica de actualización y renderizado a los mecanismos nativos provistos por el servidor e interfaces CSS.

---

## 3. Requerimientos Funcionales y Visualización de Datos
El sistema cumple con el despliegue dinámico y la expansión visual de la información de la siguiente manera:

* **Matriz de Posición Superior ($4 \times 4$):** Se expandió la representación posicional a una cuadrícula de 16 bloques activos en cuadrante bidimensional.
* **Componentes de Telemetría:** Paneles independientes dedicados a la visualización numérica de las coordenadas instantáneas para el **Eje X** y el **Eje Y**.
* **Esquema de Colores Personalizado:** Interfaz con fondo en escala de grises oscuros profundos y resaltes reactivos de alta visibilidad en azul eléctrico de tipo brillante para los estados activos.

---

## 4. Arquitectura del Sistema (Integración de Vistas — Etapa 2)
Para cumplir con los objetivos de integración del portafolio y navegación cruzada, la interfaz web cuenta con un sistema de navegación mediante pestañas interconectadas:

1. **Pestaña Matriz Completa:** Renderiza el plano total de la cuadrícula, iluminando mediante brillo la celda exacta de la coordenada calculada.
2. **Pestaña Solo Filas:** Interfaz modificada para aislar de forma selectiva y exclusiva la fila correspondiente a la coordenada vertical en tránsito.
3. **Pestaña Solo Columnas:** Interfaz de visualización orientada al resaltado dinámico de la columna activa según el valor en el eje horizontal.

*Nota: Todas las pestañas permiten la navegación cruzada e instantánea hacia las otras dos vistas incluidas dentro del proyecto.*

---

## 5. Estructura del Directorio del Repositorio
La organización de los archivos en el entorno local respeta la arquitectura requerida por el entorno de desarrollo Flask, distribuyendo el código fuente, las plantillas y las capturas de respaldo de la siguiente forma:

![Estructura del Proyecto local](estructura_proyecto.png)

* **`capturas/`**: Directorio destinado al almacenamiento de evidencias y documentación visual de la aplicación.
* **`templates/`**: Carpeta contenedora de las plantillas HTML estructuradas para el servidor de renderizado.
* **`app.py`**: Script principal en Python que administra el backend y el enrutamiento de las vistas.
* **`README.md`**: Documentación técnica detallada del estado del repositorio.

---

## 6. Captura de Pantalla del Sistema Operativo
A continuación se presenta la visualización de la interfaz en pleno funcionamiento, donde se aprecia la correcta disposición del título, subtítulo del autor, la descripción del sistema, los selectores de pestañas integradas y la matriz de monitoreo de sensores:

![Interfaz de Monitoreo de Sensor X-Y](capturas/dashboard.png)

---

## 7. Referencias y Créditos
* **Estructura Base:** Código inicial proporcionado por el docente del módulo para la manipulación primaria de variables físicas en la nube.
* **Desarrollo Frontend/Backend:** Trabajo y creatividad personal del alumno bajo los requerimientos especificados. En caso de integraciones posteriores con código de repositorios de compañeros de carrera, las fuentes externas y sus respectivas URLs de origen serán debidamente listadas e indexadas en esta sección.
