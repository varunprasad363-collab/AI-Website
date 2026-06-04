// LOAD PROFILE INFO
async function loadProfile(){

const response = await fetch("/profile")

const data = await response.json()

if(data.username){

document.getElementById("current_username").innerText=data.username

}

}


// UPDATE USERNAME
async function changeUsername(){

const username = document.getElementById("new_username").value

const response = await fetch("/change_username",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

username:username

})

})

const data = await response.json()

alert(data.message)

loadProfile()

}


// UPDATE PASSWORD
async function changePassword(){

const password = document.getElementById("new_password").value

const response = await fetch("/change_password",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

password:password

})

})

const data = await response.json()

alert(data.message)

}


// LOAD PROFILE WHEN PAGE OPENS
window.onload=loadProfile