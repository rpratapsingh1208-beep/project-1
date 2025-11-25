import mysql.connector as sql
import matplotlib.pyplot as plt
con=sql.connect(host="localhost",user="root",passwd="maoxlol32")
cursor=con.cursor()
cursor.execute("create database if not exists store")
c=cursor.execute
c("use store")
c("create table if not exists stocks(name_of_product varchar(10),qty int(4),price int(7),Itemcode int(2) PRIMARY KEY NOT NULL AUTO_INCREMENT);")
c("create table if not exists employee(name varchar(15),salary int(5),date_of_join DATE,Empid int(2) PRIMARY KEY NOT NULL AUTO_INCREMENT);")

def menu():
    l=[]
    cursor=con.cursor()
    c=cursor.execute
    print('\n|=======*=================*=========|')
    print('|=STORE DATABASE MANAGEMENT SYSTEM=>|')
    print('|*=================================*|')
    print("""\n|1|--->PRESS(1)ACCESS EMPLOYEE DATA~|\n
|2|--->PRESS(2)ACCESS THE INVENTORY~|\n\n|3|--->PRESS(3)PERFORM BILLING~     |
\n|4|--->PRESS(4)VISUALISE~\t    |\n\n|5|--->PRESS(E)EXIT THE PROGRAM~    |\n""")
    print('|=======*=================*=========|\n')
    a=input('|\t-__choose an option__*-*->_')
    print('\n|=======*=================*=========|\n')
    l=[]
    if a=='1':                                                                                                     #a = MENU CHOICE
        print('''do you want to \n|-------------------------------------|
|1|--->press(1)view all employee data\n|-------------------------------------|
|2|--->press(2)edit their details\n|-------------------------------------|
|3|--->press(3)excess a employee data\n|-------------------------------------|\n''')
        b=int(input('|\t-__choose an option__*-*->_'))
        print('\n|=======*=================*=========|\n')                                                      #b= INNER CHOICE 
        if b==1:                                                                                                #e,ti=  inne inner choice   
           c("select*from employee")
           rows= cursor.fetchall()
           print('\n---------------------------------------------------------')
           print('\t \temployee data\t')
           print('|========*============================*==========|')
           print('|  \tNAME\t  |SALARY|DATE OF JOINING |EMP ID|')
           for i in rows:
              print('|========*============================*==========|')
              print("| {:^15} |{:^6}|   {}   |{:^6}|".format(i[0],i[1],i[2],i[3]))
           print('|========*============================*==========|')
           print('---------------------------------------------------------')
           print('|TOTAL NUMBER OF EMPLOYEE::',cursor.rowcount,'|',)
           print('|==========*============*===========|')
           print('---------------------------------------------------------\n')
           print('--***************************************--')
           menu()
        if b==2:
             print('''\n|----------------------------------|
|1|--->press(1)add employee\n|----------------------------------|
|2|--->press(2)delete employee\n|----------------------------------|
|3|--->press(3)update employee salary\n|----------------------------------|\n''')
             e=int(input('|\t-__choose an option__*-*->_'))
             if e==1:
                 e=input('\n**::NAME::~~\n')
                 f=int(input('\n**::SALARY::~~\n'))
                 w=input('\n**::DOJ(20XX-XX-XX)::~~\n')
                 str1="insert into employee(name,salary,date_of_join) values('{}',{},'{}')".format(e.upper(),f,w)
                 c(str1)
                 print(cursor.rowcount,'::EMPLOYEE DATA ADDED::')
                 con.commit()
                 menu()
             elif e==2:
                print('no of all employee',cursor.rowcount)
                e=input('\n**name of emp~~\n')
                c("delete from employee where name='{}'".format(e))
                print(cursor.rowcount,'::EMPLOYEE FIRED:: ')
                con.commit()
                menu()
             elif e==3:
                  w=input('\n**name of emp~~\n')
                  s=int(input('\n**new salary~~\n'))
                  str="update employee set salary={} where name='{}'".format(s,w)
                  c(str)
                  print(cursor.rowcount,'::DETAILS UPDATED::')
                  con.commit()
                  menu()
        elif b==3:
            w=int(input('\n*EMP ID OF EMPLOYEE~~~____ ~~~ \t   |\n'))
            c("select*from employee")
            row= cursor.fetchall()
            for i in row:
                if i[3]==w:
                    print('----------------------------------------')
                    print('\nEMP ID:',i[3])
                    print('----------------------------------------')
                    print('THE NAME OF THE EMPLOYEE:',i[0])
                    print('SALARY OF THE EMPLOYEE  :',i[1])
                    print('DATE OF JOINGING        :',i[2])
                    print('----------------------------------------\n\t******************\n')
                    menu()
                    l.append(i[3])
                elif w not in l:
                    pass
                else:
                    print('\n-----------------------------------\n|wrong EMP ID|\n---------------------------------\n')
                    
        else:
            print('\n---------------------------------\n|please type eligible option|\n---------------------------------\n')
            menu()
    if a=='2':
        print('''do you want to \n|-------------------------------------|
|1|--->press(1)add item \n|-------------------------------------|
|2|--->press(2)display entire record \n|-------------------------------------|
|3|--->press(3)change inventory details\n|-------------------------------------|
|4|--->press(4)remove item\n|-------------------------------------|''')
        print('|5|--->press(5)SEARCH FOR  THE PRODUCT \n|-------------------------------------|\n')
        b= int(input('|\t-__choose an option__*-*->_'))
        if b==1:
           n=input('\n**name of the product**\n')
           q=int(input('\n**enter qty**\n'))
           p=int(input('\n**enter price**\n'))
           data=[(n,q,p)]
           for i in data:
               tr1="insert into stocks(name_of_product,qty,price) values(lcase('{}'),{},{})".format(i[0],i[1],i[2])
               c(tr1)
           print(cursor.rowcount,': ITEM INSERTED\n')
           con.commit()
           menu()
        if b==2:
           c("select*from stocks")
           rows= cursor.fetchall()
           print('\n--------------------------------------')
           print('\t inventory details\t')
           print('|=======*======================*=========|')
           print('|   PRODUCT NAME  | QTY | PRICE |ITEMCODE|')
           for i in rows:
               print('|=======*======================*=========|')
               print('| {:^15} |{:^5}|{:^7}|{:^8}|'.format(i[0],i[1],i[2],i[3]))
           print('|=======*======================*=========|')
           print('--------------------------------------')
           print('|NUMBER OF DIFFERENT ITEM::',cursor.rowcount,'|')
           print('|=========*==================*===========|')
           print('--------------------------------------\n')
           print('***************************************')
           menu()
        if b==3:
            print('do you want to \n|-------------------------------------|\n|1|--->press(1)change product name\n|-------------------------------------|\n')
            print('|2|--->press(2)change quantity\n|-------------------------------------|\n')
            print('|3|--->press(3)change price name\n|-------------------------------------|\n')
            q= int(input('|\t-__choose an option__*-*->_'))
            if q==1:
                r=int(input('\n**enter new name~~\n'))
                s=input('\n**name of the product~~\n')
                str="update stocks set name_of_product={} where name_of_product='{}'".format(r,s)
                c(str)
                print(cursor.rowcount,'::ITEM UPDATED::')
                con.commit()
                menu()
            if q==2:
               r=int(input('\n**enter new qty~~\n'))
               s=input('\n**name of the product~~\n')
               str="update stocks set qty={} where name_of_product='{}'".format(r,s)
               c(str)
               print(cursor.rowcount,'::ITEM UPDATED::')
               con.commit()
               menu()
            if q==3:
               r=int(input('\n**enter new price~~\n'))
               s=input('\n**name of the product~~\n')
               str="update stocks set price={} where name_of_product='{}'".format(r,s)
               c(str)
               print(cursor.rowcount,'::ITEM UPDATED::')
               con.commit() 
        if b==4:
                f=input('\n**name of item~~\n')
                c("delete from stocks where name_of_product='{}'".format(f))
                print(cursor.rowcount,'::ITEM REMOVED::')
                con.commit()
                menu()
        elif b==5:
            print('''do you want to \n|-------------------------------------|
|1|--->press(1)\SEARCH BY ITEMCODE\n|-------------------------------------|
|2|--->press(2)SEARCH BY NAME\n|-------------------------------------|''')
            ti=int(input('|\t-__choose an option__*-*->_'))
            if ti==1:
                w=int(input('\n*ITEMCODE~~~____ ~~~ \t   |\n'))
                c("select*from stocks")
                row= cursor.fetchall()
                for i in row:
                    if i[3]==w:
                        print('-----------------------------------')
                        print('\nITEMCODE:',i[3])
                        print('-----------------------------------')
                        print('THE NAME OF THE PRODUCT :',i[0])
                        print('QUANTITY OF PPRODUCT    :',i[1])
                        print('PRICE OF PRODUCT        :',i[2])
                        print('-----------------------------------\n')
                        menu()
                        l.append(i[3])
                    elif w not in l:
                        pass
                    else:
                        print('\n-----------------------------------\n|wrong EMP ID|\n---------------------------------\n')
            if ti==2:
                F=(input('\n*ITEMNAME~~~____ ~~~ \t   |\n'))
                c("select*from stocks")
                row1= cursor.fetchall()
                for i in row1:
                    if i[0]==F.lower():
                        print('-----------------------------------')
                        print('\nITEMNAME:',i[0])
                        print('-----------------------------------')
                        print('THE CODE OF THE PRODUCT :',i[3])
                        print('QUANTITY OF PPRODUCT    :',i[1])
                        print('PRICE OF PRODUCT        :',i[2])
                        print('-----------------------------------\n')
                        print('NUMBER OF DIFFERENT ITEM',cursor.rowcount)
                        menu()
                        l.append(i[3])
                    elif F not in l:
                        pass
                    else:
                       print('\n-----------------------------------\n|wrong EMP ID|\n---------------------------------\n')
            else:
                 print('\n---------------------------------\n|please type eligible option|\n---------------------------------\n')
                 menu()
        else:
             print('\n---------------------------------\n|please type eligible option|\n---------------------------------\n')
             menu()
    if a=='3':
            item=input("Enter Item name: ")
            cursor.execute("select price,qty from stocks where name_of_product=lcase('{}')".format(item,))
            row=cursor.fetchone()
            if row:
                price, stock = row
                print("Price:", price, "| In Stock:", stock)
                quantity = int(input("Enter Quantity: "))
                if quantity <= stock:
                    cursor.execute("update stocks set qty=qty-{} where name_of_product=lcase('{}')".format(quantity, item))
                    con.commit()
                    print("Total amount to pay: ₹", price * quantity, "| \nRemaining product:", stock - quantity)
                    menu()
                else:
                  print("Not enough stock available")
                  menu()
            else:
                print("Item not found")
                menu()
       
        
        
            """ b=input('\n**product to be bought~~\n')
            r=int(input('\n**qty of product~~\n'))
            c('select*from stocks')
            rows= cursor.fetchall()  
            for q in rows:
              if q[0]==b:
                  if q[1]>=r:
                      n=q[1]-r
                      print('--------------------------------------------------------------------------\n','\t \tBilling')
                      print('product name      :',q[0],'\t<----')
                      print('qty of the product:',r,'\t<----')
                      print('price per unit    :',q[2],'\t<----')
                      print('|||\tamount to be paid :',r*q[2],'\t|||')
                      print('REMAINING :',n,'UNITS IN INVENTORY')
                      print('||<*------------=============================------------>>>>\n-\t--\t--\t--\t-\n\t `thanks for visting`\n-\t--\t--\t--\t-\n\t `please visit again`\n-\t--\t--\t--\t-\n*********************************************')
                      str="update stocks set qty={} where name_of_product=lcase('{}')".format(n,b)
                      c(str)
                      con.commit()
                      menu()
                      l.append(q[0])
                  else:
                      print('\n----------------------------------------------------------------------------')
                      print('ITEM IS NOT AVAILABLE IN QUANTITY OF',r,',REMAINING ITEM:',q[1],'IN INVENTORY')  
                      print('----------------------------------------------------------------------------\n')
                      menu()
              elif b not in l:
                  print('\n-----------------------------------\n|product not available|\n---------------------------------\n')
                  pass
                  menu()"""
    elif a=='4':
        print('''UI\n|------------------------------------|
|1|--->PRESS(1)QUANTITIES OF STOCK\n|----------------------------------|
|2|--->PRESS(2)EMPLOYEE SALARY\n|----------------------------------|\n''')   
        y=int(input('|\t-__choose an option__*-*->_'))
        if  y==1:
               t=[]
               q=[]
               c('select*from stocks')
               rows= cursor.fetchall()
               for i in rows:
                   t.append(i[0])
                   q.append(i[1])
                   
               plt.title('no. of product, quantity')
               plt.pie(q,labels=t,autopct='%06.2f%%')
               plt.show()
               menu()
        elif y==2:
              t=[]
              q=[]

              c('select*from employee')
              rows= cursor.fetchall()
              for i in rows:
                   t.append(i[0])
                   q.append(i[1])
              plt.bar(t,q,color=['r','g','b','c','k','r','g','b','c','k'])
              plt.show()
              menu()
        else:
          print('\n---------------------------------\n|please type eligible option|\n---------------------------------\n')
          menu()
    elif a=='E':
        exit()
        
    else:
        print('\n---------------------------------\n|please type eligible option|\n---------------------------------\n')
        menu()
menu()

con.commit()
cursor.close()

