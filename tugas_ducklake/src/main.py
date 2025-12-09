import duckdb

con = duckdb.connect()

con.execute("INSTALL ducklake;")
con.execute("LOAD ducklake;")

con.execute(
    "ATTACH 'ducklake:ducklake_output/metadata.ducklake' "
    "AS kota (DATA_PATH 'ducklake_output');"
)

con.execute("""
    CREATE OR REPLACE TABLE kota.denpasar AS
    SELECT * FROM read_csv_auto('data_clean/denpasar.csv');
""")

con.execute("""
    CREATE OR REPLACE TABLE kota.medan AS
    SELECT * FROM read_csv_auto('data_clean/medan.csv');
""")

con.execute("""
    CREATE OR REPLACE TABLE kota.padang AS
    SELECT * FROM read_csv_auto('data_clean/padang.csv');
""")


# ini buat ngetest udah bener atau belum data csv nya
print("\nDenpasar (5 baris):")
print(con.execute("SELECT * FROM kota.denpasar LIMIT 5").fetchdf())

print("\nMedan (5 baris):")
print(con.execute("SELECT * FROM kota.medan LIMIT 5").fetchdf())

print("\nPadang (5 baris):")
print(con.execute("SELECT * FROM kota.padang LIMIT 5").fetchdf())

con.close()