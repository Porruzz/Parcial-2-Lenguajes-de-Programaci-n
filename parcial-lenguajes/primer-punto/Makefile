JAR=toolchains/antlr/antlr-4.13.1-complete.jar
GEN_DIR=build
CLASSES=build/classes

ANTLR=java -jar $(JAR)
JAVAC=javac -cp $(JAR) -d $(CLASSES)
JAVA=java -cp $(CLASSES):$(JAR)

GRAMMAR=grammars/UniDB.g4
RUNNER=$(JAVA) Main

.PHONY: all antlr build run test clean deepclean

all: build

antlr:
	@mkdir -p $(GEN_DIR)
	$(ANTLR) -Dlanguage=Java -visitor -o $(GEN_DIR) $(GRAMMAR)

build: antlr
	@mkdir -p $(CLASSES)
	$(JAVAC) src/Main.java $(shell find $(GEN_DIR) -name "*.java")

run:
	@if [ -z "$(FILE)" ]; then \
	  echo "Uso: make run FILE=examples/crud/select_ok.sql"; exit 2; \
	fi
	$(RUNNER) $(FILE)

test:
	@chmod +x scripts/test_crud.sh
	@export RUNNER='$(RUNNER)'; ./scripts/test_crud.sh

clean:
	rm -rf $(CLASSES)

deepclean: clean
	rm -rf $(GEN_DIR)
