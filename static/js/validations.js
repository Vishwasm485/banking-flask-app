function validatefname(){
    var fname = document.getElementById('firstname').value;

    if(!/^[a-zA-Z]*$/.test(fname)){
        alert("First name should contain only alphabets");
        document.getElementById('firstname').value = fname.slice(0,-1);
    }
}

function validatelname(){
    var lname = document.getElementById('lastname').value;

    if(!/^[a-zA-Z]*$/.test(lname)){
        alert("Last name should contain only alphabets");
        document.getElementById('lastname').value = lname.slice(0,-1);
    }
}

let alerted = false;

function validatephno(){
    var phno = document.getElementById('phno').value;

    phno = phno.replace(/[^0-9]/g,'');

    if(phno.length > 10){
        if(!alerted){
            alert("Phone number should not exceed 10 digits");
            alerted = true;
        }
        phno = phno.slice(0,10);
    } else {
        alerted = false;
    }

    document.getElementById('phno').value = phno;

    if(phno.length == 10){
        if(!/^[6-9]/.test(phno)){
            alert("Phone number must start with 6-9");
            document.getElementById('phno').value = '';
            document.getElementById('phno').focus();
        }
    }
}

function validateemail(){
    var email = document.getElementById('email').value;

    var pattern = /^[^ ]+@[^ ]+\.[a-z]{2,3}$/;

    if(!pattern.test(email)){
        alert("Enter valid email");
        document.getElementById('email').focus();
        return false;
    }
    return true;
}

function validatepin(){
    var pin = document.getElementById('pass').value;

    if(!/^[0-9]{4}$/.test(pin)){
        alert("PIN must be exactly 4 digits");
        document.getElementById('pass').value = '';
        document.getElementById('pass').focus();
        return false;
    }
    return true;
}

function validatedob(){
    var dob = document.getElementById('dob').value;

    if(dob == ""){
        alert("Please select DOB");
        return false;
    }

    return true;
}

function validateform(){

    if(!validateemail()){
        return false;
    }

    if(!validatepin()){
        return false;
    }

    if(!validatedob()){
        return false;
    }

    var phno = document.getElementById('phno').value;

    if(phno.length != 10){
        alert("Phone number must be 10 digits");
        return false;
    }

    return true;
}


function validatedelete(){
    //return confirm("Are sure to delete profile ?");
    var res=prompt("Type delete to delete your account")
    if(res=="delete"){
        return true;
    }else{
        return false;
    }
}

function getbalance(){

    fetch('/getbalance')
    .then(response => response.json())
    .then(data => {
        document.getElementById('balance').innerHTML =
        "Your balance is: ₹ " + data.balance;
    })
    .catch(error => {
        console.log("Error:", error);
    });

}


function validateemail(){
    var email = document.getElementById("email").value;

    fetch(`/checkemail?email=${email}`)
    .then(response => response.json())
    .then(data => {
        if(data.msg == "Exists"){
            document.getElementById("emailmsg").innerHTML = "Email already exists";
            document.getElementById("email").value = "";
            document.getElementById("email").focus();
        } else {
            document.getElementById("emailmsg").innerHTML = "";
        }
    });
}

function checkphno(){

    var phno = document.getElementById("phno").value;

    fetch(`/checkphno?phno=${phno}`)
    .then(response => response.json())
    .then(data => {

        if(data.msg == "Exists"){
            document.getElementById("phmsg").innerHTML = "Phone number already exists";
            document.getElementById("phno").value = "";
            document.getElementById("phno").focus();
        } else {
            document.getElementById("phmsg").innerHTML = "";
        }

    });
}