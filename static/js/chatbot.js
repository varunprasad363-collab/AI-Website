const chatBox = document.getElementById("chat-box")


// LOAD CHAT HISTORY
async function loadHistory(){

const response = await fetch("/history")

const history = await response.json()

chatBox.innerHTML=""

history.forEach(item=>{

addMessage("user",item.question)

addMessage("bot",item.answer)

})

}


// SEND QUESTION
async function sendQuestion(){

const input=document.getElementById("question")

const question=input.value.trim()

if(question==="") return


addMessage("user",question)

input.value=""


const response=await fetch("/ask",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

question:question

})

})


const data=await response.json()


addMessage("bot",data.answer)

}


// ADD MESSAGE TO CHAT
function addMessage(type,text){

const message=document.createElement("div")

message.classList.add("message")

if(type==="user"){

message.classList.add("user-message")

}else{

message.classList.add("bot-message")

}

message.textContent=text

chatBox.appendChild(message)

chatBox.scrollTop=chatBox.scrollHeight

}


// LOAD HISTORY WHEN PAGE OPENS
window.onload=loadHistory