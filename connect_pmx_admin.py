from pathlib import Path
# Load the shared admin bridge on all major PMX surfaces so each open tab/window participates.
files=['pmx.html','consumer-traffic.html','sites.html','dashboard.html','analysis.html','analysis-wrapped.html','analysis-status.html','analysis-workspace.html','realtime-analysis.html','sites-directory.html']
for name in files:
    p=Path('/home/ubuntu/work')/name
    if not p.exists(): continue
    s=p.read_text()
    if 'pmx-admin.js' not in s:
        marker='<script src="./analysis-sites.js"></script>'
        if marker in s: s=s.replace(marker,'<script src="./pmx-admin.js"></script>\n'+marker,1)
        else: s=s.replace('</head>','<script src="./pmx-admin.js"></script>\n</head>',1)
    p.write_text(s)

p=Path('/home/ubuntu/work/consumer-traffic.html'); s=p.read_text()
s=s.replace('Owner protection posture</h2>', 'Owner protection posture</h2>')
s=s.replace('<div class="status-line"><span>Privacy baseline</span><b>Ready</b></div>', '<div class="status-line"><span>Browser-wide admin bridge</span><b id="bridgeStatus">Syncing</b></div><div class="status-line"><span>Privacy baseline</span><b>Ready</b></div>')
s=s.replace("var state={sites:[],selected:'',controls:{rateLimit:true,botChallenge:true,aiSeparation:true,consentGate:true,anomalyAlerts:true}};", "var state={sites:[],selected:'',controls:{rateLimit:true,botChallenge:true,aiSeparation:true,consentGate:true,anomalyAlerts:true}};var admin=window.PMXAdmin;")
s=s.replace("function load(){try{var x=JSON.parse(localStorage.getItem('an_traffic_controls_v1')||'null');if(x&&x.controls)state.controls=Object.assign(state.controls,x.controls)}catch(e){} state.sites=window.AnalysisSites?AnalysisSites.active():[];}", "function load(){var shared=admin&&admin.get?admin.get():null;if(shared&&shared.controls)state.controls=Object.assign(state.controls,shared.controls);state.sites=window.AnalysisSites?AnalysisSites.active():[];}")
s=s.replace("function save(show){try{localStorage.setItem('an_traffic_controls_v1',JSON.stringify({updated:new Date().toISOString(),controls:state.controls}))}catch(e){} if(show)toast('Protection controls saved locally')}", "function save(show){if(admin&&admin.setControls)admin.setControls(state.controls);if(show)toast('Owner controls synchronized across PMX tabs')}")
s=s.replace("load();render();if(window.AnalysisSites&&AnalysisSites.subscribe)AnalysisSites.subscribe(function(){load();render()});", "load();render();if(admin){admin.page('owner-consumer-control');admin.subscribe(function(x){state.controls=Object.assign(state.controls,x.controls||{});$('bridgeStatus').textContent='Connected';renderControls();renderMetrics();});}if(window.AnalysisSites&&AnalysisSites.subscribe)AnalysisSites.subscribe(function(){load();render()});")
p.write_text(s)
print('PMX Admin Bridge connected across',len(files),'surfaces')
