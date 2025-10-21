🧠 Parcial 2 – Lenguajes de Programación

Universidad Sergio Arboleda – 2025_2 B

Este repositorio contiene los cinco puntos del parcial.
Cada punto implementa una etapa del análisis sintáctico con distintas técnicas: ANTLR, LL(1), CYK y parsing descendente recursivo.

📁 Estructura general
parcial-lenguajes/
├── primer-punto/         # Gramática CRUD y pruebas con ANTLR  # Makefile + compilación y test automáticos
(Primer y segundo punto estas juntos)
├── tercer-punto/         # LL(1) + parser ascendente con pila
├── cuarto-punto/         # Parser CYK vs Predictivo (benchmark)
└── quinto-punto/         # Emparejamiento descendente recursivo

🧩 1️⃣ Primer Punto – Gramática CRUD (ANTLR)

Objetivo: Diseñar un lenguaje tipo SQL con operaciones CRUD y validar sintaxis.

Comandos principales:

# Generar código ANTLR
java -jar toolchains/antlr/antlr-4.13.1-complete.jar -Dlanguage=Java -visitor -o build grammars/UniDB.g4

# Compilar
javac -cp toolchains/antlr/antlr-4.13.1-complete.jar -d build/classes src/Main.java $(find build -name "*.java")

# Probar ejemplos válidos e inválidos
java -cp build/classes:toolchains/antlr/antlr-4.13.1-complete.jar Main examples/crud/select_ok.sql
./scripts/test_crud.sh


✅ Resultado esperado:
Todos los archivos *_ok.sql se aceptan y bad.sql se rechaza correctamente.

⚙️ 2️⃣ Segundo Punto – Implementación en ANTLR + Makefile

Objetivo: Automatizar la generación, compilación y ejecución.

Comandos:

make build      # Genera y compila todo
make run FILE=examples/crud/select_ok.sql
make test       # Ejecuta los tests automáticos CRUD


✅ Resultado esperado:
Todas las pruebas CRUD pasan y el parser ANTLR funciona correctamente.

🧮 3️⃣ Tercer Punto – LL(1) y Parser Ascendente (Python)

Objetivo:
Transformar la gramática aritmética para que sea LL(1), calcular FIRST/FOLLOW/PREDICT y validar con un parser ascendente basado en pila.

Gramática usada:

E  → T E'
E' → + T E' | ε
T  → F T'
T' → * F T' | ε
F  → ( E ) | id


Comandos:

python -m src.main --show-transform   # Ver gramática original y transformada
python -m src.main --sets             # FIRST y FOLLOW
python -m src.main --predict          # PREDICT por producción
python -m src.main --ll1              # Tabla LL(1)
python -m src.main --file examples/inputs.txt


✅ Resultado esperado:

id+id*id        -> ACCEPT
(id+id)*id      -> ACCEPT
id+id+          -> REJECT

🧠 4️⃣ Cuarto Punto – Parser CYK + Comparación con Predictivo

Objetivo:
Implementar el algoritmo CYK (O(n³)), compararlo con el parser predictivo LL(1) y medir rendimiento con diferentes tamaños de entrada.

Comandos:

python -m src.main --cyk "id+id*id"          # Verifica con CYK
python -m src.main --predict "id+id*id"      # Verifica con predictivo
python -m src.main --bench --trials 10 --repeat 1000


✅ Resultado esperado:

CYK: ACCEPT
PREDICT: ACCEPT

# Comparación de tiempos
size,trials,parser,avg_s,std_s
1,10,CYK,0.0089,0.0024
1,10,PREDICT,0.0014,0.0002
...

🧩 5️⃣ Quinto Punto – Emparejamiento Descendente Recursivo

Objetivo:
Diseñar el algoritmo de emparejamiento (match()) basado en PREDICT y probar expresiones válidas.

Comandos:

python -m src.main --show         # Ver gramática + FIRST/FOLLOW
python -m src.main --predict      # Ver PREDICT corregido
python -m src.main --parse "id+id*id"
python -m src.main --parse "(id+id)*id"
python -m src.main --parse "id+id+"


✅ Resultado esperado:

"id+id*id"      -> ACCEPT
"(id+id)*id"    -> ACCEPT
"id+id+"        -> REJECT
