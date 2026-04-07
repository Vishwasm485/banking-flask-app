from flask import Flask, render_template, request, redirect, url_for, flash, session,jsonify
import random
from dbtransaction import Dbtransactions
from functools import wraps

app = Flask(__name__)
app.secret_key = "bank_secret_key"

def login_required(f):
    @wraps(f)
    def wrapper(*args,**kwargs):
        if 'cid' not in session:
            return redirect(url_for('loginpage'))
        return f(*args,**kwargs)
    return wrapper

@app.route('/')
def indexpage():
    return render_template("index.html")


@app.route('/createnewaccpage')
def createaccount():
    return render_template("createnewaccpage.html")


@app.route('/loginpage', methods=['GET','POST'])
def loginpage():

    if request.method == "POST":

        email = request.form['email']
        pin = request.form['pin']

        cid = Dbtransactions().validateAccount(email,pin)

        if cid > 0:

            session['cid'] = cid

            return redirect(url_for('dashboard'))

        else:
            flash("Invalid Credentials")
            return redirect(url_for('loginpage'))

    return render_template("loginpage.html")

@app.route('/dashboard')
def dashboard():

    if 'cid' not in session:
        return redirect(url_for('loginpage'))

    return render_template("dashboard.html")


@app.route('/myprofile')
@login_required
def myprofile():

    if 'cid' not in session:
        return redirect(url_for('loginpage'))

    cid = session['cid']

    customer = Dbtransactions().getCustomer(cid)

    return render_template("myprofile.html", customer=customer)


@app.route('/logout')
def logout():

    session.clear()

    return redirect(url_for('loginpage'))

@app.route('/depositpage')
@login_required
def depositpage():
    return render_template("depositpage.html")

@app.route('/createnewaccount', methods=["POST"])
def createnewaccount():

    firstname = request.form['firstname']
    lastname = request.form['lastname']
    email = request.form['email']
    phno = request.form['phno']
    gender = request.form['gender']
    dob = request.form['dob']
    accpin = request.form['accpin']
    amount = request.form['amount']
    address = request.form['address']

    cid = Dbtransactions().insertCustomer(
        firstname,lastname,email,phno,gender,dob,address
    )

    accountnumber = str(random.randint(10000,99999))

    res = Dbtransactions().checkAcc(accountnumber)

    if res == 1:
        accountnumber = str(int(accountnumber)+1)

    Dbtransactions().insertAccount(accountnumber,accpin,amount,cid)

    flash("Account created successfully. Account No: "+accountnumber)

    return redirect(url_for('loginpage'))

@app.route('/deposit',methods=["POST","GET"])
@login_required
def deposit():
    if request.method=="POST":
        amount=request.form['amount']
        cid=session['cid']
        Dbtransactions().depositamount(cid,amount)
        msg="Deposit success!"
        flash(msg)
        return redirect(url_for('depositpage'))

@app.route('/deleteprofile/<int:cid>')
@login_required
def deleteprofile(cid):
    Dbtransactions().deleteprofile(cid)
    session.clear()
    msg="Account deleted!"

    flash(msg)
    return redirect(url_for('loginpage'))
@app.route('/withdrawpage')
@login_required
def withdrawpage():

    if 'cid' not in session:
        return redirect(url_for('loginpage'))

    return render_template("withdrawpage.html")


@app.route('/withdraw', methods=["POST","GET"])
@login_required
def withdraw():

    if request.method == "POST":

        amount = request.form['amount']
        cid = session['cid']

        status = Dbtransactions().withdrawamount(cid, amount)

        if status == 1:
            flash("Withdrawal Successful")
        else:
            flash("Insufficient Balance")

        return redirect(url_for('withdrawpage'))
    
@app.route('/transactionhistory')
@login_required
def transactionhistory():

    if 'cid' not in session:
        return redirect(url_for('loginpage'))

    cid = session['cid']

    transactions = Dbtransactions().getTransactions(cid)

    return render_template("transactionhistory.html", transactions=transactions)

@app.route('/editprofile/<int:cid>')
@login_required
def editprofile(cid):

    customer = Dbtransactions().getCustomerById(cid)

    return render_template("editprofile.html", customer=customer)

@app.route('/updateprofile',methods=["POST"])
@login_required
def updateprofile():

    cid = request.form['cid']
    email = request.form['email']
    phno = request.form['phno']
    gender = request.form['gender']
    dob = request.form['dob']
    address = request.form['address']

    Dbtransactions().updateCustomer(
        cid,email,phno,gender,dob,address
    )
    flash("Profile Updated Successfully")

    return redirect(url_for('myprofile'))

@app.route('/getbalance')
@login_required
def getbalance():
    cid=session['cid']
    bal=Dbtransactions().getbalance(cid)
    return jsonify({"balance":bal})

@app.route('/checkemail')
def checkemail():
    email = request.args.get('email')
    res = Dbtransactions().checkemail(email)
    return jsonify({"msg": res})

@app.route('/checkphno')
def checkphno():
    phno = request.args.get('phno')
    res = Dbtransactions().checkphno(phno)

    return jsonify({"msg": res})

if __name__ == "__main__":
    app.run(debug=True)
    