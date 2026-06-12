import mysql.connector

def get_database_connection():   
    
    
    connection = mysql.connector.connect(
      host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
      user="4J5KJ4TxX3BHhhq.root",
      password="UgeZkf0prL0yLAri",
      database="student_task_manager",
      port=4000
    )

    return connection