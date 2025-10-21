import org.antlr.v4.runtime.*;
import org.antlr.v4.runtime.tree.*;
import java.nio.file.*;
import java.io.*;

class ThrowingErrorListener extends BaseErrorListener {
  public int errors = 0;
  @Override
  public void syntaxError(Recognizer<?, ?> recognizer, Object offendingSymbol,
                          int line, int charPositionInLine, String msg,
                          RecognitionException e) {
    errors++;
    System.err.println("line " + line + ":" + charPositionInLine + " " + msg);
  }
}

public class Main {
  public static void main(String[] args) throws Exception {
    if (args.length != 1) {
      System.err.println("Usage: java Main <file.sql>");
      System.exit(2);
    }
    String input = Files.readString(Paths.get(args[0]));
    UniDBLexer lexer = new UniDBLexer(CharStreams.fromString(input));
    ThrowingErrorListener err = new ThrowingErrorListener();
    lexer.removeErrorListeners();
    lexer.addErrorListener(err);

    CommonTokenStream tokens = new CommonTokenStream(lexer);
    UniDBParser parser = new UniDBParser(tokens);
    parser.removeErrorListeners();
    parser.addErrorListener(err);

    // regla de entrada: program
    ParseTree tree = parser.program();
    if (err.errors > 0 || parser.getNumberOfSyntaxErrors() > 0) {
      System.exit(1);                // <- hará fallar el test
    } else {
      // opcional: mostrar árbol en una línea
      System.out.println(tree.toStringTree(parser));
      System.exit(0);
    }
  }
}
