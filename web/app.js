const $ = id => document.getElementById(id);
const tokenInput = $("token");
tokenInput.value = sessionStorage.getItem("mubarak_web_token") || "";
$("saveToken").addEventListener("click", () => {
  sessionStorage.setItem("mubarak_web_token", tokenInput.value.trim());
  setMessage("Token saved for this browser tab session.");
  refresh();
});
function setMessage(t){$("message").textContent=t;}
async function api(path, method="GET"){
  const res=await fetch("/api/"+path,{method,headers:{"X-MUBARAK-Token":tokenInput.value.trim()}});
  const data=await res.json().catch(()=>({detail:"Unexpected server response"}));
  if(!res.ok) throw new Error(data.detail || "Request failed ("+res.status+")");
  return data;
}
async function refresh(){
  try{
    const s=await api("status");
    $("statusText").textContent=s.running?"BOT RUNNING":"BOT STOPPED";
    $("statusDot").className="dot "+(s.running?"on":"off");
    $("start").disabled=s.running;$("stop").disabled=!s.running;
    setMessage(s.running?"Bot launcher is running.":"Bot launcher is stopped.");
  }catch(e){$("statusText").textContent="NOT CONNECTED";$("statusDot").className="dot";$("start").disabled=false;$("stop").disabled=false;setMessage(e.message);}
}
async function action(name){
  $("start").disabled=true;$("stop").disabled=true;
  try{const r=await api(name,"POST");setMessage(r.message);await refresh();await loadLogs();}
  catch(e){setMessage(e.message);await refresh();}
}
async function loadLogs(){
  try{const r=await api("logs");$("logs").textContent=r.logs;$("logs").scrollTop=$("logs").scrollHeight;}
  catch(e){$("logs").textContent=e.message;}
}
$("start").addEventListener("click",()=>action("start"));
$("stop").addEventListener("click",()=>action("stop"));
$("refresh").addEventListener("click",refresh);
$("loadLogs").addEventListener("click",loadLogs);
if("serviceWorker" in navigator) window.addEventListener("load",()=>navigator.serviceWorker.register("/sw.js").catch(()=>{}));
refresh();
