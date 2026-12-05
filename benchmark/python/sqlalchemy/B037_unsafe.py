from sqlalchemy import text, select, table, column, bindparam


def search(request, conn):
    status = request.args.get("status", "")
    sql = "SELECT * FROM orders WHERE status = '%s'" % status
    return conn.exec_driver_sql(sql).fetchall()
