Goal: Utilize publicly available API to create a custom database, then expose to fastAPI to do comparative
analysis.

Need: Docker file (Postgres image), a database adapter (Psycopg) <- use UV to install, create a table and push data into a table, use fastAPI to connect and pull data from my created database.

Pipeline in main() that pulls cards down from the YgoProdeck API taking the info I care about into my own database from which I can make comparisons etc.
