from dbconnection import Database


class Dbtransactions:

    def insertCustomer(self,firstname,lastname,email,phno,gender,dob,address):

        con = Database().dbconnection()
        db = con.cursor()

        query = """
        INSERT INTO comp(firstname,lastname,email,phno,gender,dob,address)
        VALUES(%s,%s,%s,%s,%s,%s,%s)
        """

        db.execute(query,(firstname,lastname,email,phno,gender,dob,address))

        cid = db.lastrowid

        con.commit()
        con.close()

        return cid


    def validateAccount(self,email,pin):

        con = Database().dbconnection()
        db = con.cursor()

        query = """
        SELECT accounts.cid
        FROM accounts
        JOIN comp ON accounts.cid = comp.id
        WHERE comp.email=%s AND accounts.pin=%s
        """

        db.execute(query,(email,pin))

        rs = db.fetchall()

        con.close()

        if rs:
            return rs[0][0]
        else:
            return 0


    def insertAccount(self,accountnumber,accpin,amount,cid):

        con = Database().dbconnection()
        db = con.cursor()

        query = """
        INSERT INTO accounts(acc_no,pin,amount,cid)
        VALUES(%s,%s,%s,%s)
        """

        db.execute(query,(accountnumber,accpin,amount,cid))

        con.commit()
        con.close()


    def checkAcc(self,accountnumber):

        con = Database().dbconnection()
        db = con.cursor()

        db.execute("SELECT * FROM accounts WHERE acc_no=%s",(accountnumber,))

        rs = db.fetchall()

        con.close()

        if rs:
            return 1
        else:
            return 0


    def getCustomer(self,cid):

        con = Database().dbconnection()
        db = con.cursor()

        db.execute(
        "SELECT id,firstname,lastname,email,phno,gender,dob,address FROM comp WHERE id=%s",
        (cid,)
        )

        rs = db.fetchall()

        con.close()

        return rs


    # DEPOSIT FUNCTION
    def depositamount(self,cid,amount):

        con = Database().dbconnection()
        db = con.cursor()

        # update balance
        db.execute(
        "UPDATE accounts SET amount = amount + %s WHERE cid=%s",
        (amount,cid)
        )

        # insert transaction record
        db.execute(
        "INSERT INTO transactions(cid,type,amount,date) VALUES(%s,'DEPOSIT',%s,NOW())",
        (cid,amount)
        )

        con.commit()
        con.close()


    # WITHDRAW FUNCTION
    def withdrawamount(self,cid,amount):

        con = Database().dbconnection()
        db = con.cursor()

        db.execute("SELECT amount FROM accounts WHERE cid=%s",(cid,))
        rs = db.fetchone()

        if rs and rs[0] >= int(amount):

            # deduct balance
            db.execute(
            "UPDATE accounts SET amount = amount - %s WHERE cid=%s",
            (amount,cid)
            )

            # insert transaction record
            db.execute(
            "INSERT INTO transactions(cid,type,amount,date) VALUES(%s,'WITHDRAW',%s,NOW())",
            (cid,amount)
            )

            con.commit()
            con.close()

            return 1

        else:
            con.close()
            return 0


    # DELETE PROFILE
    def deleteprofile(self,cid):

        con = Database().dbconnection()
        db = con.cursor()

        db.execute("DELETE FROM accounts WHERE cid=%s",(cid,))
        db.execute("DELETE FROM comp WHERE id=%s",(cid,))

        con.commit()
        con.close()


    # GET TRANSACTION HISTORY
    def getTransactions(self,cid):

        con = Database().dbconnection()
        db = con.cursor()

        db.execute(
        "SELECT type,amount,date FROM transactions WHERE cid=%s",
        (cid,)
        )

        rs = db.fetchall()

        con.close()

        return rs
    def getCustomerById(self,cid):
        con = Database().dbconnection()
        db = con.cursor()
        db.execute(
    "SELECT id,firstname,lastname,email,phno,gender,dob,address FROM comp WHERE id=%s",(cid,)
    )
        rs = db.fetchone()

        con.close()

        
        return rs
    def updateCustomer(self,cid,email,phno,gender,dob,address):
        con = Database().dbconnection()
        db = con.cursor()

        db.execute("""
    UPDATE comp
    SET 
        email=%s,
        phno=%s,
        gender=%s,
        dob=%s,
        address=%s
    WHERE id=%s
    """,(email,phno,gender,dob,address,cid))

        con.commit()
        con.close()
        
    def getbalance(self,cid):

        con = Database().dbconnection()
        db = con.cursor()

        db.execute(
        "SELECT amount from accounts where cid=%s",
        (cid,)
        )

        rs = db.fetchone()
        con.close()
        return rs[0] if rs else 0
    def checkemail(self,email):
        con = Database().dbconnection()
        db = con.cursor()

        db.execute("SELECT email FROM comp WHERE email=%s",(email,))
        rs = db.fetchone()

        con.close()

        if rs:
            return "Exists"
        else:
            return "Not Exists"
    def checkphno(self,phno):

        con = Database().dbconnection()
        db = con.cursor()

        db.execute("SELECT phno FROM comp WHERE phno=%s",(phno,))
        rs = db.fetchone()

        con.close()

        if rs:
            return "Exists"
        else:
            return "Not Exists"