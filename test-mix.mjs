import { setupMixTunnel, mixFetch } from '@nymproject/mix-fetch';
const t0=Date.now();
await setupMixTunnel();
console.log('tunnel setup ms', Date.now()-t0);
async function probe(name,url,init){
  const t=Date.now();
  try{ const r=await mixFetch(url,{...init,signal:AbortSignal.timeout(90000)}); console.log(name,r.status,(await r.text()).slice(0,200),'ms',Date.now()-t); }
  catch(e){ console.log(name,'FAIL',e?.message||e,'ms',Date.now()-t); }
}
await probe('bsc-testnet-rpc','https://data-seed-prebsc-1-s1.bnbchain.org:8545/',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({jsonrpc:'2.0',id:1,method:'eth_blockNumber',params:[]})});
await probe('ipify','https://api.ipify.org?format=json');
await probe('bsc-mainnet-rpc','https://bsc-dataseed.bnbchain.org/',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({jsonrpc:'2.0',id:1,method:'eth_chainId',params:[]})});
process.exit(0);
