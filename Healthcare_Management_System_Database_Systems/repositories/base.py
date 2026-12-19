from database import db_cursor
class Repository:
    def __init__(self,table,columns,search_cols=()):
        self.table,self.columns,self.search_cols=table,columns,search_cols
    def list(self,term=""):
        cols=", ".join(self.columns)
        with db_cursor() as c:
            if term and self.search_cols:
                where=" OR ".join(f"CAST({x} AS TEXT) ILIKE %s" for x in self.search_cols)
                c.execute(f"SELECT {cols} FROM {self.table} WHERE {where} ORDER BY id DESC LIMIT 500",
                          tuple(f"%{term}%" for _ in self.search_cols))
            else: c.execute(f"SELECT {cols} FROM {self.table} ORDER BY id DESC LIMIT 500")
            return c.fetchall()
    def create(self,data):
        d={k:v for k,v in data.items() if k in self.columns and k!="id"}
        keys=list(d)
        with db_cursor() as c:
            c.execute(f"INSERT INTO {self.table} ({','.join(keys)}) VALUES ({','.join(['%s']*len(keys))}) RETURNING id",
                      tuple(d[k] for k in keys))
            return c.fetchone()["id"]
    def update(self,rid,data):
        d={k:v for k,v in data.items() if k in self.columns and k!="id"}
        with db_cursor() as c:
            c.execute(f"UPDATE {self.table} SET "+",".join(f"{k}=%s" for k in d)+" WHERE id=%s",
                      tuple(d.values())+(rid,))
            if not c.rowcount: raise ValueError("Record not found.")
    def delete(self,rid):
        with db_cursor() as c:
            c.execute(f"DELETE FROM {self.table} WHERE id=%s",(rid,))
            if not c.rowcount: raise ValueError("Record not found.")
