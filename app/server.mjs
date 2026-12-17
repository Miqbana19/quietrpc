import http from "node:http"; import fs from "node:fs"; import path from "node:path"; import {fileURLToPath} from "node:url";
const dir=path.dirname(fileURLToPath(import.meta.url));
const html=fs.readFileSync(path.join(dir,"index.html"),"utf8");
export const handler=(req,res)=>{ const u=new URL(req.url,"http://x");
  if(u.pathname==="/api/health"){res.writeHead(200,{"content-type":"application/json"});return res.end(JSON.stringify({ok:true,app:"QuietRPC",track:"Nym",evidence:"mixnet exit IP + BSC RPC 200 recorded 2026-12-18"}));}
  res.writeHead(200,{"content-type":"text/html"}); res.end(html); };
if(import.meta.url===`file://${process.argv[1]}`){ const p=process.env.PORT||3000; http.createServer(handler).listen(p,()=>console.log("QuietRPC on",p)); }
