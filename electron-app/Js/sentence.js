const correctPhrase = "Hermes"; // Changez cette phrase selon vos besoins

function checkPhrase() {
    const phrase = document.getElementById("phrase-input").value;
    if (phrase === correctPhrase) {
        document.getElementById("login-overlay").style.display = "none";
        document.querySelector(".sidebar").style.display = "block";
        document.querySelector(".main").style.display = "block";
    } else {
        alert("Phrase incorrecte. Accès refusé.");
        document.getElementById("phrase-input").value = "";
    }
}

window.onload = function() {
    document.getElementById("submit-btn").addEventListener("click", checkPhrase);
    document.getElementById("phrase-input").addEventListener("keypress", function(event) {
        if (event.key === "Enter") {
            checkPhrase();
        }
    });
};


//Générateur passphrase
const words = ["soleil","lune","etoile","montagne","rivière","nuage","orage","tempete","océan","plage","sable","forêt","arbre","feuille","racine","fleur","rose","tulipe","jardin","prairie","vallée","colline","chemin","route","voiture","train","avion","bateau","fusée","planete","galaxie","univers","cosmos","meteor","comete","dragon","phoenix","tigre","lion","panthere","loup","renard","ours","aigle","faucon","serpent","requin","dauphin","baleine","tortue","papillon","abeille","fourmi","araignee","ordinateur","clavier","souris","ecran","internet","reseau","serveur","code","logiciel","application","mobile","telephone","camera","image","video","audio","musique","guitare","piano","violon","tambour","melodie","harmonie","rythme","livre","roman","histoire","chapitre","page","lecture","bibliotheque","auteur","poeme","conte","legende","secret","mystere","ombre","lumiere","reflet","miroir","porte","fenetre","maison","villa","chateau","tour","forteresse","temple","palais","cuisine","table","chaise","canape","lampe","horloge","montre","temps","minute","seconde","heure","jour","nuit","matin","soir","demain","avenir","memoire","idee","pensée","imagination","reve","vision","esprit","energie","force","puissance","vitesse","silence","calme","vent","brise","tempete","pluie","neige","glace","flamme","feu","braise","cendre","stone","river","mountain","forest","cloud","storm","ocean","beach","sand","tree","leaf","flower","garden","valley","hill","path","road","car","train","plane","rocket","planet","galaxy","universe","cosmos","meteor","comet","dragon","phoenix","tiger","lion","wolf","fox","bear","eagle","falcon","snake","shark","whale","dolphin","turtle","butterfly","bee","ant","spider","computer","keyboard","mouse","screen","network","server","code","software","application","mobile","phone","camera","image","video","audio","music","guitar","piano","violin","drum","melody","harmony","rhythm","book","story","chapter","page","library","author","poem","legend","secret","mystery","shadow","light","mirror","door","window","house","castle","tower","fortress","temple","palace","kitchen","table","chair","sofa","lamp","clock","watch","time","minute","second","hour","day","night","morning","evening","future","memory","idea","dream","vision","mind","energy","power","speed","silence","calm","wind","breeze","rain","snow","ice","flame","fire","ember","ash","alpha","beta","gamma","delta","omega","pixel","vector","matrix","quantum","binary","crypto","secure","shield","guardian","sentinel","hunter","explorer","traveler","wanderer","builder","creator","artist","designer","inventor","engineer","scientist","teacher","student","leader","captain","pilot","sailor","warrior","knight","samurai","ninja","wizard","mage","oracle","spirit","shadow","light","ember","spark","thunder","lightning","storm","horizon","sunrise","sunset","midnight","aurora","nebula","comet","asteroid","satellite","orbit","gravity","velocity","momentum","fusion","energy","signal","cipher","token","access","secure","protect","defend","vault","lock","key","password","phrase","random","unique","strong","robust","future","digital","virtual","cloud","data","packet","stream","buffer","cache","kernel","system","process","thread","logic","switch","input","output","device","driver","module","engine","platform","network","domain","server","client","gateway","bridge","node","cluster","stack","array","object","class","method","function","script","compile","build","deploy","release","update","patch","version","control","branch","merge","commit","push","pull","fetch","clone","fork","alpha","bravo","charlie","delta","echo","foxtrot","golf","hotel","india","juliet","kilo","lima","mike","november","oscar","papa","quebec","romeo","sierra","tango","uniform","victor","whiskey","xray","yankee","zulu"]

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
    let gauge = document.querySelector(".gauge")
    let gaugeFill = document.getElementById("gauge-fill")

    let fillPercent = 0
    let color = "#22c55e"

    if(words <5){
        level.innerText = "Faible"
        level.style.background = "#ef4444"
        level.style.color = "#fff"
        time.innerText = "quelques minutes"
        fillPercent = 30
        color = "#ef4444"
    }
    else if(words <8){
        level.innerText = "Moyen"
        level.style.background = "#eab308"
        level.style.color = "#000"
        time.innerText = "quelques années"
        fillPercent = 60
        color = "#eab308"
    }
    else{
        level.innerText = "Fort"
        level.style.background = "#22c55e"
        level.style.color = "#000"
        time.innerText = "des milliers d'années"
        fillPercent = 100
        color = "#22c55e"
    }

    gaugeFill.style.background = `conic-gradient(${color} 0deg ${fillPercent * 3.6}deg, #2D3748 ${fillPercent * 3.6}deg 360deg)`
    gauge.style.background = "#2D3748"
}


document.getElementById("wordSlider").addEventListener("input",function(){

document.getElementById("wordsLabel").innerText =
this.value + " mots"

generate()

})

generate()