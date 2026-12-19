import duckdb
print("Hello from inside the container!")
print(duckdb.sql("SELECT 42 AS answer").fetchall())
