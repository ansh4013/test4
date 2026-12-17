/* PMX Admin Bridge v2 — owner state synced across devices via Supabase.
 * localStorage + BroadcastChannel remain as offline cache/fallback. API unchanged. */
(function(root){'use strict';
  var KEY='pmx_admin_v1', CHANNEL='pmx_admin_channel_v1', OWNER='ansh4013', SB_KEY='an_sites_sb', TOKEN_KEY='an_sites_token';
  var defaults={owner:OWNER,revision:0,controls:{rateLimit:true,botChallenge:true,aiSeparation:true,consentGate:true,anomalyAlerts:true},activePage:'',lastActivity:null};
  function clone(x){return JSON.parse(JSON.stringify(x));}
  function read(){try{var x=JSON.parse(root.localStorage.getItem(KEY)||'null');return Object.assign(clone(defaults),x||{},{owner:OWNER,controls:Object.assign({},defaults.controls,x&&x.controls||{})});}catch(e){return clone(defaults);}}
  function cfg(){try{return Object.assign({url:'https://hbudhkyftxdqlwcdyotq.supabase.co',anon:''},JSON.parse(root.localStorage.getItem(SB_KEY)||'{}'));}catch(e){return{url:'',anon:''};}}
  function token(){try{return root.sessionStorage.getItem(TOKEN_KEY)||'';}catch(e){return'';}}
  function headers(write){var c=cfg();return{apikey:c.anon,Authorization:'Bearer '+(write&&token()?token():c.anon),'Content-Type':'application/json'};}
  var state=read(), listeners=[], pushing=false;
  var bc=null; try{bc=root.BroadcastChannel?new root.BroadcastChannel(CHANNEL):null;}catch(e){bc=null;}
  function emit(){var s=clone(state);listeners.slice().forEach(function(fn){try{fn(s);}catch(e){}});}
  function persistLocal(){try{root.localStorage.setItem(KEY,JSON.stringify(state));}catch(e){}}
  function pushRemote(){var c=cfg(); if(!c.url||!c.anon||pushing) return; pushing=true;
    root.fetch(c.url+'/rest/v1/nexora_admin_state?on_conflict=owner',{method:'POST',headers:Object.assign(headers(true),{Prefer:'resolution=merge-duplicates,return=minimal'}),body:JSON.stringify([{owner:OWNER,state:state,updated_at:new Date().toISOString()}])}).catch(function(){}).finally(function(){pushing=false;});}
  function pullRemote(){var c=cfg(); if(!c.url||!c.anon) return;
    root.fetch(c.url+'/rest/v1/nexora_admin_state?owner=eq.'+OWNER+'&select=state,updated_at',{headers:headers(false)}).then(function(r){return r.ok?r.json():[];}).then(function(rows){var r=rows&&rows[0]; if(!r||!r.state) return;
      var remoteRev=r.state.revision||0; if(remoteRev>(state.revision||0)){state=Object.assign(read(),r.state,{owner:OWNER});persistLocal();emit();}}).catch(function(){});}
  function persist(next,reason){state=Object.assign(read(),next,{owner:OWNER,revision:Date.now(),lastActivity:{type:reason||'update',at:new Date().toISOString(),owner:OWNER}});persistLocal();pushRemote();if(bc)try{bc.postMessage({type:'pmx-admin-sync',state:state});}catch(e){};emit();}
  if(bc)bc.onmessage=function(e){if(e.data&&e.data.type==='pmx-admin-sync'&&e.data.state){state=Object.assign(read(),e.data.state,{owner:OWNER});persistLocal();emit();}};
  root.addEventListener('storage',function(e){if(e.key===KEY){state=read();emit();}});
  setInterval(pullRemote,20000); setTimeout(pullRemote,800);
  root.PMXAdmin={owner:OWNER,get:function(){return clone(state);},setControls:function(c){persist({controls:Object.assign({},state.controls,c)},'controls-updated');},setControl:function(n,v){var c={};c[n]=!!v;this.setControls(c);},record:function(t,d){persist({lastActivity:{type:t,detail:d||'',at:new Date().toISOString(),owner:OWNER}},'activity-recorded');},page:function(n){var x=read();if(x.activePage!==n)persist({activePage:String(n||'')},'page-opened');},subscribe:function(fn){if(typeof fn!=='function')return function(){};listeners.push(fn);fn(clone(state));return function(){listeners=listeners.filter(function(x){return x!==fn;});};},connect:function(url,anon){try{root.localStorage.setItem(SB_KEY,JSON.stringify({url:String(url).replace(/\/$/,''),anon:String(anon).trim()}));}catch(e){}pullRemote();},sync:pullRemote,channel:CHANNEL,storageKey:KEY};
})(typeof self!=='undefined'?self:window);
