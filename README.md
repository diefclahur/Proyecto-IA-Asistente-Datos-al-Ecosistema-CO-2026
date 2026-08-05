# AbiertoBot Colombia

Asistente virtual de inteligencia artificial para consultar datos abiertos del Estado Colombiano. Proyecto desarrollado para el Concurso **Datos al Ecosistema 2026: IA para Colombia** del Ministerio TIC.

---

## ¿Qué hace?

AbiertoBot es un chatbot que permite a cualquier persona consultar datos públicos de Colombia sin necesidad de saber programar ni entender bases de datos. Solo escribes tu pregunta en el chat y el bot responde con cifras oficiales, gráficas y la fuente de donde sacó la información.

Por ejemplo, puedes preguntarle:
- "¿Cuántos casos de dengue hay en Valle del Cauca?"
- "Muéstrame un gráfico de desempleo por departamento"
- "Descarga los datos de seguridad"

Y el bot entiende, busca en los datasets y responde.

---

## ¿Por qué lo hicimos?

Colombia tiene más de 25,000 conjuntos de datos abiertos en datos.gov.co, pero la mayoría de ciudadanos no sabe cómo usarlos. Hay una brecha enorme entre los datos que publica el Estado y la gente que los necesita. AbiertoBot cierra esa brecha traduciendo datos crudos a respuestas humanas.

---

## Tecnologías usadas

- **Python** + **Streamlit** para la interfaz web
- **Pandas** para el análisis de datos
- **Plotly** para las gráficas interactivas
- Motor de clasificación de intenciones propio (NLP básico con keywords y scoring)

Los datos son representativos basados en fuentes oficiales de datos.gov.co. En producción se conecta vía API Socrata para extraer datos en tiempo real.

---

## Datasets integrados

| Sector | Fuente oficial |
|---|---|
| Salud (morbilidad, dengue, malaria) | Ministerio de Salud |
| Seguridad (delitos, hurtos, homicidios) | Policía Nacional / MinDefensa |
| Empleo (desempleo, PEA, empleo formal) | DANE - GEIH |
| Educación (matriculados, deserción, graduados) | Ministerio de Educación - SNIES |
| Calidad del aire (PM2.5, ICA) | IDEAM |

---

## Cómo correrlo local

```bash
pip install -r requirements.txt
streamlit run abiertobot_colombia_app.py
```

Se abre en http://localhost:8501

---

## Equipo

- **Diego Fernando Clavijo Hurtado** — Líder Técnico (arquitectura, backend, modelo de IA)
- **Paola Andre Garzón** — Líder de Producto (diseño de experiencia, impacto, escalabilidad)

---

## Contacto / Repositorio

Este proyecto es código abierto bajo licencia MIT. Si quieres contribuir o replicarlo en tu ciudad/departamento, escríbenos.

**Concurso:** Datos al Ecosistema 2026 — Reto #7: Innovación y Tecnología
