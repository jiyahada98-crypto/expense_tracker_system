
(function(){
"use strict";
var FAV_KEY="gujarati-foodviva-favourites";
function getFavs(){try{return JSON.parse(localStorage.getItem(FAV_KEY))||[]}catch(e){return[]}}
function setFavs(f){try{localStorage.setItem(FAV_KEY,JSON.stringify(f))}catch(e){}}
var toastTimer=null;
function toast(msg){var t=document.getElementById("toast");if(!t)return;t.textContent=msg;t.classList.add("show");
  clearTimeout(toastTimer);toastTimer=setTimeout(function(){t.classList.remove("show")},2600);}
function paintFavs(){var favs=getFavs();
  document.querySelectorAll("[data-fav]").forEach(function(btn){
    var on=favs.indexOf(btn.getAttribute("data-fav"))>-1;
    btn.classList.toggle("is-fav",on);
    if(btn.classList.contains("fav-btn"))btn.textContent=on?"♥":"♡";
    if(btn.classList.contains("fav-action"))btn.textContent=on?"♥ મનપસંદમાં છે":"♡ મનપસંદમાં ઉમેરો";
  });}
document.querySelectorAll("[data-fav]").forEach(function(btn){
  btn.addEventListener("click",function(ev){ev.preventDefault();
    var slug=btn.getAttribute("data-fav"),favs=getFavs(),i=favs.indexOf(slug);
    if(i>-1){favs.splice(i,1);toast("મનપસંદમાંથી દૂર કર્યું");}else{favs.push(slug);toast("❤️ મનપસંદમાં ઉમેર્યું!");}
    setFavs(favs);paintFavs();
    if(document.getElementById("search-section")&&!document.getElementById("search-section").hidden&&window.__fvMode==="fav")showFavs();
  });});
paintFavs();

/* ---- search / favourites on home ---- */
var searchSection=document.getElementById("search-section");
function filterCards(test){
  var cards=document.querySelectorAll("#search-grid .recipe-card"),shown=0;
  cards.forEach(function(card){var ok=test(card);card.style.display=ok?"":"none";if(ok)shown++;});
  document.getElementById("no-results").hidden=shown>0;
  document.getElementById("search-count").textContent=shown+" વાનગી મળી";
  return shown;}
function openSearch(title){searchSection.hidden=false;
  document.getElementById("popular-section").style.display="none";
  document.getElementById("search-title").textContent=title;}
function doSearch(q){window.__fvMode="search";q=(q||"").trim().toLowerCase();
  openSearch("“"+q+"” માટે શોધ પરિણામો");
  filterCards(function(card){return card.getAttribute("data-search").indexOf(q)>-1;});}
function showFavs(){window.__fvMode="fav";var favs=getFavs();
  openSearch("❤️ મારી મનપસંદ વાનગીઓ");
  var shown=filterCards(function(card){return favs.indexOf(card.getAttribute("data-slug"))>-1;});
  if(shown===0)document.getElementById("no-results").textContent="હજી કોઈ મનપસંદ વાનગી નથી. કોઈ વાનગી પર ♡ દબાવો એટલે તે અહીં દેખાશે.";}
if(searchSection){
  var params=new URLSearchParams(window.location.search);
  if(params.get("fav")==="1")showFavs();
  else if(params.get("q")){document.getElementById("header-search").value=params.get("q");doSearch(params.get("q"));}
  var form=document.querySelector(".search-form");
  form.addEventListener("submit",function(ev){ev.preventDefault();
    var q=document.getElementById("header-search").value;
    if(q.trim()){doSearch(q);searchSection.scrollIntoView({behavior:"smooth"});}});
  document.getElementById("header-search").addEventListener("input",function(ev){
    if(ev.target.value.trim().length>=2)doSearch(ev.target.value);});
}

/* ---- servings scaler ---- */
var servEl=document.getElementById("servings");
if(servEl){
  var base=parseFloat(servEl.getAttribute("data-base")),current=base;
  function fmt(v){var frac={0.25:"¼",0.5:"½",0.75:"¾",0.33:"⅓",0.67:"⅔"};
    var whole=Math.floor(v),rest=Math.round((v-whole)*100)/100;
    if(frac[rest])return (whole?whole+" ":"")+frac[rest];
    return String(Math.round(v*100)/100);}
  function render(){servEl.textContent=current;
    document.querySelectorAll(".qty[data-base]").forEach(function(el){
      el.textContent=fmt(parseFloat(el.getAttribute("data-base"))*current/base);});}
  document.getElementById("serv-plus").addEventListener("click",function(){if(current<24){current++;render();}});
  document.getElementById("serv-minus").addEventListener("click",function(){if(current>1){current--;render();}});
  render();
}
var printBtn=document.getElementById("print-btn");
if(printBtn)printBtn.addEventListener("click",function(){window.print();});

/* ---- contact form ---- */
var cform=document.getElementById("contact-form");
if(cform){cform.addEventListener("submit",function(ev){ev.preventDefault();
  var name=document.getElementById("cf-name").value.trim(),
      email=document.getElementById("cf-email").value.trim(),
      subject=document.getElementById("cf-subject").value.trim(),
      message=document.getElementById("cf-message").value.trim(),ok=true;
  function err(id,msg){document.getElementById(id).textContent=msg;if(msg)ok=false;}
  err("err-name",name.length>=2?"":"કૃપા કરી તમારું નામ લખો.");
  err("err-email",/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)?"":"સાચું ઈમેઈલ સરનામું લખો.");
  err("err-subject",subject.length>=3?"":"વિષય લખો.");
  err("err-message",message.length>=10?"":"સંદેશ ઓછામાં ઓછો 10 અક્ષરનો લખો.");
  var success=document.getElementById("form-success");
  if(ok){success.hidden=false;cform.reset();toast("✅ સંદેશ મોકલાઈ ગયો!");}
  else{success.hidden=true;toast("કૃપા કરી ભૂલો સુધારો.");}
});}
document.querySelectorAll(".year").forEach(function(el){el.textContent=new Date().getFullYear();});
})();
