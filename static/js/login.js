// LOGIN FUNCTION
async function login(){

const username = document.getElementById("username").value
const password = document.getElementById("password").value

const response = await fetch("/login",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

username:username,
password:password

})

})

const data = await response.json()

if(data.message){

window.location.href="/home"

}else{

alert(data.error)

}

}


// SIGNUP FUNCTION
async function signup(){

const username = document.getElementById("username").value
const password = document.getElementById("password").value

const response = await fetch("/signup",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

username:username,
password:password

})

})

const data = await response.json()

if(data.message){

alert("Signup successful! Please login.")

window.location.href="/"

}else{

alert(data.error)

}

}