// Generated from grammars/UniDB.g4 by ANTLR 4.13.1
import org.antlr.v4.runtime.tree.ParseTreeVisitor;

/**
 * This interface defines a complete generic visitor for a parse tree produced
 * by {@link UniDBParser}.
 *
 * @param <T> The return type of the visit operation. Use {@link Void} for
 * operations with no return type.
 */
public interface UniDBVisitor<T> extends ParseTreeVisitor<T> {
	/**
	 * Visit a parse tree produced by {@link UniDBParser#program}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitProgram(UniDBParser.ProgramContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#stmt}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitStmt(UniDBParser.StmtContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#selectStmt}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitSelectStmt(UniDBParser.SelectStmtContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#selectList}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitSelectList(UniDBParser.SelectListContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#orderList}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitOrderList(UniDBParser.OrderListContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#orderItem}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitOrderItem(UniDBParser.OrderItemContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#insertStmt}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitInsertStmt(UniDBParser.InsertStmtContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#updateStmt}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitUpdateStmt(UniDBParser.UpdateStmtContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#assign}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitAssign(UniDBParser.AssignContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#deleteStmt}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitDeleteStmt(UniDBParser.DeleteStmtContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#createTable}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitCreateTable(UniDBParser.CreateTableContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#columnDef}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitColumnDef(UniDBParser.ColumnDefContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#typeSpec}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitTypeSpec(UniDBParser.TypeSpecContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#dropTable}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitDropTable(UniDBParser.DropTableContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#createIndex}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitCreateIndex(UniDBParser.CreateIndexContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#dropIndex}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitDropIndex(UniDBParser.DropIndexContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#expr}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitExpr(UniDBParser.ExprContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#binOp}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitBinOp(UniDBParser.BinOpContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#booleanExpr}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitBooleanExpr(UniDBParser.BooleanExprContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#cmpOp}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitCmpOp(UniDBParser.CmpOpContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#tableName}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitTableName(UniDBParser.TableNameContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#columnName}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitColumnName(UniDBParser.ColumnNameContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#indexName}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitIndexName(UniDBParser.IndexNameContext ctx);
	/**
	 * Visit a parse tree produced by {@link UniDBParser#literal}.
	 * @param ctx the parse tree
	 * @return the visitor result
	 */
	T visitLiteral(UniDBParser.LiteralContext ctx);
}