import psycopg2  # import the postgres library

# connect to the database
conn = psycopg2.connect(host='localhost',
                        dbname='temp',
                        user='postgres',
                        password='root',
                        port='5432')
# create a cursor object
# cursor object is used to interact with the database
cur = conn.cursor()

# create table with same headers as csv file
# cur.execute("CREATE TABLE IF NOT EXISTS test(**** text, **** float, **** float, **** text)")

# open the csv file using python standard file I/O
# copy file into the table just created
with open('waterbudgetapp_temperature_201805281826.csv', 'r') as f:
    next(f)  # Skip the header row.
    # f , <table     name>, Comma-Seperated
    cur.copy_from(f, 'waterbudgetapp_temperature', sep=',', null='')

    # Commit Changes
    conn.commit()
    # Close connection
    conn.close()

f.close()
