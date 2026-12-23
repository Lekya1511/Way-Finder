export async function api(path,{method="GET",body,token}={}){
  let r; try{ r=await fetch("/api"+path,{method,headers:{"Content-Type":"application/json",...(token?{Authorization:"Bearer "+token}:{})},body:body?JSON.stringify(body):undefined}); }
  catch{ throw new Error("Cannot reach the server. Is the Flask backend running on port 5000?"); }
  const j=await r.json().catch(()=>({})); if(!r.ok) throw new Error(j.error||"Request failed ("+r.status+")"); return j;
}
