import pymysql

def conectar ():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='programa'
    )

def inserir ():
    con = conectar ()
    cur = con.cursor ()
    nome_item = input ("Nome do Produto: ")
    status = input("Status: ")
    nome_cliente = input("Nome do Cliente: ")
    cur.execute("INSERT INTO reservas (nome_item, status, nome_cliente) VALUES (%s,%s,%s)", (nome_item, status, nome_cliente))
    con.commit ()
    con.close()

def listar ():
    con = conectar ()
    cur = con.cursor()
    cur.execute("SELECT * FROM reservas")
    for p in cur.fetchall():
        print (p)
    con.close()

def reservar():
    con = conectar()
    cur = con.cursor()
    id = input("ID do produto: ")
    nome_cliente = input ("Digite o nome do cliente: ")
    cur.execute("SELECT status FROM reservas WHERE id=%s", (id,))
    status = cur.fetchone()
    if status and status [0] == 'Disponível':
        cur.execute("UPDATE reservas SET status = %s, nome_cliente = %s WHERE id=%s",('Reservado', nome_cliente,id))
        con.commit()
        print("Item Reservado")
    else:
        print ("Item Indisponível")
        con.close()
    
def cancelar():
    con = conectar()
    cur = con.cursor()
    id = input("Cancelar reserva do ID: ")
    if status and status [0] == 'Reservado':
        cur.execute("UPDATE reservas SET status = %s, nome_cliente = %s WHERE id=%s",('Disponível',"",id))
        con.commit()
        print("Reserva Cancelada")
    else:
        print ("Item não possui Reserva")
        con.close()
    

def menu ():
    while True:
        print ('1 - Listar Recursos')
        print ('2 - Reservar Recurso')
        print ('3 - Cancelar Reserva')
        print ('4 - Inserir Produto')
        print ('5 - Sair')

        opcao = input ("Escolha: ")

        if opcao == "1":
            listar ()
        elif opcao == "2":
            reservar ()
        elif opcao == "3":
            cancelar ()
        elif opcao == "4":
            inserir ()
        elif opcao == "5":
            break


menu ()