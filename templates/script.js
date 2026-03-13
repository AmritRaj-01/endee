async function search(){

let query = document.getElementById("query").value;

let response = await fetch("/search", {
method: "POST",
headers: {
"Content-Type": "application/json"
},
body: JSON.stringify({query})
})

let data = await response.json()

document.getElementById("results").innerHTML =
JSON.stringify(data.results)
}