# Plan de producto: plataforma de aprendizaje de transición a grado undécimo

**Documento:** plan funcional, pedagógico y técnico  
**Versión:** 2.1  
**Fecha:** 29 de noviembre de 2026  
**Despliegue objetivo:** `https://educacion.cortexdev.win` en red privada / VPN  
**Público inicial:** niño de 8 años, grado tercero de primaria; ampliable a otros grados  
**Responsable de contenido y acompañamiento:** madre/padre o adulto autorizado

---

## 1. Resumen ejecutivo

Construir una plataforma web privada para que el niño tenga una rutina de estudio diaria, visible y predecible; repase los libros asignados; practique otras competencias de grado tercero; lea por partes; complete actividades interactivas; y pueda ver sus avances sin sentirse calificado o presionado a competir.

La visión abarca transición y los grados 1.º a 11.º de Colombia. El adulto asigna a cada perfil uno o varios grados para completar; dentro de ellos, una ruta ordenada de temas desbloquea gradualmente actividades y registra su historial. El primer contenido listo para usar se prioriza en tercero.

**Para la familia:** no hace falta saber pedagogía ni escribir ejercicios. La plataforma debe traer rutas y actividades preparadas y revisadas; el adulto solo crea el perfil, elige los grados y acompaña cuando quiera. En este documento se dejan bases para construirlas: no son aún actividades implementadas en una aplicación.

La entrada será similar a una pantalla de perfiles de Netflix: “¿Quién va a aprender hoy?”, con tarjetas grandes de nombre y avatar o foto. El niño toca su perfil y entra directamente, sin contraseña ni PIN. También puede crear un perfil eligiendo un nombre y una imagen; cada perfil conserva su propia agenda, actividades y progreso.

La plataforma tendrá dos experiencias:

1. **Modo niño:** interfaz simple, visual, con una actividad a la vez, instrucciones breves, agenda del día, descansos y mensajes positivos.
2. **Modo adulto:** configuración de horarios, libros, temas, actividades, nivel de dificultad, seguimiento del progreso y creación de planes semanales.

El producto debe funcionar en la red local, desde computador o tableta, sin depender de servicios externos para el uso cotidiano. Se recomienda una primera versión pequeña y estable; luego se amplían contenidos y tipos de actividad.

### Objetivos principales

- Establecer una rutina de estudio diaria que el niño pueda anticipar.
- Convertir el repaso de los cinco libros en sesiones cortas y medibles.
- Reforzar lectura, comprensión, escritura, matemáticas e inglés.
- Incorporar ciencias, sociales, tecnología, arte y habilidades para la vida.
- Ajustar duración, dificultad, cantidad de preguntas y apoyos según la respuesta del niño.
- Dar al adulto información útil: qué completó, qué está practicando, qué domina y dónde necesita ayuda.
- Favorecer autonomía progresiva, no simplemente acumular tareas terminadas.
- Permitir que varios perfiles compartan los contenidos sin mezclar sus planes, respuestas ni avances.
- Organizar temas y logros por grado con rutas configurables y evidencias de aprendizaje, sin presentar el progreso de la plataforma como promoción escolar.

### Principio de diseño pedagógico

La plataforma es una herramienta familiar de práctica y organización. No diagnostica, no reemplaza al colegio, al docente ni a los profesionales que acompañan al niño. Las preferencias de aprendizaje deben configurarse individualmente: el diagnóstico por sí solo no permite asumir qué apoyos necesita cada persona.

---

## 2. Libros y materiales iniciales

Registrar los libros como fuentes de estudio. No se debe asumir el índice, las unidades ni las páginas sin revisar los ejemplares físicos o su tabla de contenido.

| Libro | Autor / editorial informada | Uso propuesto en la plataforma |
|---|---|---|
| Saber y aprender 3 | Editorial Eureka | Libro base para registrar áreas, unidades, temas, páginas y ejercicios de repaso. |
| English 3 | Editorial Phoenic | Vocabulario, expresiones, lectura, comprensión, gramática inicial y práctica auditiva/oral según las unidades reales. |
| Maní Chocolate y Paco Cuatro Ojos | Nora Carbonell | Lectura acompañada por fragmentos, comprensión, vocabulario y secuencia narrativa. |
| Querido hijo, estás despedido | Jordi Sierra i Fabra | Lectura por sesiones y actividades de comprensión, personajes, hechos, vocabulario y opinión. |
| ¡Ay, cuánto me quiero! | Mauricio Paredes | Lectura por sesiones, comprensión literal e inferencial, vocabulario y conversación sobre el texto. |

### Cómo cargar el contenido de cada libro

En el panel adulto se podrá registrar:

- Título, autor, editorial, asignatura y portada opcional.
- Unidad, capítulo o sección, respetando los nombres del libro.
- Rango de páginas que debe revisar.
- Tema o habilidad que se desea practicar.
- Objetivo concreto de aprendizaje.
- Actividades propias asociadas a esa sección.
- Estado: pendiente, en curso, repasado.

**Importante sobre derechos de autor:** usar el libro como referencia de estudio, pero crear preguntas, explicaciones y actividades originales. No cargar ni publicar escaneos completos, transcripciones extensas, ilustraciones completas ni copias digitales del libro sin autorización. Se puede guardar una referencia de páginas y notas breves del adulto.

---

## 3. Áreas de aprendizaje que tendrá la plataforma

Además de los libros, conviene mantener un catálogo de temas para que siempre existan actividades nuevas. Cada tema estará asociado a grado, área, habilidad, nivel de dificultad y objetivo.

| Área | Temas iniciales sugeridos para tercero | Ejemplos de actividades |
|---|---|---|
| Lengua castellana | Comprensión literal e inferencial, idea principal, secuencia de hechos, personajes, sustantivos, adjetivos, verbos, sinónimos, antónimos, signos de puntuación, oración y párrafo, descripción y narración. | Ordenar una historia, relacionar palabra y significado, seleccionar la idea principal, completar una oración, responder con texto o audio. |
| Matemáticas | Valor posicional, lectura y escritura de números, comparación, suma, resta, multiplicación, división como reparto, problemas cotidianos, patrones, figuras geométricas, medidas, tiempo, dinero y fracciones sencillas. | Operaciones por pasos, problemas con dinero colombiano, clasificar figuras, completar patrones, representar repartos con objetos. |
| Inglés | Saludos, números, colores, familia, escuela, animales, alimentos, objetos cotidianos, días, meses, instrucciones sencillas y oraciones básicas. | Unir palabra e imagen, escuchar y elegir, ordenar palabras, completar frases, repetir audio opcional. El contenido exacto se ajustará a English 3. |
| Ciencias naturales | Seres vivos y no vivos, cuerpo y sentidos, hábitos saludables, plantas, animales, ecosistemas, agua, materiales, clima, cuidado del ambiente y observación. | Clasificar, relacionar causa y efecto, registrar observaciones, experimentos caseros seguros con acompañamiento. |
| Ciencias sociales | Familia y comunidad, normas de convivencia, ubicación espacial, puntos cardinales, mapas, municipio, departamento, Colombia, diversidad cultural, pasado y presente. | Leer mapas sencillos, ordenar acontecimientos, relacionar lugares y funciones, reconocer símbolos y situaciones cotidianas. |
| Tecnología y pensamiento computacional | Partes y uso responsable de dispositivos, secuencias, instrucciones, patrones, lógica, algoritmos sin computador y seguridad digital básica. | Ordenar pasos, encontrar errores en una secuencia, resolver laberintos lógicos, clasificar información. |
| Arte y creatividad | Dibujo, formas, colores, ritmo, observación, creación de historias y proyectos manuales. | Dibujar una escena leída, completar un patrón visual, crear una historieta o grabar una explicación breve. |
| Habilidades para la vida | Organización de materiales, pedir ayuda, expresar preferencias, identificar cuándo necesita una pausa, seguir instrucciones cotidianas y reconocer emociones básicas. | Elegir entre opciones, ordenar una rutina, usar una tarjeta “necesito ayuda” o “necesito descansar”. Debe enseñarse con respeto y sin convertir las diferencias personales en faltas. |

### Alineación curricular

**Verificación de fuentes oficiales, 29 de noviembre de 2026:** la colección de Colombia Aprende presenta DBA como orientaciones de aprendizajes esenciales para planear de forma flexible y contextualizada; ofrece recursos de Lenguaje, Matemáticas, Ciencias Naturales, Ciencias Sociales, Transición e Inglés para transición y primaria. El MEN describe los Estándares Básicos de Competencias por grupos de grados: 1.º–3.º, 4.º–5.º, 6.º–7.º, 8.º–9.º y 10.º–11.º. También publica lineamientos para apoyar los planes de estudio de las instituciones, incluidos lineamientos actualizados en 2026. En la sección 18 están los enlaces consultados.

Los DBA no son un listado exhaustivo de todas las materias, ni equivalen por sí solos a un plan oficial único de temas, actividades o calificación por grado. El siguiente mapa es una **propuesta inicial propia**, no una transcripción ni una certificación curricular. Cotejar cada tema con el documento oficial específico antes de marcarlo como revisado respecto al referente; el ajuste al colegio y los libros se registra por separado cuando se disponga de ellos. Para inglés de secundaria y media usar los estándares de inglés del MEN y el plan escolar; no atribuirlos al recurso de DBA de primaria. Registrar cada referencia con institución, documento, versión o fecha, grado o grupo, página o identificador, enlace y fecha de revisión. Separar “referente nacional”, “requisito del colegio” y “ampliación familiar”; ningún elemento se marca como requisito del colegio sin comprobarlo.

Se revisaron directamente los PDF oficiales de Lenguaje v.2, Matemáticas v.2, Ciencias Naturales v.1, Ciencias Sociales v.1, Transición v.1 e Inglés para transición y primaria, enlazados en la sección 18. Las páginas señaladas abajo son las páginas impresas del documento, salvo que se indique “página del PDF”. La tabla de bases verificadas identifica ejemplos concretos revisados; el mapa panorámico posterior contiene propuestas adicionales aún no verificadas una a una.

### Bases verificadas por grado para construir las rutas

Las celdas resumen en palabras propias **algunos** referentes consultados; el número indica la página del PDF oficial correspondiente a la materia. No son el currículo completo, y las flechas de la sección siguiente representan una secuencia didáctica propuesta, no un orden obligatorio del MEN.

| Grado | Matemáticas — base verificada | Lenguaje — base verificada | Naturales — base verificada | Sociales — base verificada |
|---|---|---|---|---|
| Transición | Conteo y relaciones mediante exploración y juego. | Expresar ideas y relacionar imágenes, sonidos y textos. | Explorar el entorno. | Identidad, familia y acuerdos; estos cuatro campos se trabajan integrados (Transición, pp. 5, 8–9). |
| 1.º | Contar y resolver sumas y restas (p. 8). | Medios y comunicación no verbal (p. 8). | Sentidos y características de materiales (p. 8). | Ubicación y paisaje cercano (p. 8). |
| 2.º | Problemas aditivos y cálculos con agrupaciones (p. 15). | Medios, señales y símbolos del entorno (p. 12). | Fuerzas y estados de la materia (p. 10). | Paisaje, puntos cardinales y memoria (p. 12). |
| 3.º | Problemas con operaciones y estrategias de cálculo (p. 22). | Medios, imágenes y sonidos (p. 16); comprensión de textos (p. 18). | Luz y sombras (p. 12). | Océanos, región y actividades económicas (p. 17). |
| 4.º | Interpretar fracciones en distintos contextos (p. 30). | Analizar medios y producir textos a partir de imágenes (p. 20). | Fuerza y máquinas simples (p. 15). | Fronteras y medios urbano y rural (p. 21). |
| 5.º | Números naturales y fracciones en problemas (p. 37). | Información de medios y mensajes visuales (p. 24). | Circuitos y conductores eléctricos (p. 19). | Organización territorial y regiones de Colombia (p. 25). |
| 6.º | Cálculos con enteros y racionales (p. 45). | Medios y organizadores gráficos (p. 28). | Cargas eléctricas, propiedades y mezclas (pp. 21–22). | Tierra, relieve y orígenes (pp. 29–30). |
| 7.º | Operaciones y problemas con racionales (p. 53). | Información de medios y códigos verbales y no verbales (p. 32). | Energía, elementos y redes tróficas (pp. 24–25). | Representaciones del mundo y población urbana (pp. 33–34). |
| 8.º | Números racionales e irracionales (p. 59). | Discursos de medios y manifestaciones artísticas (p. 36). | Máquinas térmicas, reacciones químicas y gases (pp. 27–28). | Cooperación entre Estados y migraciones (p. 38). |
| 9.º | Números reales y expresiones algebraicas (p. 66). | Puntos de vista y discursos de medios (p. 40). | Movimiento, acidez y soluciones (pp. 30–31). | Ambiente y migraciones en Colombia (p. 42). |
| 10.º | Propiedades y representaciones de números reales (p. 74). | Análisis crítico de medios y textos audiovisuales (p. 44). | Fuerzas, movimiento y energía mecánica (p. 34). | Conflictos ambientales y violencia en Colombia (p. 46). |
| 11.º | Sistemas numéricos y desigualdades (p. 81). | Participación crítica y comunicación verbal y no verbal (p. 48). | Ondas e interacciones eléctricas y magnéticas (p. 37). | Protección ambiental y solución negociada de conflictos (p. 49). |

Para inglés, el documento consultado contiene una página del PDF por grado entre transición y 5.º (pp. 8–13 del PDF): el de 3.º incluye comprensión de textos breves y descripción del entorno (p. 11 del PDF). Para 6.º–11.º, el portal del MEN enlaza los estándares por grupos de grados; el detalle de unidades y su contraste puntual quedan pendientes. Los indicadores y secuencias del producto son propuestas propias basadas en estos referentes, no citas literales.

### Ruta base de tercero: qué construir primero

Cada flecha indica el orden sugerido **dentro de esa área**, no entre materias. La primera unidad de cada área puede abrirse en paralelo y no exige completar primero otro grado. Los temas de refuerzo anteriores se ofrecen si hacen falta, sin obligar a recorrer todos los grados previos. Los logros son criterios observables propuestos y las referencias muestran la relación concreta consultada.

| Área | Secuencia de unidades para la plataforma | Logro al practicar | Referente consultado |
|---|---|---|---|
| Matemáticas | Problemas de suma y resta → grupos iguales y multiplicación → reparto y división → fracciones como partes → medidas, área y perímetro → patrones, tablas y posibilidades. | Representa un problema con objetos o dibujos, elige una operación y comprueba su respuesta. | DBA Matemáticas 3.º n.º 1–5, 8, 10–11, pp. 22–25 y 27–29. |
| Lenguaje | Historia y secuencia → personajes y narrador → idea principal e inferencias → inventar y revisar un relato → mensajes con imágenes y medios → contar y explicar oralmente. | Identifica hechos y tema de una historia y expresa una idea propia sobre ella. | DBA Lenguaje 3.º n.º 1–4, 6–8, pp. 16–19. |
| Ciencias naturales | Luz y materiales → sombras → sonido y vibraciones → estados del agua y temperatura → componentes de un ecosistema → relaciones entre seres vivos. | Observa una situación segura, describe lo que cambia y propone una explicación sencilla. | DBA Naturales 3.º n.º 1–6, pp. 12–14. |
| Ciencias sociales | Océanos y zonas costeras → región, recursos y actividades → cambios del territorio → tradiciones y diversidad → tiempo y comunidad → participación y gobierno local. | Relaciona un recurso o característica de una región con una actividad y explica una contribución cultural. | DBA Sociales 3.º n.º 1–8, pp. 17–20. |
| Inglés | Palabras y frases conocidas → entender un texto breve con imágenes → describir entorno y gustos → preguntas y respuestas sencillas → expresar una opinión breve. | Comprende un detalle de un texto corto y responde una pregunta sencilla con apoyo visual. | DBA Inglés 3.º, p. 11 del PDF. |

Cada unidad se divide en introducción con ejemplo, al menos dos actividades distintas por objetivo prerequisito, repaso y cierre; al menos una tarea breve debe permitir aplicar la idea en otro contexto. Los criterios de logro y las actividades son editables, pero el paquete inicial incluye valores predeterminados que funcionan sin que el adulto tenga que configurarlos. No declarar un área completa hasta crear y revisar todas sus unidades previstas.

### Mapa inicial de grados y logros

Cada fila es un punto de partida para crear varias unidades y actividades; los logros son ejemplos observables propuestos, no logros oficiales validados individualmente. Lenguaje, matemáticas, ciencias y sociales deben desarrollarse a lo largo de toda la trayectoria; inglés, arte, tecnología, educación física, convivencia y demás áreas pertinentes se añaden según los referentes y el plan escolar. En transición priorizar juego, exploración y acompañamiento, no exámenes ni bloqueo rígido.

| Grado | Lenguaje y matemáticas: temas sugeridos | Ciencias, sociales e inglés: temas sugeridos | Ejemplo de logro observable |
|---|---|---|---|
| Transición | Oralidad, relatos, patrones y conteo con objetos. | Entorno cercano, seres vivos, convivencia y palabras cotidianas en inglés. | Ordena una rutina conocida y explica qué ocurre primero y después con apoyo. |
| 1.º | Conciencia de sonidos, lectura y escritura inicial; conteo, suma y resta con objetos. | Cuerpo, plantas, familia y comunidad; saludos y colores. | Representa una suma sencilla con objetos y explica su elección. |
| 2.º | Lectura de relatos, secuencias y oraciones; valor posicional, suma, resta e introducción a agrupaciones. | Hábitats, materiales, barrio y orientación; vocabulario cotidiano. | Identifica hechos principales de una historia y los ordena. |
| 3.º | Comprensión e inferencias iniciales; multiplicación, reparto, medidas y fracciones sencillas. | Seres vivos, agua, mapas y comunidad; frases y vocabulario de la unidad. | Resuelve un reparto con objetos y explica cómo lo hizo. |
| 4.º | Idea principal, descripción y textos informativos; operaciones, fracciones, medidas y geometría. | Ecosistemas, materia, regiones e historia de Colombia; descripciones sencillas en inglés. | Compara fracciones representadas con dibujos y justifica una comparación. |
| 5.º | Resúmenes y textos argumentativos iniciales; decimales, fracciones, proporciones iniciales y datos. | Cambios de la materia, ambiente, organización territorial y ciudadanía; lectura de textos breves en inglés. | Organiza datos de una situación en una tabla y comunica una conclusión. |
| 6.º | Tipos de texto e ideas explícitas e implícitas; números enteros y racionales, proporciones y geometría. | Células, ecosistemas, civilizaciones y espacio geográfico; rutinas y descripciones en inglés. | Compara dos representaciones de una proporción en un problema cotidiano. |
| 7.º | Interpretación, fuentes y escritura con argumentos; operaciones con racionales, expresiones algebraicas y estadística. | Sistemas de los seres vivos, transformaciones de materia, historia y sociedad; narraciones sencillas en inglés. | Usa una expresión algebraica para representar una situación y explica sus variables. |
| 8.º | Análisis de textos y argumentación; ecuaciones, funciones iniciales, geometría y datos. | Reproducción, genética inicial, energía y transformaciones sociales; comunicación sobre experiencias en inglés. | Modela una relación sencilla mediante tabla, gráfica y expresión. |
| 9.º | Lectura crítica y escritura argumentativa; funciones, sistemas de ecuaciones, geometría y probabilidad. | Herencia y evolución, cambios químicos, historia contemporánea y ciudadanía; textos y opiniones en inglés. | Contrasta dos fuentes sobre un tema y sustenta una conclusión. |
| 10.º | Lectura crítica e investigación; funciones, trigonometría, estadística y modelación. | Mecánica, química, biología, economía y política; lectura y argumentación en inglés. | Interpreta una gráfica de movimiento y justifica una conclusión con datos. |
| 11.º | Análisis y producción de textos complejos; modelación, variación y análisis de datos. | Procesos físicos, químicos y biológicos, sociedad y participación; comunicación en inglés. | Plantea una pregunta investigable, analiza evidencias y comunica límites de su conclusión. |

Para cada grado el catálogo también debe prever rutas de arte, educación física, tecnología, ética y convivencia, y las demás áreas o proyectos definidos por el colegio; el adulto decide cómo integrarlos y puede registrar actividades sin pantalla. Filosofía y ciencias económicas y políticas deben contemplarse en la media según el plan escolar. No suponer que la aplicación reemplaza clases prácticas ni que la lista anterior cubre todos los requisitos legales o institucionales.

### Preparación y control de calidad del catálogo

1. Crear la estructura de transición y 1.º–11.º, con materias y unidades en estado “por preparar”; no presentar un grado vacío como completo.
2. Quien prepare el contenido coteja por unidad el referente pertinente y, cuando esté disponible, el plan escolar; registra tema, grado, fuente exacta, logro observable, evidencia, apoyos y prerrequisitos. Si falta revisar el referente, marcar “propuesta por revisar”; si falta el plan escolar, indicar “referente revisado; ajuste escolar pendiente”.
3. La persona responsable de preparar los paquetes revisa precisión, adecuación por edad, accesibilidad y derechos de recursos; solo incluye una unidad lista cuando contiene actividades originales o recursos con licencia compatible, criterios de revisión y una ruta de salida. Registrar autor, licencia, atribución y condiciones de cada recurso externo, incluso para uso interno; no asumir que estar en Internet permite copiarlo. Cada objetivo usado como prerrequisito tiene al menos dos actividades distintas que puedan aportar evidencia, salvo que se configure otro criterio.
4. Mantener un informe por grado y área de unidades revisadas, publicadas y pendientes. La cobertura total de todos los grados requiere trabajo curricular posterior y no queda validada por este mapa.

El adulto puede usar el paquete predeterminado sin realizar estas labores ni conocer los DBA. Si dispone del plan del colegio, puede facilitarlo más adelante para adaptar el contenido; no es requisito para empezar con las unidades ya revisadas. Las áreas o unidades aún no preparadas se señalan, sin generar una falsa sensación de cobertura.

---

## 4. Rutina diaria propuesta

La agenda debe ser configurable. Como punto de partida, probar sesiones de **25 a 35 minutos en total**, incluidos descansos, distribuidas en bloques pequeños. La duración real se ajusta observando atención, fatiga, interés y tolerancia a las transiciones; no se debe forzar a completar el plan cuando el niño está saturado.

### Ejemplo de sesión diaria

| Orden | Bloque | Duración orientativa | Qué sucede |
|---:|---|---:|---|
| 1 | Mi agenda | 2 min | Ver qué actividades hay, cuánto duran y qué viene después. |
| 2 | Actividad principal | 8–10 min | Tema del libro o habilidad prioritaria del día. |
| 3 | Pausa | 3 min | Descanso breve, movimiento o actividad no digital. |
| 4 | Segunda actividad | 8–10 min | Matemáticas, inglés o lectura, según el plan. |
| 5 | Pausa / cambio | 2–3 min | Aviso visual de transición y elección de una pausa. |
| 6 | Actividad corta | 5–7 min | Juego de repaso, ciencias, sociales o creatividad. |
| 7 | Cierre | 1–2 min | Mostrar lo completado, elegir una frase de cierre y anticipar el próximo día. |

Los minutos de la tabla suman aproximadamente 29–37 minutos, así que para una sesión inicial de 25–35 minutos el adulto puede acortar o quitar el bloque corto. Son una hipótesis, no una exigencia.

### Ejemplo de distribución semanal

| Día | Bloque principal | Segundo bloque | Bloque corto / lectura |
|---|---|---|---|
| Lunes | Lengua: Saber y aprender 3 | Matemáticas | Lectura del libro narrativo activo |
| Martes | Matemáticas: Saber y aprender 3 | English 3 | Juego de vocabulario |
| Miércoles | Lectura guiada | Ciencias naturales | Actividad de dibujo o clasificación |
| Jueves | Lengua / escritura | Matemáticas | English 3 |
| Viernes | Repaso de temas de la semana | Ciencias sociales o tecnología | Comprensión lectora y cierre semanal |
| Sábado (opcional) | Proyecto práctico corto | Lectura compartida | Actividad elegida por el niño |
| Domingo | Sin tareas obligatorias | — | Descanso o lectura libre |

La plataforma debe permitir días libres y reprogramar una actividad sin mostrar deuda, castigo, pérdida de puntos o una racha rota.

### Reglas de planificación

- Programar de 2 a 3 bloques de aprendizaje por sesión, inicialmente.
- Alternar tareas de mayor esfuerzo con tareas visuales, prácticas o preferidas.
- Evitar asignar dos actividades largas de lectura o escritura seguidas.
- Incluir repaso espaciado de contenidos anteriores, no solo temas nuevos.
- Mantener una tarea de reserva más corta para días de menor energía.
- Permitir que el niño elija entre dos actividades equivalentes cuando sea posible.
- El botón “Necesito ayuda” debe estar visible en toda actividad; “Pausa” debe permitir detenerse y volver sin perder lo avanzado.

---

## 5. Adaptaciones de experiencia para el niño

El diseño debe ofrecer estructura y flexibilidad. Las estrategias deben probarse con el niño y ajustarse a lo que realmente le funcione.

### Interfaz y presentación

- Una tarea por pantalla; evitar paneles saturados y múltiples elementos compitiendo por atención.
- Agenda visual con icono, nombre y orden de cada actividad.
- Mostrar duración estimada y progreso de forma sencilla: “Paso 2 de 4”.
- Instrucciones directas, literales, breves y acompañadas de un ejemplo cuando sea útil.
- Fuente legible, tamaño generoso, buen contraste y espacios amplios.
- Botones grandes y nombres claros; no depender solo del color para explicar estados.
- Sin animaciones automáticas, sonidos inesperados, música de fondo, contadores regresivos agresivos ni efectos parpadeantes.
- Controles para activar/desactivar audio, animación, movimiento y temporizador.
- Posibilidad de aumentar tamaño de letra y usar modo de bajo estímulo.
- No obligar a arrastrar elementos: ofrecer también selección con toque/clic, teclado o botones.
- Hablarle directamente al niño: “Elige”, “Prueba otra vez” o “Pide ayuda”; evitar términos administrativos y lenguaje para bebés.

### Cómo presentar una actividad

Cada actividad debe tener esta estructura:

1. **Qué voy a aprender:** un objetivo breve.
2. **Qué necesito:** libro, lápiz, papel u otro material, si aplica.
3. **Pasos:** entre 1 y 4 pasos cortos, visibles durante la actividad.
4. **Ejemplo:** una pregunta resuelta o una demostración.
5. **Mi turno:** una pregunta o tarea a la vez.
6. **Revisión:** ofrecer otro intento y, al revisar, mostrar la respuesta correcta con una explicación sencilla.
7. **Cierre:** confirmar qué logró y qué puede practicar después.

### Apoyos opcionales configurables

- Agenda visual diaria y mini-agenda dentro de cada tarea.
- Temporizador visual que pueda ocultarse o desactivarse.
- Aviso antes de cambiar de actividad.
- Texto acompañado de audio leído por voz grabada o síntesis local opcional.
- Ejemplos resueltos y pistas progresivas.
- Opciones de respuesta: seleccionar, escribir, decir oralmente al adulto, dibujar o resolver con objetos físicos.
- Botones “Repítelo”, “Muéstrame un ejemplo”, “Necesito ayuda” y “Quiero una pausa”.
- Anticipación visible cuando cambie el orden habitual: “Hoy el orden será diferente”.

No se debe asumir que todos estos apoyos son necesarios. El panel adulto permitirá activar solo los que ayuden al niño.

### Refuerzo positivo

- Reconocer esfuerzo, persistencia, autonomía y estrategias usadas.
- Premios visuales sencillos y metas pequeñas, acordadas con el niño.
- No usar clasificación pública, comparaciones con otros niños, pérdida de puntos por error ni mensajes de culpa.
- No condicionar necesidades básicas o afecto a terminar tareas.
- El progreso puede mostrar “Lo estoy aprendiendo”, “Lo estoy practicando” y “Ya lo puedo hacer con más autonomía”.

---

## 6. Módulos funcionales

### 6.1 Entrada por perfiles e inicio del niño — “Mi día”

**Pantalla “¿Quién va a aprender hoy?”**

- Mostrar una tarjeta grande por perfil con nombre elegido e imagen, y una tarjeta “Crear perfil”. Tocar una tarjeta abre directamente su espacio, sin contraseña ni PIN.
- Crear perfil en dos pasos: escribir el nombre o alias y elegir un avatar incluido o una foto del dispositivo; mostrar una vista previa y el botón “Crear perfil”. No pedir correo, fecha de nacimiento ni contraseña. El adulto acompaña si hace falta.
- Los avatares incluidos están disponibles sin conexión. Si se elige foto, se guarda únicamente en el servidor local; explicar antes de seleccionarla que será visible para quienes accedan a la plataforma y ofrecer avatar como alternativa. El adulto puede cambiar o quitar la imagen después.
- Tras crear el perfil se abre su espacio. Si aún no hay actividades asignadas, mostrar “Todavía no tienes actividades. Pide a un adulto que prepare tu día”, sin un botón de inicio que no haga nada.
- “Cambiar perfil” vuelve a la pantalla de tarjetas. Desde una actividad, se accede a esa opción al pausarla: primero se guardan las respuestas y se confirma que queda pausada; al volver al perfil se ofrece “Continuar”.
- Elegir un perfil **no autentica ni protege su privacidad frente a otras personas con acceso a la plataforma**: cualquiera en la red autorizada puede seleccionar otro perfil. El acceso al panel adulto sigue requiriendo su propia contraseña. El adulto puede editar y eliminar perfiles y sus datos desde ese panel, con confirmación; eliminar uno no afecta los demás.

Pantalla principal con:

- Saludo por nombre e imagen del perfil, con “Cambiar perfil” siempre visible fuera de la actividad.
- Tarjeta principal “Continuar” si hay una actividad pausada o “Comenzar” para la siguiente actividad asignada; mostrar nombre, icono y duración aproximada.
- Agenda visual del día con bloques “Ahora” y “Después”, incluidas las pausas; los demás bloques se muestran en orden, sin convertir lo pendiente en deuda.
- Accesos secundarios a “Explorar” y “Mi progreso”; no obligar a explorar el catálogo para encontrar la tarea del día.
- Al terminar, resumen amable de lo que practicó y opción “Volver a mi día”. Si no hay más actividades: “¡Terminaste por hoy!”, con acceso a explorar o cambiar de perfil.

### 6.2 Biblioteca de libros

- Lista visual de los cinco libros iniciales.
- Ficha por libro: autor, editorial, área, unidades registradas y avance.
- Lectura por sesiones y rango de páginas.
- Registro de lectura: leído con adulto, leído por el niño, escuchado o repasado.
- Campo de notas para el adulto.
- No mostrar páginas digitalizadas ni extractos extensos protegidos.

### 6.3 Catálogo, grados asignados y rutas de aprendizaje

- Catálogo compartido organizado como grado → área → unidad → tema → objetivo → actividades, con orden editable y referencias curriculares.
- El adulto asigna a cada perfil uno o varios grados, en el orden que desea trabajar; puede añadir o retirar grados sin borrar el historial. El grado escolar actual es informativo y no limita los grados que puede asignar.
- Al asignar un grado con contenido listo, cargar su paquete predeterminado de objetivos, actividades y secuencia; el adulto puede aceptarlo y comenzar sin diseñar contenidos ni establecer prerrequisitos. Si no hay paquete listo, mostrar “En preparación” y permitir elegir otro grado disponible.
- Cada área tiene su propia ruta: avanzar en matemáticas no exige terminar lengua. El adulto decide los prerrequisitos entre temas, incluso de diferentes grados, sin crear ciclos; no se desbloquea automáticamente un grado no asignado.
- Cada paquete define las áreas y objetivos iniciales del plan familiar; el adulto puede ajustarlos. “Ruta completada” significa que existe al menos un objetivo requerido, todos están logrados y la ruta prevista ha sido publicada y revisada; si todos están logrados o exceptuados y alguno carece de evidencia por excepción, mostrar “Ruta recorrida con excepciones”. Si aún faltan unidades por crear, mostrar “Lo disponible está completado; la ruta sigue en preparación”. Un grado sin contenido publicado, sin objetivos requeridos o con objetivos pendientes no se presenta como completado. Es un estado interno, no una aprobación escolar.
- Etiquetas: libro, DBA, refuerzo, ampliación, proyecto.
- Nivel de dificultad editable.
- Actividades asociadas a cada tema.
- Estado de dominio: por iniciar, practicando, necesita repaso, logrado.
- En “Explorar”, mostrar solo grados asignados: las unidades publicadas y, como anticipo no ejecutable, las previstas en preparación. Una unidad sin contenido listo indica “Estamos preparando esta ruta”; no se presenta como terminada.

### 6.4 Motor de actividades

Tipos para la primera versión:

1. Selección única.
2. Verdadero / falso.
3. Relacionar pares.
4. Ordenar secuencias.
5. Completar palabra u oración.
6. Respuesta corta.
7. Clasificar elementos.
8. Escuchar y elegir (audio opcional).
9. Actividad física o práctica fuera de pantalla con confirmación del adulto.
10. Dibujo o evidencia mediante foto, si el adulto lo habilita.

No hace falta implementar todos los tipos en la primera entrega. Empezar por selección, verdadero/falso, ordenar y completar.

Cada actividad debe guardar: objetivo, instrucciones, pasos, preguntas, respuestas aceptadas, pistas, explicación, duración orientativa, dificultad y material requerido.

### 6.5 Planificador diario y semanal

- Crear planes manuales y plantillas semanales.
- Ofrecer una semana sugerida con espacios por área a partir del paquete asignado; en cada espacio proponer la siguiente actividad ya desbloqueada cuando llegue el momento. El adulto puede aceptarla sin crear tareas y cambiarla cuando quiera. Si no alcanza el contenido listo, mostrar lo disponible y avisar qué falta, sin inventar actividades ni ejecutar tareas bloqueadas.
- Asignar actividad, fecha, orden y duración estimada.
- Alternar materias y tipos de esfuerzo.
- Reprogramar actividades sin penalización.
- Permitir que el adulto marque una tarea como opcional.
- Evitar que se generen más actividades de las que caben en el tiempo configurado.

### 6.6 Panel del adulto

- Resumen del día y de la semana.
- Selección y orden de grados para cada perfil, edición de rutas y prerrequisitos, vista previa infantil y estado de preparación curricular.
- Historial filtrable por perfil, grado y área: cuándo se desbloqueó cada tarea, por qué, qué intentos tuvo y si luego se completó o pausó.
- Actividades completadas, pausadas, omitidas y reprogramadas.
- Temas practicados y temas que conviene revisar.
- Tiempo real aproximado por bloque, sin usarlo como calificación.
- Registro de ayuda solicitada.
- Editor de libros, unidades, temas, actividades y agenda.
- Configuración de preferencias de presentación y apoyos.
- Exportación de un resumen imprimible o CSV para conversar con el docente.

### 6.7 Progreso y repaso

- Seguimiento por habilidad, no solo por asignatura.
- Historial de intentos sin tratar los errores como fracaso.
- Recomendación de repaso basada en dificultad observada y tiempo desde la última práctica.
- Una habilidad no se marca como dominada por acertar una sola pregunta.
- El adulto puede confirmar o ajustar el nivel de dominio.
- Todos los intentos, lecturas, logros, planes y estados de habilidad pertenecen al perfil activo. Los contenidos son compartidos, pero completarlos en un perfil no modifica el avance de otro.
- El niño ve un resumen sencillo: “He practicado”, “Estoy aprendiendo” y “Ya lo hago con más autonomía”, con ejemplos de habilidades; los detalles de intentos y apoyos quedan en el panel adulto. El resumen no compara perfiles ni muestra porcentajes como calificación.

### 6.8 Desbloqueo incremental e historial

La secuencia y los criterios siguientes son una propuesta configurable por el adulto, no una norma oficial ni una condición de promoción escolar:

1. Al asignar un grado, el primer tema publicado de cada área sin prerrequisitos pendientes queda disponible. En cada tema se habilita su primera actividad; las siguientes se abren al completar la actividad anterior. Una actividad completada sigue disponible para repasar. Un tema aún no publicado no se desbloquea: se muestra “Próximamente” y, cuando se publique, se evalúan los requisitos ya satisfechos.
2. Terminar una actividad significa llegar a su cierre, incluso con ayudas; no equivale por sí solo a demostrar el objetivo. El paquete preparado define qué objetivos son prerrequisito del siguiente tema; el adulto puede modificarlos, pero no necesita hacerlo. Por defecto, un objetivo se marca “logrado” cuando dos actividades distintas vinculadas a él tienen evidencia satisfactoria según el criterio de cada actividad; registrar si hubo ayudas, sin exigir independencia. Las respuestas abiertas o prácticas requieren confirmación del adulto. Una repetición de la misma actividad no cuenta como segunda actividad distinta.
3. Las actividades corregibles definen su criterio antes de publicarse; por ejemplo, “responder correctamente al menos 3 de 5 preguntas, admitiendo correcciones y ayudas”. Para cada pregunta se evalúa la última respuesta antes de revelar la solución; verla no convierte una respuesta incorrecta en evidencia satisfactoria. Después del cierre, el sistema evalúa el criterio con esas respuestas guardadas. Si falta evidencia, propone otra actividad o repetir una actividad ya disponible para mejorar su evidencia; no castiga ni bloquea otras áreas.
4. Si el primer tema de un grado asignado depende de otro grado no asignado, se informa al adulto y no se marca logrado el requisito automáticamente. El adulto puede asignar ese grado para repasar o registrar una excepción de entrada con motivo; la excepción habilita la ruta sin inventar evidencia ni completar el grado anterior. También puede desbloquear un tema concreto por decisión pedagógica, con motivo y sin marcarlo como logrado.
5. Si un objetivo vuelve a “practicando”, se modifica una ruta, se retira un grado o se publica una nueva versión, conservar lo desbloqueado, los intentos y los eventos históricos. El estado actual de la ruta se recalcula si cambian sus objetivos, pero los cierres anteriores permanecen en el historial con su versión. Un grado retirado deja de aparecer en el modo infantil, pero sus datos se conservan; al reasignarlo se recupera lo ya disponible. Los nuevos contenidos se someten a los prerrequisitos vigentes; cambios de contenido no reescriben evidencias antiguas.
6. La agenda solo ofrece actividades publicadas y disponibles del perfil. Si una actividad programada deja de estar asignada o publicada, mostrar al adulto la incidencia para reprogramar; no borrarla ni abrirla saltando las reglas. Las pausas, repasos y actividades optativas no impiden continuar, salvo que un objetivo se haya definido explícitamente como prerrequisito.

**Historial por perfil:** registrar fecha y hora, grado/tema/actividad, evento de desbloqueo, causa (regla cumplida o excepción), versión de la ruta y, para excepciones, adulto y motivo. Registrar aparte inicio, pausa, finalización, intentos, evidencia y cambios de dominio. El niño ve una lista amigable “Ya puedes jugar” y “Lo que ya hice”; el adulto ve fechas, filtros y motivos. Reabrir o repetir no crea un nuevo desbloqueo, aunque sí genera un nuevo intento.

**Ejemplo de ruta:** en matemáticas de tercero, “Problemas de suma y resta” → “Grupos iguales y multiplicación” → “Reparto y división”. Al completar la primera actividad se abre la siguiente del mismo tema; al demostrar sus objetivos con dos actividades diferentes se abre “Grupos iguales y multiplicación”. Si el adulto añade un requisito de segundo no asignado, puede asignar ese grado o registrar una excepción de entrada. El otro perfil no recibe esos desbloqueos.

### 6.9 Recorrido principal

1. Abrir la plataforma y elegir una tarjeta de perfil, o crear una con nombre e imagen.
2. En “Mi día”, tocar “Continuar” o “Comenzar”; ver qué se practicará y qué material hace falta.
3. Resolver una consigna por pantalla, con ejemplo, pista, ayuda y pausa disponibles. Guardar las respuestas al avanzar y al pausar.
4. Recibir una explicación breve, celebrar lo practicado y volver a “Mi día”; la agenda muestra el siguiente bloque o el cierre.
5. Consultar “Mi progreso” para ver lo practicado o “Explorar” para ver sus rutas disponibles y lo próximo; cambiar de perfil cuando quiera. Si el adulto necesita asignar grados o revisar detalles, entra al panel con su cuenta.

---

## 7. Ejemplos de actividades iniciales

Estas son plantillas originales de ejemplo. Deben adaptarse a lo que realmente esté viendo en sus libros y en el colegio.

| Área / fuente | Actividad | Dinámica | Evidencia de aprendizaje |
|---|---|---|---|
| Lengua / libro narrativo activo | ¿Qué pasó primero? | Ordenar 3 o 4 hechos de un fragmento que el niño ya leyó. | Reconoce la secuencia de hechos. |
| Lengua / libro narrativo activo | Conozco las palabras | Elegir el significado de una palabra usando una explicación original del adulto. | Amplía vocabulario en contexto. |
| Matemáticas / Saber y aprender 3 | Resuelvo paso a paso | Leer un problema breve, identificar datos, elegir operación y resolver. | Explica o demuestra el procedimiento. |
| Inglés / English 3 | Match the word | Relacionar vocabulario de la unidad con imágenes. | Reconoce vocabulario del tema. |
| Ciencias | Vivo o no vivo | Clasificar ejemplos y explicar una elección. | Diferencia características básicas. |
| Sociales | Mi lugar en el mapa | Identificar casa, barrio, municipio y departamento en un esquema. | Comprende relaciones espaciales básicas. |
| Tecnología | Ordena las instrucciones | Organizar pasos para realizar una tarea cotidiana. | Comprende secuencias y algoritmos simples. |
| Habilidades para la vida | Elijo lo que necesito | Seleccionar “seguir”, “necesito ayuda” o “necesito pausa” en un ejemplo. | Practica comunicar una necesidad. |

### Ejemplo de una actividad dentro de la plataforma

**Título:** La semilla viajera  
**Objetivo:** identificar el orden de tres acontecimientos.  
**Instrucción:** “Elige qué pasó primero, después y al final”.

El adulto presenta esta historia original: “Una niña puso una semilla en una maceta. La regó con agua. Después, apareció un brote”. En pantalla aparecen tres tarjetas: “Apareció un brote”, “Puso la semilla en una maceta” y “Regó la semilla”. El niño toca primero una tarjeta para colocarla en “Primero”, luego otra para “Después” y la última para “Al final”; puede cambiar una elección con botones, sin arrastrar.

**Ayudas:** “Repítelo”, un ejemplo resuelto y la pista “Busca qué hizo antes de regar”. La lectura en audio es opcional; también puede pedir ayuda o pausar.  
**Retroalimentación:** si el orden no coincide, decir “Revisemos: ¿qué necesitaba hacer antes de regar?” y permitir corregir. Al revisar, mostrar “Primero puso la semilla, después la regó y al final apareció el brote”. Guardar el intento y las ayudas en el perfil activo, sin quitar puntos.

### Otras actividades listas para adaptar

| Actividad | Pantalla y acción | Ayuda y cierre |
|---|---|---|
| Matemáticas: reparto | “Hay 12 lápices para 3 niños. ¿Cuántos recibe cada uno?” Mostrar 12 objetos y opciones 3, 4 y 6; elegir una. | Pista: repartir uno a uno. Explicar que 3 grupos de 4 suman 12; permitir probar otra vez. |
| Inglés: colores | Mostrar tres figuras de colores y “Choose the blue one”; elegir la figura azul. Añadir audio solo si está habilitado. | Pista: “Blue significa azul”. Confirmar con “Blue = azul” y ofrecer otro ejemplo con vocabulario de la unidad real. |
| Lectura del libro físico | Indicar el rango de páginas registrado por el adulto y, después de leer, presentar una pregunta original sobre ese fragmento. | Permitir lectura compartida y pedir ayuda; el adulto registra la modalidad. No copiar el texto del libro en la actividad. |

Comenzar con 3–5 preguntas breves por actividad, ajustables por el adulto. No introducir cronómetro obligatorio; una respuesta incorrecta ofrece una pista o explicación y otro intento, y el niño puede continuar o pausar sin penalización. Las respuestas abiertas o prácticas requieren revisión del adulto, no una calificación automática.

### Dos actividades concretas para la primera unidad de matemáticas

Estas actividades originales son especificaciones para implementar, no funcionalidades ya disponibles. Su objetivo compartido es resolver situaciones de suma y resta con apoyo de objetos o dibujos; se relaciona con Matemáticas 3.º, DBA n.º 1, p. 22. Presentar una pregunta por pantalla, permitir dibujar o usar objetos físicos y ofrecer la pista antes de mostrar la respuesta explicada.

| Actividad | Preguntas y respuestas esperadas | Pista y retroalimentación |
|---|---|---|
| 1. Junto y encuentro | 1) Hay 8 fichas y llegan 4: **12**. 2) Hay 15 hojas y llegan 3: **18**. 3) Hay 6 lápices y llegan 5: **11**. | “Junta los dos grupos y cuenta”. Ejemplo de explicación: “8 + 4 = 12; agregamos cuatro a ocho”. |
| 2. Quito y comparo | 1) Hay 14 fichas y se retiran 5: **9**. 2) Hay 17 hojas y se usan 6: **11**. 3) Ana tiene 13 lápices y Luis 9: ¿cuántos más tiene Ana? **4**. | “Quita los que se fueron o cuenta cuánto falta para igualar”. Ejemplo: “De 9 a 13 hay 4; 13 − 9 = 4”. |

Cada actividad acepta la respuesta numérica indicada; tras una respuesta incorrecta ofrece pista y otro intento sin limitar intentos. Al revisar cada pregunta, registra la última respuesta anterior a revelar la solución y explica el procedimiento. Para la evidencia de cada actividad, usar al menos **2 de 3 respuestas correctas antes de revelar la solución**, incluso con ayuda; guardar también las ayudas. Al terminar la actividad 1 se abre la 2; si ambas aportan evidencia satisfactoria, se cumple el requisito para “Grupos iguales y multiplicación”, que se desbloquea cuando esté publicado. Si una no alcanza el criterio, se puede repetir; completar dos veces la misma no sustituye a la otra. El adulto puede acompañar, pero no necesita corregir estas respuestas.

### Otras cuatro parejas de actividades para empezar

Cada pareja practica un mismo objetivo inicial de la ruta de tercero. Implementar cada pregunta como selección única: las opciones aparecen entre paréntesis y la respuesta correcta en **negrita**. Usar el mismo criterio de 2 de 3 anterior, pistas, reintentos, solución explicada y desbloqueo por pareja. Para respuestas abiertas y prácticas que se agreguen después sigue siendo necesaria la revisión del adulto.

| Área y objetivo | Primera actividad: tres preguntas | Segunda actividad: tres preguntas | Pista y explicación |
|---|---|---|---|
| Lenguaje: reconocer hechos y secuencia | Texto original: “Lina encontró una semilla. La sembró en una maceta. La regó”. 1) ¿Qué encontró? (**semilla** / piedra). 2) ¿Dónde la sembró? (**maceta** / caja). 3) ¿Qué hizo al final? (**regó** / encontró). | Texto original: “Tomás buscó su cometa. La llevó al parque. Allí la hizo volar”. 1) ¿Qué buscó? (**cometa** / pelota). 2) ¿Adónde fue? (**parque** / tienda). 3) ¿Qué hizo primero? (**buscó la cometa** / la hizo volar). | “Busca la frase que cuenta ese momento”. Explicar el orden con las palabras primero, después y al final. |
| Naturales: comparar materiales según el paso de luz | 1) Para ver a través de una ventana se usa vidrio (**transparente** / opaco). 2) Una caja de cartón no deja pasar la luz: es (**opaca** / transparente). 3) Si se interpone cartón ante una linterna aparece una (**sombra** / lluvia). | 1) Un vidrio transparente deja pasar (**mucha luz** / ninguna luz). 2) Una pared opaca deja pasar (**ninguna luz** / toda la luz). 3) La sombra aparece donde un objeto (**bloquea la luz** / produce agua). | “Piensa si puedes ver a través del material”. Explicar que un material opaco bloquea la luz; no mirar directamente al sol ni a una linterna. |
| Sociales: océanos y vida costera | 1) Colombia tiene costa en el Pacífico y el (**Caribe** / Ártico). 2) El Caribe es un (**mar** / desierto). 3) En algunas costas se practica la (**pesca** / minería lunar). | 1) El océano al oeste de Colombia es el (**Pacífico** / Índico). 2) Cuidar las playas ayuda a proteger (**ecosistemas y comunidades** / solo edificios). 3) El mar Caribe pertenece al océano (**Atlántico** / Índico). | Usar un mapa sencillo sin datos personales. Explicar que mares y océanos conectan ecosistemas y actividades de las comunidades costeras. |
| Inglés: comprender frases sencillas con apoyo visual | Con imágenes: 1) “The cat is black”: ¿qué animal? (**gato** / perro). 2) ¿De qué color? (**negro** / azul). 3) “The dog is big”: ¿cómo es el perro? (**grande** / pequeño). | Con imágenes: 1) “The house is blue”: ¿qué es azul? (**casa** / árbol). 2) “The tree is green”: ¿de qué color es el árbol? (**verde** / rojo). 3) “The park is big”: ¿cómo es el parque? (**grande** / pequeño). | “Busca la palabra que conoces y mira el dibujo”. Explicar la frase en español y, si está activado, ofrecer audio local opcional. |

El paquete inicial de ejemplo reúne estas ocho actividades y las dos de matemáticas. Antes de incorporarlas a la aplicación, la persona que prepare el contenido debe comprobar sus opciones, explicaciones, accesibilidad y correspondencia con los referentes; el adulto que usa la plataforma no necesita redactarlas.

---

## 8. Diseño visual y experiencia de usuario

### Dirección visual basada en Refero

La URL compartida, [Refero Styles](https://styles.refero.design/), es una biblioteca de referencias de diseño y sistemas visuales que pueden consultarse como archivos `DESIGN.md`; no es una plantilla única. Para este producto se propone tomar la categoría **“Kids & family product”** como punto de partida y combinarla con una estética limpia, con una sola acción principal por pantalla.

La interfaz debe sentirse infantil por su claridad, ilustraciones y tono, no por saturación de colores o decoraciones.

### Sistema visual propuesto

| Elemento | Recomendación inicial |
|---|---|
| Fondo general | Gris muy claro cálido `#F6F7F9` |
| Superficies / tarjetas | Blanco `#FFFFFF` |
| Color principal | Azul medio `#3B5B8A` |
| Acento | Ámbar suave `#E6A23C` |
| Estado positivo | Verde sobrio `#3C8D70` |
| Texto principal | Azul carbón `#202A36` |
| Texto secundario | Gris `#596579` |
| Tipografía | Atkinson Hyperlegible o Nunito Sans, autoalojada; alternativa del sistema |
| Bordes | Redondeados, aproximadamente 14–18 px |
| Espaciado | Escala consistente de 8 px |
| Iconografía | Simple, reconocible y acompañada por texto |
| Ilustraciones | Amables, consistentes y discretas; evitar fondos cargados |

Los colores son una propuesta inicial propia para el proyecto, no una paleta oficial extraída de Refero. Se deben validar en pantalla real y comprobar contraste suficiente.

### Pantallas clave

1. **¿Quién va a aprender hoy?:** tarjetas de perfiles y “Crear perfil”.
2. **Crear perfil:** nombre y elección de avatar o foto con vista previa.
3. **Mi día:** agenda, actividad actual y descansos.
4. **Actividad:** una instrucción, un ejemplo, una pregunta y controles de ayuda.
5. **Explorar:** materias y biblioteca con portadas o iconos, sin desplazar la agenda.
6. **Mi progreso:** habilidades practicadas, historial sencillo de lo desbloqueado y logros personales sin ranking.
7. **Panel adulto:** perfiles, agenda, temas y progreso.
8. **Editor de actividades:** formulario para crear y probar ejercicios.

### Reglas de navegación

- En el modo niño, tres opciones principales persistentes: “Mi día”, “Explorar” y “Mi progreso”. “Cambiar perfil” es una acción secundaria; durante una actividad se simplifica la pantalla a la tarea, ayuda y pausa.
- No incluir enlaces externos visibles al niño.
- Mantener ubicación y botones en el mismo lugar entre pantallas.
- Al salir de una actividad no terminada, guardar las respuestas, confirmar que queda pausada y ofrecer continuarla después.
- Usar icono más palabra; no depender de iconos desconocidos.
- Diseño responsive para escritorio, tableta y móvil, con prioridad visual en tableta horizontal y escritorio.
- En “Explorar”, mostrar una ruta con tarjetas “Disponible”, “En curso”, “Completada” y “Después”; acompañar cada estado con texto e icono. Para lo que falta, explicar “Primero practica …” y mostrar el siguiente paso disponible en vez de un candado sin explicación.
- Adaptar vocabulario e ilustraciones a la edad: lúdico y claro en primaria, más sobrio en secundaria y media. Evitar navegación infantilizante para estudiantes mayores y mantener los mismos controles accesibles.

---

## 9. Arquitectura técnica propuesta

### Stack recomendado

Aprovechar el entorno conocido del proyecto y mantener el mantenimiento sencillo:

- **Backend:** Laravel 13.
- **Interfaz:** Blade + Bootstrap 5; Livewire puede incorporarse para interacciones sin construir una SPA completa.
- **Base de datos:** MySQL 8.4.
- **Servidor web:** Nginx.
- **Contenedores:** Docker Compose.
- **Archivos:** volumen local persistente para portadas, audios propios y evidencias opcionales.
- **PWA:** opcional en una segunda etapa, para instalar la web y permitir consulta de contenido previamente almacenado.

Se recomienda no introducir Redis, colas o servicios adicionales en el MVP salvo que una necesidad real lo justifique.

### Diagrama lógico

```mermaid
flowchart TD
    A[Tableta o computador en red local] --> B[Nginx]
    B --> C[Laravel]
    C --> D[MySQL]
    C --> E[Archivos locales]
    C --> P[Selección o creación de perfil]
    P --> F[Modo niño del perfil elegido]
    C --> G[Panel adulto]
    F --> H[Agenda y actividades]
    G --> I[Libros, temas y configuración]
    G --> J[Seguimiento y reportes]
    H --> D
    I --> D
    J --> D
```

### Despliegue local

- Ejecutar los servicios mediante `docker compose`.
- Exponer el sitio solo a la LAN del hogar o a una VPN privada administrada por el adulto.
- Usar `educacion.cortexdev.win` como nombre canónico. Configurar DNS interno o de la VPN para que resuelva a la dirección privada del servidor, y el proxy Nginx para ese nombre; no asumir que ya existe el registro ni cambiar infraestructura como parte de este plan.
- Servir HTTPS con un certificado válido para ese nombre; por ejemplo, emisión y renovación mediante desafío DNS si se controla el dominio, o una CA local instalada y confiable en todos los dispositivos. Documentar la renovación y verificar el certificado desde cada dispositivo.
- No publicar el puerto en Internet ni abrirlo en el router.
- Configurar copias de seguridad automáticas de la base de datos y los archivos.
- Probar restauración de una copia antes de dar por terminado el despliegue.

### Uso sin Internet

El backend y los contenidos guardados en la máquina local funcionarán dentro de la red doméstica sin depender de una plataforma educativa externa. La instalación PWA y el funcionamiento completamente offline en tabletas deben tratarse como mejora posterior: los service workers requieren un contexto seguro, por lo que el acceso desde otros dispositivos de la LAN normalmente necesitará HTTPS y un certificado local confiable.

El dominio solicitado no implica acceso público: fuera de casa se usa una VPN privada con resolución DNS correspondiente. Si se desea publicar Internet, hay que rediseñar el acceso infantil sin contraseña y la protección de datos antes de hacerlo; no basta con abrir puertos. La obtención o renovación de certificados públicos puede requerir Internet, aunque el estudio diario no.

---

## 10. Modelo de datos inicial

Diseñar una base de datos pequeña, normalizada y preparada para añadir materias y libros.

| Tabla | Responsabilidad | Campos orientativos |
|---|---|---|
| `users` | Cuentas adultas autorizadas | nombre visible, correo o identificador, contraseña, rol |
| `child_profiles` | Identidad local de cada perfil infantil, sin credenciales | alias, avatar elegido o referencia a foto local, grado, zona horaria |
| `grades` | Grados del catálogo | nombre, orden educativo, nivel |
| `profile_grade_assignments` | Grados elegidos por perfil | perfil, grado, orden, estado activo o retirado, fechas |
| `profile_grade_objectives` | Alcance familiar del grado asignado | asignación, objetivo, requerido u opcional, excepción y motivo si aplica |
| `subjects` | Catálogo de materias | nombre, color, icono, orden |
| `books` | Libros registrados | título, autor, editorial, asignatura, portada opcional |
| `book_sections` | Unidades, capítulos o rangos compartidos | libro, título, páginas inicial/final, orden |
| `units` | Unidades por grado y área | grado, materia, nombre, orden, estado de revisión y publicación |
| `topics` | Temas y subtemas ordenados | unidad, nombre, orden, dificultad, descripción |
| `learning_objectives` | Objetivos medibles | tema, objetivo, criterio de logro, evidencia, referente curricular opcional |
| `curriculum_references` | Trazabilidad de las fuentes | entidad, documento, versión o fecha, grado o grupo, página o identificador, enlace, fecha de revisión, origen |
| `objective_references` | Relación entre objetivos y referentes | objetivo, referencia, estado de revisión |
| `topic_prerequisites` | Requisitos de la ruta | tema de destino, objetivo requerido, versión de ruta |
| `activities` | Actividades reutilizables ordenadas por tema | título, tipo, instrucciones, objetivo, orden, criterio de evidencia, duración, dificultad, estado, versión |
| `activity_questions` | Preguntas y respuestas | actividad, enunciado, opciones, respuesta, explicación, pista, orden |
| `activity_topic` | Relación actividad-tema | actividad, tema |
| `activity_book_section` | Relación actividad-libro | actividad, sección |
| `daily_plans` | Planes por fecha | perfil, fecha, estado, notas del adulto |
| `daily_plan_items` | Bloques de un plan | plan, actividad, orden, duración, opcional, estado |
| `activity_attempts` | Intentos y recuperación de una actividad | perfil, actividad, bloque del plan opcional, estado, respuestas guardadas, pistas usadas, resultado, duración aproximada |
| `skill_progress` | Progreso por objetivo | perfil, objetivo, nivel actual, última práctica, nota del adulto |
| `unlock_events` | Historial de tareas y temas desbloqueados | perfil, elemento, fecha y hora, causa, versión de ruta, adulto y motivo cuando corresponda |
| `progress_events` | Historial de evidencias y cambios de dominio | perfil, objetivo, intento o revisión, estado anterior y nuevo, fecha, adulto cuando corresponda |
| `learning_preferences` | Apoyos configurables | perfil, tipo de apoyo, valor |
| `reading_sessions` | Registro de lectura | perfil, libro, fecha, páginas, modalidad, observación |
| `rewards` | Logros personales | nombre, descripción, icono, criterio |
| `earned_rewards` | Logros obtenidos | perfil, logro, fecha |

Las claves foráneas deben asociar cada registro personal con su perfil; los bloques heredan el perfil de su plan. El estado de lectura o repaso de una sección se calcula a partir de los registros del perfil o se guarda en una relación perfil-sección, nunca en la sección compartida. Las consultas y las escrituras del modo niño usan el perfil seleccionado, también al retomar una actividad. Cambiar de perfil no transfiere el intento en curso. Cada desbloqueo se registra una sola vez por perfil y elemento; intentos y cambios posteriores son eventos separados. Conservar versiones de ruta, criterios y actividades a los que apuntan los eventos para interpretar el historial después de editar contenidos.

Guardar cada respuesta confirmada y el estado del intento en el servidor local; al pausar o salir, confirmar el guardado antes de navegar. Si falla, mostrar un error claro y mantener la pantalla y las respuestas para reintentar: no indicar que se guardó ni prometer recuperación tras cerrar la página. El progreso de actividades libres también se atribuye al perfil, aunque no pertenezcan a un plan.

### Consideraciones sobre datos infantiles

- No es necesario guardar el diagnóstico clínico ni el código médico para que funcione la plataforma.
- Guardar únicamente preferencias funcionales necesarias para la experiencia, por ejemplo: tamaño de texto, audio activo, necesidad de avisos, duración de bloques y tipo de respuesta preferida.
- Preferir un alias y un avatar; no pedir ni publicar nombre completo, colegio, dirección u otros datos identificables. La foto de perfil es opcional, permanece local y es visible a quienes puedan acceder a la plataforma.
- Limitar el panel adulto a cuentas autorizadas.
- No añadir publicidad, píxeles de seguimiento, perfiles comerciales ni analítica externa.
- Conservar los datos hasta que el adulto elimine el perfil o sus evidencias; confirmar la eliminación y retirar sus registros e imágenes del almacenamiento activo sin afectar otros perfiles. Las copias de seguridad pueden conservarlos hasta su vencimiento: informar al adulto y definir su plazo antes del despliegue; una restauración puede recuperarlos.
- Para fotos de perfil y evidencias opcionales, validar tipo y tamaño en el servidor, almacenar fuera de la raíz pública y servir solo a dispositivos con acceso autorizado a la plataforma. Permitir reemplazar y borrar la foto; no usar servicios externos.

---

## 11. Seguridad y operación local

- Autenticación de adulto con contraseña segura.
- Selección y creación de perfil infantil sin contraseña ni PIN. No constituye una barrera de acceso entre niños: limitar la red a dispositivos de confianza y no mostrar datos sensibles en el modo niño.
- Roles y políticas de autorización en Laravel.
- Protección CSRF, validación de formularios, escape de contenido y límites de intentos de acceso.
- Cookies seguras cuando se use HTTPS.
- No exponer base de datos ni phpMyAdmin a la LAN completa; administrar desde el servidor o una red confiable.
- Firewall para aceptar únicamente dispositivos de la red permitida.
- Actualizar imágenes Docker y dependencias con una ventana de mantenimiento controlada.
- Copia diaria de MySQL y copia periódica de archivos; conservar varias versiones.
- Probar periódicamente el procedimiento de restauración.
- Proteger también los respaldos, incluidos fotos y datos por perfil; documentar quién puede acceder, dónde se guardan y cuándo caducan.

---

## 12. Indicadores de progreso

Medir aprendizaje y autonomía con señales útiles, no con una única nota.

| Indicador | Qué muestra | Cómo usarlo |
|---|---|---|
| Actividades iniciadas / terminadas por perfil | Participación en el plan propio | Detectar planes demasiado largos o poco atractivos, sin comparar niños. |
| Objetivos practicados | Temas que ha trabajado | Evitar repetir siempre las mismas habilidades. |
| Nivel por habilidad | Por iniciar, practicando, necesita repaso, logrado | Orientar la próxima actividad. |
| Pistas usadas | Tipo de apoyo que necesitó | Decidir si conviene cambiar la explicación o el nivel. |
| Pausas solicitadas | Cuándo pidió descanso | Ajustar duración y secuencia, no penalizar. |
| Lectura acumulada | Sesiones y páginas registradas | Dar continuidad a los libros. |
| Autonomía | Si comenzó o completó con ayuda, con recordatorio o de forma independiente | Reconocer avances funcionales. |
| Ruta e historial | Grados asignados, temas disponibles, desbloqueos y su causa | Decidir siguientes pasos y detectar requisitos pendientes, sin comparar perfiles. |

### Criterio de dominio sugerido

Como orientación inicial, registrar un objetivo como “logrado” cuando lo demuestra en más de una actividad o contexto y con el nivel de ayuda definido por el adulto. No usar un porcentaje aislado como único criterio. El adulto podrá devolverlo a “practicando” cuando sea necesario.

---

## 13. Plan de implementación por fases

### Fase 0 — Preparación pedagógica y contenidos

**Entregables:**
- Referencias de los cinco libros; añadir temas y unidades reales cuando se puedan consultar los ejemplares.
- Horario semanal inicial.
- Preferencias observadas del niño: tamaño de letra, sonido, temporizador, pausas, tipo de respuesta.
- Selección de los primeros objetivos y 10 actividades concretas de la sección 7.
- Cotejo inicial de referentes de tercero y preparación del paquete predeterminado; ajuste al plan escolar cuando esté disponible. La tabla verificada aporta bases por grado, no cobertura curricular completa.

**Criterio de salida:** existe una primera semana de trabajo realista y cada actividad tiene objetivo, instrucciones y respuesta esperada.

### Fase 1 — Base técnica y perfiles

**Entregables:**
- Proyecto Laravel, Docker Compose, Nginx y MySQL.
- Autenticación de adulto y pantalla de selección y creación de varios perfiles infantiles sin contraseña.
- Nombre, avatar incluido o foto local opcional; cambio de perfil y administración de perfiles por el adulto.
- Catálogo de materias, libros y temas.
- Estructura de grados y asignaciones por perfil; estados de contenido pendiente y revisado.
- Preferencias visuales básicas.

**Criterio de salida:** se crean y seleccionan dos perfiles sin credenciales infantiles; el adulto entra con su cuenta y registra libros y temas sin tocar la base de datos manualmente.

### Fase 2 — Mi día y planificador

**Entregables:**
- Agenda visual diaria.
- Creación y edición de planes.
- Bloques con duración orientativa.
- Estados pendiente, en curso, completado, pausado y reprogramado.
- Pantalla de cierre diario.
- Plan y estado propios de cada perfil, con mensaje claro cuando no hay actividades.

**Criterio de salida:** el niño puede elegir su perfil, ver su agenda y seguir la secuencia con ayuda mínima del adulto, según lo que sea apropiado para él; cambiar de perfil muestra la agenda correspondiente.

### Fase 3 — Motor de actividades

**Entregables:**
- Selección única, verdadero/falso, ordenar y completar.
- Retroalimentación con explicación y pistas.
- Registro de intentos y apoyos utilizados.
- Botones de pausa y ayuda.
- Guardado y recuperación de respuestas por perfil, también al cambiar de perfil.

**Criterio de salida:** se puede completar o pausar y retomar una actividad en el perfil original, y consultar su resultado en el panel adulto sin mezclarlo con otro perfil.

### Fase 4 — Libros y contenidos de grado tercero

**Entregables:**
- Carga de unidades y rangos de páginas cuando estén disponibles.
- Registro de lectura.
- Actividades asociadas a los cinco libros.
- Paquete inicial precargado de Matemáticas, Lengua, Inglés, Ciencias y Sociales, incluidas las diez actividades especificadas en la sección 7, revisadas y listas para una semana sugerida.
- Orden de temas y actividades, prerrequisitos, desbloqueo incremental e historial por perfil conforme a 6.8; excepciones de entrada registradas por el adulto.

**Criterio de salida:** el adulto puede aceptar una semana sugerida de actividades preparadas sin consultar los libros; una ruta de tercero demuestra desbloqueos, repaso y recuperación del historial para dos perfiles. Las actividades vinculadas a libros se añaden después de verificar sus unidades y páginas.

### Fase 5 — Progreso y reportes

**Entregables:**
- Estado por objetivo.
- Historial de intentos.
- Reporte semanal para el adulto.
- Exportación CSV o impresión.
- Logros personales no competitivos.
- Resumen infantil de habilidades propias y filtros por perfil en el panel adulto.

**Criterio de salida:** el adulto identifica qué reforzar la semana siguiente sin interpretar el sistema como calificación clínica o escolar.

### Fase 6 — Accesibilidad, respaldo y PWA

**Entregables:**
- Pruebas con el niño y ajustes de interfaz.
- Modo de bajo estímulo y tamaños de texto.
- Validación de contraste y navegación por teclado.
- Backups y restauración probados.
- PWA y caché local, si el uso real lo justifica.

**Criterio de salida:** funciona de forma estable en los dispositivos de casa y existe un procedimiento probado de recuperación.

### Fase 7 — Ampliación curricular a todos los grados

**Entregables:** completar gradualmente unidades, logros observables, actividades y referencias cotejadas desde transición hasta 11.º; contrastar cada grado y área con el colegio, y mantener visibles las brechas de contenido.

**Criterio de salida:** el informe de cobertura identifica por grado y área lo revisado, publicado y pendiente; no se declara completa una ruta hasta contar con fuentes, evidencias, actividades y revisión pedagógica. Priorizar tercero y después los grados asignados por el adulto.

---

## 14. Alcance recomendado del MVP

Para evitar que el proyecto se vuelva demasiado grande antes de empezar, la primera versión debe incluir únicamente:

- Varios perfiles infantiles con selección y creación por nombre y avatar o foto local, sin contraseña ni PIN; uno o más adultos con cuenta protegida.
- Cinco libros registrados.
- Materias y temas iniciales.
- Paquete de tercero precargado con las diez actividades de la sección 7, sus pistas, respuestas, criterios y secuencia, más una semana sugerida sin configuración pedagógica.
- Catálogo estructurado de transición a 11.º y asignación de uno o varios grados por perfil; contenido publicado inicial de tercero, con los demás grados visibles al adulto como pendientes hasta prepararlos.
- Una ruta de tercero con temas y actividades ordenados, desbloqueo incremental, excepciones del adulto e historial persistente por perfil.
- Agenda diaria y plan semanal.
- Cuatro tipos de actividad: selección, verdadero/falso, ordenar y completar.
- Instrucciones breves, ejemplo y retroalimentación.
- Pausa, ayuda, guardado y reanudación de actividad por perfil.
- Progreso básico propio para el niño y panel adulto filtrado por perfil.
- Persistencia local en MySQL y despliegue Docker.

La accesibilidad básica y los respaldos probados de la fase 6 son requisitos para liberar el MVP, no mejoras posteriores. Dejar para fases siguientes: reconocimiento de voz, generación automática de preguntas con IA, sincronización en la nube, chat, videollamadas, notificaciones externas, PWA offline completa y analítica avanzada. No se contemplan rankings.

### Prueba piloto

Antes de crear muchos ejercicios, usar la plataforma durante 2 semanas con pocas actividades. Observar:

- Si puede elegir o crear su perfil, identificar “Comenzar” o “Continuar” y volver a su día sin explicaciones largas.
- Si anticipa mejor las transiciones.
- Qué duración de bloque funciona en la práctica.
- Qué tipo de preguntas disfruta o evita.
- Cuándo pide ayuda o descanso.
- Si la retroalimentación le resulta clara.
- Si comprende por qué se abrió una actividad y puede encontrar la siguiente o volver a practicar una anterior.

Modificar la plataforma a partir de esas observaciones. El objetivo de la prueba no es medir obediencia ni forzar cumplimiento, sino comprobar si la herramienta facilita el aprendizaje y la autonomía.

---

## 15. Criterios de aceptación del producto

La primera versión se considera lista cuando:

- En un dispositivo de la red autorizada, se pueden crear al menos dos perfiles con nombre y avatar o foto local, sin correo, contraseña ni PIN, y entrar tocando su tarjeta.
- Un perfil recién creado sin plan explica que un adulto debe preparar actividades; se puede cambiar de perfil y volver a entrar.
- El adulto puede crear libros, unidades, temas y actividades desde la interfaz.
- El adulto puede asignar tercero y aceptar una semana sugerida del paquete precargado sin crear preguntas, configurar prerrequisitos ni consultar los libros.
- El adulto puede programar una semana para cada perfil y cambiarla sin perder el historial; solo una cuenta adulta autenticada puede administrar planes y editar o eliminar perfiles, aunque el niño puede crear uno sin cuenta.
- El adulto asigna varios grados en el orden elegido a un perfil; un grado sin contenido publicado muestra que está en preparación. Retirar y reasignar un grado conserva sus desbloqueos e intentos.
- Con dos perfiles en una ruta publicada, completar una actividad abre la siguiente solo en ese perfil y registra un evento fechado. Dos actividades distintas con evidencia satisfactoria cumplen el requisito del siguiente tema, que se desbloquea si está publicado; repetir una sola no equivale a dos. El historial conserva causa y versión de ruta.
- Una ruta de grado solo se presenta como completada cuando está publicada y revisada y se logran todos los objetivos requeridos del plan; las excepciones aparecen diferenciadas y un grado vacío, en preparación o con pendientes nunca se muestra como completado.
- Si el requisito pertenece a un grado no asignado, se informa al adulto; este puede asignarlo o registrar una excepción con motivo. La excepción no marca logrado el requisito. Una revisión posterior del objetivo no borra el historial ni vuelve a bloquear contenidos ya abiertos.
- El planificador no permite ejecutar tareas bloqueadas o no asignadas; identifica las actividades programadas que dejan de estar disponibles para que el adulto las reprograme.
- El niño ve una sola actividad a la vez y conoce qué viene después.
- Cada actividad tiene instrucciones breves, ejemplo o pista y retroalimentación.
- Se puede pausar, pedir ayuda, cambiar de perfil y retomar en el perfil original sin perder respuestas guardadas. Si falla el guardado, se informa y se puede reintentar.
- Los errores no generan castigos ni pérdida de progreso.
- Al completar una actividad con un perfil, su intento y avance aparecen solo en ese perfil y en su vista del panel adulto; el otro perfil mantiene sus propios datos, incluso tras volver a entrar.
- El sistema registra por perfil actividad, duración aproximada, pistas y nivel de ayuda; el niño ve su resumen y el panel adulto muestra progreso por habilidad.
- El adulto puede cambiar o borrar la foto y eliminar un perfil con confirmación, sin alterar los demás; se informa de la conservación en respaldos.
- El contenido y las cuentas se guardan en el servidor local.
- No se requiere una cuenta externa para estudiar en casa.
- `https://educacion.cortexdev.win` resuelve en la red autorizada o VPN al servidor privado, presenta un certificado confiable y no está publicado en Internet.
- Existe copia de seguridad y se ha probado una restauración.

---

## 16. Decisiones pendientes para la siguiente iteración

Estas decisiones no bloquean el diseño inicial, pero conviene resolverlas antes de cargar todo el contenido:

1. **Dispositivo principal:** computador, tableta o ambos.
2. **Horario real:** días disponibles y momento del día en que suele estar más receptivo.
3. **Duración inicial:** probar 25, 30 o 35 minutos y ajustar con observación.
4. **Modo de respuesta:** lectura propia, audio, escritura, selección, respuesta oral al adulto o combinación.
5. **Contenido exacto de los libros:** fotografías del índice o lista de unidades y páginas, sin necesidad de escanear el libro completo.
6. **Acceso:** solo en la red de casa o también mediante VPN privada desde otro lugar.
7. **Fotos y conservación:** si la familia quiere usar fotos o solo avatares, y por cuánto tiempo conservar las copias de seguridad.
8. **Plan escolar y prioridades:** obtener el plan del colegio y acordar qué grados y áreas, además de tercero, se revisarán y cargarán primero.
9. **Dominio y red:** confirmar control de DNS, servidor, acceso por LAN/VPN y método de certificado para `educacion.cortexdev.win`; no abrir acceso público sin rediseñar la seguridad.

---

## 17. Cambios realizados en esta versión

| Secciones | Cambio concreto |
|---|---|
| 1 y 3 | Bases por grado contrastadas con páginas de documentos oficiales y ruta detallada de tercero; cobertura completa pendiente. |
| 6.3, 6.6–6.9 y 8 | Asignación de grados por perfil, rutas, desbloqueos, excepciones, historial y recorrido amigable según edad. |
| 6.5 y 7 | Semana sugerida y diez actividades iniciales especificadas para que la familia no tenga que redactar ejercicios. |
| 9–12 | Dominio privado con HTTPS, modelo de rutas y eventos, preservación del historial y seguimiento individual. |
| 13–16 | Desbloqueo en el MVP, ampliación gradual a todos los grados y criterios de aceptación y decisiones actualizados. |

---

## 18. Fuentes y referencias

### Referencia visual

- [Refero Styles](https://styles.refero.design/) — biblioteca de referencias visuales y sistemas de diseño exportables como `DESIGN.md`.

### Currículo colombiano

- [Colombia Aprende — Derechos Básicos de Aprendizaje (DBA)](https://www.colombiaaprende.edu.co/contenidos/coleccion/derechos-basicos-de-aprendizaje) — orientaciones de aprendizajes esenciales por grado y área.
- [DBA de Lenguaje](https://www.colombiaaprende.edu.co/recurso-coleccion/derechos-basicos-de-aprendizaje-dba-lenguaje).
- [DBA de Matemáticas](https://colombiaaprende.edu.co/recurso-coleccion/derechos-basicos-de-aprendizaje-matematicas).
- [DBA de Ciencias Naturales](https://colombiaaprende.edu.co/recurso-coleccion/derechos-basicos-de-aprendizaje-dba-ciencias-naturales).
- [DBA de Ciencias Sociales](https://www.colombiaaprende.edu.co/recurso-coleccion/derechos-basicos-de-aprendizaje-dba-ciencias-sociales).
- [DBA de Transición](https://www.colombiaaprende.edu.co/recurso-coleccion/derechos-basicos-de-aprendizaje-transicion).
- [DBA de Inglés para transición y primaria](https://www.colombiaaprende.edu.co/recurso-coleccion/derechos-basicos-de-aprendizaje-dba-ingles-primaria).
- [MEN — Estándares Básicos de Competencias](https://www.mineducacion.gov.co/portal/Preescolar-basica-y-media/Referentes-de-calidad/340021:Estandares-Basicos-de-Competencias) — expectativas organizadas por grupos de grados; incluye referencia a inglés.
- [Ministerio de Educación Nacional — Lineamientos curriculares](https://www.mineducacion.gov.co/1780/w3-article-339975.html).

Documentos oficiales examinados para las tablas y páginas de esta versión:

- [DBA Matemáticas v.2, PDF](https://www.colombiaaprende.edu.co/sites/default/files/files_public/2026-06/dba_matematicas-min.pdf).
- [DBA Lenguaje v.2, PDF](https://www.colombiaaprende.edu.co/sites/default/files/files_public/2026-05/dba_lenguaje-min.pdf).
- [DBA Ciencias Naturales v.1, PDF](https://www.colombiaaprende.edu.co/sites/default/files/files_public/2026-05/dba_c.naturales-min.pdf).
- [DBA Ciencias Sociales v.1, PDF](https://www.colombiaaprende.edu.co/sites/default/files/files_public/2026-05/dba_c.sociales-v2_0.pdf).
- [DBA Transición v.1, PDF](https://colombiaaprende.edu.co/sites/default/files/files_public/2026-06/dba_transicion-min_0.pdf).
- [DBA Inglés de transición a 5.º, PDF](https://www.colombiaaprende.edu.co/sites/default/files/files_public/2026-06/dba-transicion-y-primaria_ingles-min.pdf).

### Apoyos educativos y accesibilidad

- [Autism Speaks — Visual Supports](https://docs.autismspeaks.org/evidence-based-practices/visual-supports) — agendas visuales, apoyos para transiciones, secuencias y opciones.
- [Texas SPED Support — Mini Schedule](https://spedsupport.tea.texas.gov/resource-library/mini-schedule) — división de rutinas y actividades en pasos manejables.
- [Ontario — Effective Educational Practices for Students with Autism Spectrum Disorders](https://files.ontario.ca/edu-effective-practices-autism-2007-en-2022-01-28.pdf) — rutinas, apoyos visuales e instrucciones por pasos.
- [W3C — Web Content Accessibility Guidelines (WCAG)](https://www.w3.org/WAI/standards-guidelines/wcag/) — referencia general para contraste, interacción y accesibilidad web.

---

## Recomendación final

Construir primero **perfiles + asignación de grados + ruta incremental e historial + Mi día + actividades + panel adulto**, en `educacion.cortexdev.win` bajo acceso privado. Registrar los cinco libros y preparar una ruta de tercero con al menos una semana de contenido revisado. Probarla con el niño y ampliar gradualmente a los demás grados, sin confundir el mapa propuesto con un currículo completo ya validado.
