const correctPhrase = "Hermes"; // Changez cette phrase selon vos besoins

function promptPhrase() {
    const phrase = prompt("Entrez la phrase secrète pour accéder à cette page:");
    if (phrase === correctPhrase) {
        document.body.style.display = "flex"; // garde la mise en page sidebar + main côte à côte
    } else {
        alert("Phrase incorrecte. Accès refusé.");
        window.location.href = "index.html"; // Rediriger vers la page d'accueil si incorrect
    }
}

window.onload = promptPhrase;


//Générateur passphrase
const words = [
"dragon","soleil","montagne","voiture","nuage",
"ordinateur","rivière","clavier","livre","robot",
"fusée","océan","forêt","étoile","planète",
"galaxie","tempête","café","musique","lumière"
]

function generate(){

let nb = document.getElementById("wordSlider").value
let uppercase = document.getElementById("uppercase").checked
let numbers = document.getElementById("numbers").checked
let sep = document.getElementById("separator").value

let pass = []

for(let i=0;i<nb;i++){

let word = words[Math.floor(Math.random()*words.length)]

if(uppercase){
word = word.charAt(0).toUpperCase()+word.slice(1)
}

if(numbers){
word += Math.floor(Math.random()*9)
}

pass.push(word)

}

let final = pass.join(sep)

document.getElementById("result").innerHTML =
final + '<button class="copy" onclick="copyPass()">Copier</button>'

updateSecurity(nb)

}

function copyPass(){

let text = document.getElementById("result").innerText
navigator.clipboard.writeText(text)

}

function updateSecurity(words){

let level = document.getElementById("level")
let time = document.getElementById("time")

if(words <5){
level.innerText="Faible"
time.innerText="quelques minutes"
}
else if(words <8){
level.innerText="Moyen"
time.innerText="quelques années"
}
else{
level.innerText="Fort"
time.innerText="des milliers d'années"
}

}

document.getElementById("wordSlider").addEventListener("input",function(){

document.getElementById("wordsLabel").innerText =
this.value + " mots"

generate()

})

generate()