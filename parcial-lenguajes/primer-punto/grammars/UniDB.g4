grammar UniDB;

// ======= Parser rules =======

program
  : stmt* EOF
  ;

// Un statement por línea (termina en ';')
stmt
  : selectStmt ';'
  | insertStmt ';'
  | updateStmt ';'
  | deleteStmt ';'
  | createTable ';'
  | dropTable ';'
  | createIndex ';'
  | dropIndex ';'
  ;

// -------- SELECT (R) --------
selectStmt
  : SELECT selectList FROM tableName (WHERE booleanExpr)? (ORDER BY orderList)? (LIMIT INTLIT)?
  ;

selectList
  : STAR
  | expr (',' expr)*
  ;

orderList
  : orderItem (',' orderItem)*
  ;

orderItem
  : columnName (ASC | DESC)?
  ;

// -------- INSERT (C) --------
insertStmt
  : INSERT INTO tableName '(' columnName (',' columnName)* ')' VALUES '(' literal (',' literal)* ')'
  ;

// -------- UPDATE (U) --------
updateStmt
  : UPDATE tableName SET assign (',' assign)* (WHERE booleanExpr)?
  ;
assign
  : columnName '=' expr
  ;

// -------- DELETE (D) --------
deleteStmt
  : DELETE FROM tableName (WHERE booleanExpr)?
  ;

// -------- DDL (Create/Drop) --------
createTable
  : CREATE TABLE tableName '(' columnDef (',' columnDef)* ')'
  ;

columnDef
  : columnName typeSpec (NOT NULLKW)? (PRIMARY KEY)?
  ;

typeSpec
  : INT
  | TEXT
  ;

dropTable
  : DROP TABLE tableName
  ;

createIndex
  : CREATE INDEX indexName ON tableName '(' columnName ')'
  ;

dropIndex
  : DROP INDEX indexName
  ;

// -------- Expresiones --------
expr
  : literal
  | columnName
  | '(' expr ')'
  | expr binOp expr
  ;

binOp
  : '+' | '-' | '*' | '/' 
  ;

// Booleanas: AND/OR, comparadores
booleanExpr
  : booleanExpr OR booleanExpr
  | booleanExpr AND booleanExpr
  | NOT booleanExpr
  | '(' booleanExpr ')'
  | expr cmpOp expr
  ;

cmpOp
  : '=' | '<>' | '<' | '>' | '<=' | '>='
  ;

// -------- Nombres y literales --------
tableName  : ID ;
columnName : ID ;
indexName  : ID ;

literal
  : INTLIT
  | STRING
  ;

// ======= Lexer rules =======

// Palabras clave
SELECT: 'SELECT';
INSERT: 'INSERT';
INTO:   'INTO';
VALUES: 'VALUES';
UPDATE: 'UPDATE';
SET:    'SET';
DELETE: 'DELETE';
FROM:   'FROM';
WHERE:  'WHERE';
ORDER:  'ORDER';
BY:     'BY';
ASC:    'ASC';
DESC:   'DESC';
LIMIT:  'LIMIT';
CREATE: 'CREATE';
DROP:   'DROP';
TABLE:  'TABLE';
INDEX:  'INDEX';
ON:     'ON';
PRIMARY:'PRIMARY';
KEY:    'KEY';
NOT:    'NOT';
NULLKW: 'NULL';
INT:    'INT';
TEXT:   'TEXT';
AND:    'AND';
OR:     'OR';

STAR:   '*';

// Identificadores y literales
ID:     [A-Za-z_][A-Za-z0-9_]*;
INTLIT: [0-9]+;
STRING: '\'' ( ~['\\] | '\\' . )* '\'' ;

// Símbolos
WS: [ \t\r\n]+ -> skip;
LINE_COMMENT: '--' ~[\r\n]* -> skip;
BLOCK_COMMENT: '/*' .*? '*/' -> skip;
