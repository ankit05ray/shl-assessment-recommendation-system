const resultsDiv=document.getElementById("results")
const loading=document.getElementById("loading")
const historyList=document.getElementById("history")

async function getRecommendations(){

const query=document.getElementById("query").value
const k=document.getElementById("k").value

if(query.trim()===""){
alert("Enter a job description")
return
}

loading.style.display="block"

const response=await fetch("http://127.0.0.1:8000/recommend",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
query:query,
k:parseInt(k)
})
})

const data=await response.json()

loading.style.display="none"

renderResults(data)

saveHistory(query)
}

function renderResults(data){

resultsDiv.innerHTML=""

data.forEach((item,index)=>{

const score=item.score.toFixed(3)
const percent=item.score*100

const card=document.createElement("div")
card.className="card"

card.innerHTML=`
<h3 class="typing">${item["Assessment Name"]}</h3>
<a href="${item["URL"]}" target="_blank">Open Assessment</a>

<div>Match Score: ${score}</div>

<div class="bar">
<div class="fill"></div>
</div>
`

resultsDiv.appendChild(card)

setTimeout(()=>{
card.classList.add("show")

const fill=card.querySelector(".fill")
fill.style.width=percent+"%"

},200*index)

})
}

function saveHistory(query){

let history=JSON.parse(localStorage.getItem("queries"))||[]

history.unshift(query)

if(history.length>5){
history.pop()
}

localStorage.setItem("queries",JSON.stringify(history))

renderHistory()
}

function renderHistory(){

let history=JSON.parse(localStorage.getItem("queries"))||[]

historyList.innerHTML=""

history.forEach(q=>{
const li=document.createElement("li")
li.innerText=q
historyList.appendChild(li)
})

}

document.getElementById("darkToggle").onclick=()=>{
document.body.classList.toggle("dark")
}

renderHistory()