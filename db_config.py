import mysql.connector

# function for database connection
def get_database_connection():
    connection = mysql.connector.connect(
        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "4J9Cc9LjRfDMTba.root",
        password = "IELPQOPEt26QSbk2",
        database = "student_task_manager",
        port = 4000
    )
    return connection