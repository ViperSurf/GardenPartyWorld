// Garden Party World — recreation engine (vanilla JS, DOM layers)
// Evidence-based systems: orbs, 200-cap inventory, seed growing with documented
// rare odds, Pepe quest (16 locations), Mole quests, safe-chat phrases, day/night.
const $ = id => document.getElementById(id);
const state = {
  screen: "menu", room: null, char: "boy_idle.png", safeServer: false,
  orbs: 250, inv: [], // {id,name,kind}
  pepeFound: new Set(), conkerWins: 0, moleDone: new Set(),
  plots: {}, // garden plot index -> {item, readyAt}
  x: 50, y: 88, tx: 50, ty: 88, facing: 1
};
const ITEMS = {
  chairs_seed: {name:"Chairs Seed", kind:"seed", price:300, growMs:20000, yields:["chair","chair","table"]},
  flower_seed: {name:"Flower Seed", kind:"seed", price:50, growMs:12000, yields:["flower_red","flower_blue","flower_star"]},
  fruit_seed:  {name:"Fruit Seed", kind:"seed", price:80, growMs:15000, yields:["apple_tree","fruit_basket"]},
  cookie_seed: {name:"Cookie Seed", kind:"seed", price:80, growMs:15000, yields:["cookie_jar","cookies"]},
  coffee_seed: {name:"Coffee Seed", kind:"seed", price:80, growMs:15000, yields:["coffee_machine","coffee_cup"]},
  tea_seed:    {name:"Tea Seed", kind:"seed", price:80, growMs:15000, yields:["tea_machine","tea_cup"]},
  pet_seed:    {name:"Pet Seed", kind:"seed", price:500, growMs:30000, yields:["pet_cat","pet_dog","pet_squirrel"],
                rare:[["pet_goldenlion",25],["pet_polarbear",50],["pet_blacksquirrel",75]]},
  chair:{name:"Chair",kind:"furniture"}, table:{name:"Table",kind:"furniture"},
  flower_red:{name:"Red Flower",kind:"plant"}, flower_blue:{name:"Blue Flower",kind:"plant"}, flower_star:{name:"Glitter Star Flower",kind:"plant"},
  apple_tree:{name:"Apple Tree",kind:"plant"}, fruit_basket:{name:"Fruit Basket",kind:"food"},
  cookie_jar:{name:"Cookie Jar",kind:"food"}, cookies:{name:"Cookies",kind:"food"},
  coffee_machine:{name:"Coffee Machine",kind:"machine"}, coffee_cup:{name:"Cup of Coffee",kind:"food"},
  tea_machine:{name:"Tea Machine",kind:"machine"}, tea_cup:{name:"Cup of Tea",kind:"food"},
  pet_cat:{name:"Cat Pet",kind:"pet"}, pet_dog:{name:"Dog Pet",kind:"pet"}, pet_squirrel:{name:"Squirrel Pet",kind:"pet"},
  pet_goldenlion:{name:"Golden Lion Pet (RARE)",kind:"pet"}, pet_polarbear:{name:"Polar Bear Pet (RARE)",kind:"pet"},
  pet_blacksquirrel:{name:"Black Squirrel Pet (RARE)",kind:"pet"}
};
const SAFE_CHAT = ["Hello!","Hi everyone!","Want to be friends?","Let's have a party!","Great garden!","Follow me!","Thank you!","See you later!","I love Garden Party!","Where is Pepe?"];
const MOLE_QUESTS = ["Sports Fans","Bad Dude","King Fisher","Cuckoo!"];

function save(){ localStorage.setItem("gpw_save", JSON.stringify({orbs:state.orbs, inv:state.inv,
  pepe:[...state.pepeFound], conkerWins:state.conkerWins, mole:[...state.moleDone], char:state.char})); }
function load(){ try{ const s = JSON.parse(localStorage.getItem("gpw_save")); if(!s) return;
  state.orbs=s.orbs; state.inv=s.inv||[]; state.pepeFound=new Set(s.pepe||[]);
  state.conkerWins=s.conkerWins||0; state.moleDone=new Set(s.mole||[]); if(s.char) state.char=s.char; }catch(e){} }

function showPanel(id){ for(const p of ["menu","servers","chars"]) $(p).classList.toggle("hidden", p!==id);
  $("world").classList.toggle("hidden", id!==null); if(id===null){$("world").classList.remove("hidden");} }
function toServers(){ showPanel("servers"); }
function pickServer(safe){ state.safeServer=safe; showPanel("chars"); $("chatbtn").style.opacity = safe? .45:1; }
function pickChar(sprite){ state.char=sprite; showPanel(null); enterRoom(START_ROOM); refreshHUD(); }

function inPoly(x,y,poly){ let inside=false; for(let i=0,j=poly.length-1;i<poly.length;j=i++){
  const [xi,yi]=poly[i],[xj,yj]=poly[j];
  if(((yi>y)!==(yj>y)) && (x < (xj-xi)*(y-yi)/(yj-yi)+xi)) inside=!inside; } return inside; }

function enterRoom(key){ const R = ROOMS[key]; state.room=key; state.x=50; state.y=88; state.tx=50; state.ty=88;
  $("bg").src = "assets/rooms/"+R.img; $("roomname").textContent = R.name;
  const ex = $("exits"); ex.innerHTML="";
  for(const e of R.exits){ const d=document.createElement("div"); d.className="exit";
    d.style.cssText=`left:${e.x}%;top:${e.y}%;width:${e.w}%;height:${e.h}%`;
    d.innerHTML=`<span>${e.label}</span>`; d.onclick=ev=>{ev.stopPropagation(); enterRoom(e.to);}; ex.appendChild(d); }
  const np = $("npcs"); np.innerHTML="";
  for(const n of (R.npcs||[])){ const d=document.createElement("div"); d.className="npc";
    d.style.cssText=`left:${n.x}%;top:${n.y}%`; d.innerHTML=`<div class="npctag">${n.name}</div><div class="npcdot"></div>`;
    d.onclick=ev=>{ev.stopPropagation(); talkTo(n);}; np.appendChild(d); }
  $("plantbar").style.display = key==="garden" ? "flex":"none";
  applyDayNight();
}
function talkTo(n){
  if(n.id==="pepe"){ if(state.pepeFound.has(state.room)){ toast("Pepe: You already found me here! ("+state.pepeFound.size+"/16)"); }
    else { state.pepeFound.add(state.room); toast("Quest: Find and talk to Pepe — "+state.pepeFound.size+"/16 locations!"); if(state.pepeFound.size>=16) toast("PEPE QUEST COMPLETE! Trophy earned!"); } }
  if(n.id==="alf"){ openShop(); }
  if(n.id==="mole"){ const next = MOLE_QUESTS.find(q=>!state.moleDone.has(q));
    if(next){ state.moleDone.add(next); state.orbs+=100; toast("Mole Quest complete: "+next+" (+100 orbs)"); } else toast("Mole: All my quests are done. Thank you, gardener!"); }
  refreshHUD(); save();
}
function toast(msg){ const t=$("toast"); t.textContent=msg; t.classList.add("show"); clearTimeout(t._h); t._h=setTimeout(()=>t.classList.remove("show"),3200); }
function refreshHUD(){ $("orbs").textContent = state.orbs.toLocaleString(); $("invcount").textContent = state.inv.length+"/200";
  $("pepeq").textContent = "Pepe: "+state.pepeFound.size+"/16"; }

function openShop(){ const s=$("shop"); s.classList.remove("hidden"); const g=$("shopgrid"); g.innerHTML="";
  for(const [id,it] of Object.entries(ITEMS)) if(it.kind==="seed"){ const b=document.createElement("button");
    b.className="shopitem"; b.innerHTML=`<b>${it.name}</b><br>${it.price} orbs`;
    b.onclick=()=>{ if(state.orbs<it.price) return toast("Not enough orbs!");
      if(state.inv.length>=200) return toast("Inventory full (200)!");
      state.orbs-=it.price; state.inv.push({id}); refreshHUD(); save(); toast("Bought "+it.name); }; g.appendChild(b); } }
function openInv(){ const s=$("inv"); s.classList.remove("hidden"); const g=$("invgrid"); g.innerHTML="";
  if(!state.inv.length) g.innerHTML="<div style='color:#345'>Your inventory is empty. Buy seeds at Alf's Shop in Buzz Market!</div>";
  state.inv.forEach((slot,i)=>{ const it=ITEMS[slot.id]; const b=document.createElement("button"); b.className="shopitem";
    b.innerHTML=`<b>${it?it.name:slot.id}</b><br>${it?it.kind:""}`;
    b.onclick=()=>{ if(it && it.kind==="seed"){ if(state.room!=="garden") return toast("Seeds can only be planted in your Garden!");
        const plot = Object.keys(state.plots).length; state.plots[plot]={item:slot.id, readyAt:Date.now()+it.growMs};
        state.inv.splice(i,1); openInv(); refreshHUD(); save(); toast(it.name+" planted! Growing…"); }
      else toast(it?it.name:""); }; g.appendChild(b); }); }
setInterval(()=>{ // seed growth
  for(const [plot,p] of Object.entries(state.plots)) if(Date.now()>=p.readyAt){
    const it=ITEMS[p.item]; let got=null;
    if(it.rare) for(const [rid,odds] of it.rare) if(Math.floor(Math.random()*odds)===0){ got=rid; break; }
    if(!got) got = it.yields[Math.floor(Math.random()*it.yields.length)];
    if(state.inv.length<200) state.inv.push({id:got});
    toast("Your "+it.name+" grew into: "+ITEMS[got].name+"!"); delete state.plots[plot]; refreshHUD(); save(); } },1000);

function openQuests(){ const s=$("quests"); s.classList.remove("hidden");
  $("questlist").innerHTML =
   `<div class="qrow"><b>Find and talk to Pepe in 16 locations</b> — ${state.pepeFound.size}/16</div>
    <div class="qrow"><b>Win 5 Conker Games</b> — ${state.conkerWins}/5</div>` +
   MOLE_QUESTS.map(q=>`<div class="qrow"><b>Mole Quest: ${q}</b> — ${state.moleDone.has(q)?"Complete":"Talk to Mole in the Cave"}</div>`).join(""); }
function openChat(){ if(state.safeServer) return toast("SAFE SERVER: chat is disabled here.");
  const s=$("chat"); s.classList.toggle("hidden"); const g=$("chatphrases"); g.innerHTML="";
  for(const p of SAFE_CHAT){ const b=document.createElement("button"); b.className="hbtn"; b.textContent=p;
    b.onclick=()=>{ say(p); s.classList.add("hidden"); }; g.appendChild(b); } }
function say(text){ const b=$("bubble"); b.textContent=text; b.classList.add("show"); setTimeout(()=>b.classList.remove("show"),2600); }
function openMap(){ $("mapov").classList.remove("hidden"); }
function applyDayNight(){ const h=new Date().getHours(); const night = h<6||h>=19;
  $("tint").style.background = night? "rgba(10,15,60,.32)" : "rgba(0,0,0,0)"; }

// movement loop
setInterval(()=>{ const dx=state.tx-state.x, dy=state.ty-state.y, d=Math.hypot(dx,dy);
  if(d>0.35){ const sp=Math.min(d,1.5); state.x+=dx/d*sp; state.y+=dy/d*sp; if(Math.abs(dx)>0.2) state.facing=dx<0?-1:1;
    $("avatar").style.setProperty("--bob", Math.sin(Date.now()/90)*2+"px"); }
  const av=$("avatar"); av.style.left=state.x+"%"; av.style.top=state.y+"%";
  const sc=0.55+(state.y-45)/52*0.65; av.style.width=(8.5*sc)+"%";
  av.style.transform=`translate(-50%,-100%) scaleX(${state.facing}) translateY(var(--bob,0px))`; },30);
$("screen").addEventListener("click", e=>{
  if(state.screen==="menu"||$("world").classList.contains("hidden")) return;
  if(e.target.closest(".exit,.npc,#hud,.panel-float,#topbar")) return;
  const r=$("screen").getBoundingClientRect();
  const x=(e.clientX-r.left)/r.width*100, y=(e.clientY-r.top)/r.height*100;
  const R=ROOMS[state.room]; if(R && inPoly(x,y,R.walk)){ state.tx=x; state.ty=y; } });
load();
