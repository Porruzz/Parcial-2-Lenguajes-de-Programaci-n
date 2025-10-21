// Generated from grammars/UniDB.g4 by ANTLR 4.13.1
import org.antlr.v4.runtime.tree.ParseTreeListener;

/**
 * This interface defines a complete listener for a parse tree produced by
 * {@link UniDBParser}.
 */
public interface UniDBListener extends ParseTreeListener {
	/**
	 * Enter a parse tree produced by {@link UniDBParser#program}.
	 * @param ctx the parse tree
	 */
	void enterProgram(UniDBParser.ProgramContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#program}.
	 * @param ctx the parse tree
	 */
	void exitProgram(UniDBParser.ProgramContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#stmt}.
	 * @param ctx the parse tree
	 */
	void enterStmt(UniDBParser.StmtContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#stmt}.
	 * @param ctx the parse tree
	 */
	void exitStmt(UniDBParser.StmtContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#selectStmt}.
	 * @param ctx the parse tree
	 */
	void enterSelectStmt(UniDBParser.SelectStmtContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#selectStmt}.
	 * @param ctx the parse tree
	 */
	void exitSelectStmt(UniDBParser.SelectStmtContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#selectList}.
	 * @param ctx the parse tree
	 */
	void enterSelectList(UniDBParser.SelectListContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#selectList}.
	 * @param ctx the parse tree
	 */
	void exitSelectList(UniDBParser.SelectListContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#orderList}.
	 * @param ctx the parse tree
	 */
	void enterOrderList(UniDBParser.OrderListContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#orderList}.
	 * @param ctx the parse tree
	 */
	void exitOrderList(UniDBParser.OrderListContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#orderItem}.
	 * @param ctx the parse tree
	 */
	void enterOrderItem(UniDBParser.OrderItemContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#orderItem}.
	 * @param ctx the parse tree
	 */
	void exitOrderItem(UniDBParser.OrderItemContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#insertStmt}.
	 * @param ctx the parse tree
	 */
	void enterInsertStmt(UniDBParser.InsertStmtContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#insertStmt}.
	 * @param ctx the parse tree
	 */
	void exitInsertStmt(UniDBParser.InsertStmtContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#updateStmt}.
	 * @param ctx the parse tree
	 */
	void enterUpdateStmt(UniDBParser.UpdateStmtContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#updateStmt}.
	 * @param ctx the parse tree
	 */
	void exitUpdateStmt(UniDBParser.UpdateStmtContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#assign}.
	 * @param ctx the parse tree
	 */
	void enterAssign(UniDBParser.AssignContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#assign}.
	 * @param ctx the parse tree
	 */
	void exitAssign(UniDBParser.AssignContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#deleteStmt}.
	 * @param ctx the parse tree
	 */
	void enterDeleteStmt(UniDBParser.DeleteStmtContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#deleteStmt}.
	 * @param ctx the parse tree
	 */
	void exitDeleteStmt(UniDBParser.DeleteStmtContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#createTable}.
	 * @param ctx the parse tree
	 */
	void enterCreateTable(UniDBParser.CreateTableContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#createTable}.
	 * @param ctx the parse tree
	 */
	void exitCreateTable(UniDBParser.CreateTableContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#columnDef}.
	 * @param ctx the parse tree
	 */
	void enterColumnDef(UniDBParser.ColumnDefContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#columnDef}.
	 * @param ctx the parse tree
	 */
	void exitColumnDef(UniDBParser.ColumnDefContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#typeSpec}.
	 * @param ctx the parse tree
	 */
	void enterTypeSpec(UniDBParser.TypeSpecContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#typeSpec}.
	 * @param ctx the parse tree
	 */
	void exitTypeSpec(UniDBParser.TypeSpecContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#dropTable}.
	 * @param ctx the parse tree
	 */
	void enterDropTable(UniDBParser.DropTableContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#dropTable}.
	 * @param ctx the parse tree
	 */
	void exitDropTable(UniDBParser.DropTableContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#createIndex}.
	 * @param ctx the parse tree
	 */
	void enterCreateIndex(UniDBParser.CreateIndexContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#createIndex}.
	 * @param ctx the parse tree
	 */
	void exitCreateIndex(UniDBParser.CreateIndexContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#dropIndex}.
	 * @param ctx the parse tree
	 */
	void enterDropIndex(UniDBParser.DropIndexContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#dropIndex}.
	 * @param ctx the parse tree
	 */
	void exitDropIndex(UniDBParser.DropIndexContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#expr}.
	 * @param ctx the parse tree
	 */
	void enterExpr(UniDBParser.ExprContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#expr}.
	 * @param ctx the parse tree
	 */
	void exitExpr(UniDBParser.ExprContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#binOp}.
	 * @param ctx the parse tree
	 */
	void enterBinOp(UniDBParser.BinOpContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#binOp}.
	 * @param ctx the parse tree
	 */
	void exitBinOp(UniDBParser.BinOpContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#booleanExpr}.
	 * @param ctx the parse tree
	 */
	void enterBooleanExpr(UniDBParser.BooleanExprContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#booleanExpr}.
	 * @param ctx the parse tree
	 */
	void exitBooleanExpr(UniDBParser.BooleanExprContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#cmpOp}.
	 * @param ctx the parse tree
	 */
	void enterCmpOp(UniDBParser.CmpOpContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#cmpOp}.
	 * @param ctx the parse tree
	 */
	void exitCmpOp(UniDBParser.CmpOpContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#tableName}.
	 * @param ctx the parse tree
	 */
	void enterTableName(UniDBParser.TableNameContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#tableName}.
	 * @param ctx the parse tree
	 */
	void exitTableName(UniDBParser.TableNameContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#columnName}.
	 * @param ctx the parse tree
	 */
	void enterColumnName(UniDBParser.ColumnNameContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#columnName}.
	 * @param ctx the parse tree
	 */
	void exitColumnName(UniDBParser.ColumnNameContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#indexName}.
	 * @param ctx the parse tree
	 */
	void enterIndexName(UniDBParser.IndexNameContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#indexName}.
	 * @param ctx the parse tree
	 */
	void exitIndexName(UniDBParser.IndexNameContext ctx);
	/**
	 * Enter a parse tree produced by {@link UniDBParser#literal}.
	 * @param ctx the parse tree
	 */
	void enterLiteral(UniDBParser.LiteralContext ctx);
	/**
	 * Exit a parse tree produced by {@link UniDBParser#literal}.
	 * @param ctx the parse tree
	 */
	void exitLiteral(UniDBParser.LiteralContext ctx);
}