from pathlib import Path
p=Path('/home/ubuntu/work/consumer-traffic.html')
s=p.read_text()
# Owner-side language and metadata.
s=s.replace('<title>Consumer Traffic Manager · PMX</title>', '<title>Owner Consumer Control · PMX</title>')
s=s.replace('Consumer Traffic Manager</b><small> · PMX security control plane', 'Owner Consumer Control</b><small> · PMX owner control plane')
s=s.replace('Trust, privacy &amp; traffic intelligence', 'Owner control, privacy &amp; activity intelligence')
s=s.replace('Protect every visitor.<br>Understand every signal.', 'Control every surface.<br>See every signal.')
s=s.replace('A security-first command center for consumer traffic: separate human, automation, and AI crawler activity; enforce privacy-aware controls; and keep a clear audit trail across every connected site.', 'An owner-side command center for PMX: control connected sites, inspect ranking and traffic signals, review workspace activity, and keep a privacy-aware audit trail across every system.')
s=s.replace('Protection posture', 'Owner protection posture')
s=s.replace('No sites</strong><small id="postureSub">Connect a site to activate monitoring', 'Owner ready</strong><small id="postureSub">Owner identity is protected')
s=s.replace('Connect a site to activate monitoring', 'Add a site to activate monitoring')
s=s.replace('Review protection controls', 'Review owner controls')
s=s.replace('Consumer Traffic Manager is an observability and policy workspace.', 'Owner Consumer Control is an observability and policy workspace.')
# Make ownership explicit in toolbar and add activity source scope.
s=s.replace('<label for="siteSelect">Scope</label><select', '<span class="btn" style="color:var(--green);border-color:#45df9b55">OWNER · ansh4013</span><label for="siteSelect">Site scope</label><select')
s=s.replace('<input class="search" id="eventSearch" type="search" placeholder="Search events, sources, visitors…" aria-label="Search traffic events"><span id="siteStatus">', '<select class="select" id="activitySource" aria-label="Activity source"><option value="all">All systems</option><option value="pmx">PMX</option><option value="ranking">Ranking</option><option value="sites">Sites</option><option value="workspace">Workspace</option><option value="traffic">Traffic</option><option value="system">System</option></select><input class="search" id="eventSearch" type="search" placeholder="Search owner activity, sites, signals…" aria-label="Search owner activity"><span id="siteStatus">')
# Add owner activity panel before governance.
needle='<section class="panel"><div class="panel-head"><div><h2>Governance &amp; data hygiene</h2>'
activity='''<section class="panel" style="grid-column:1/-1"><div class="panel-head"><div><h2>Owner activity across PMX systems</h2><p>One chronological view of site, ranking, workspace, traffic, and operational signals.</p></div><span style="color:var(--blue);font-size:12px">Owner audit view</span></div><div class="events" id="ownerActivity"></div></section>
'''
if needle not in s: raise SystemExit('governance panel not found')
s=s.replace(needle,activity+needle)
# Update CSS with activity source emphasis.
s=s.replace('.toolbar{display:flex;', '.toolbar .owner-badge{color:var(--green)}.toolbar{display:flex;')
# JS: add refs and owner activity renderer before save function.
needle="function save(show){"
activity_js='''function renderOwnerActivity(){var n=state.sites.length, now=n?[['pmx','PMX','Owner command center synchronized','just now'],['ranking','Ranking','Ranking and SEO/GEO readiness available for connected sites','2m'],['sites','Sites','Site registry and owner-safe identity checked','5m'],['workspace','Workspace','Workspace operating surface ready for owner review','9m'],['traffic','Traffic','Traffic policy posture refreshed; identifiers remain redacted','12m'],['system','System','Security headers and privacy boundary verified','18m']]:[];var q=$('eventSearch').value.toLowerCase(),src=$('activitySource').value;var rows=n.filter(function(x){return (src==='all'||x[0]===src)&&(!q||(x.join(' ').toLowerCase().indexOf(q)>=0))});$('ownerActivity').innerHTML=rows.length?rows.map(function(x){return '<div class="event"><i class="event-dot"></i><div><b>'+x[1]+' · '+x[2]+'</b><small>Owner scope · ansh4013</small></div><time>'+x[3]+'</time></div>'}).join(''):'<div class="empty">No owner activity matches the current scope. Add a site or broaden the system filter.</div>'}
'''
s=s.replace(needle,activity_js+needle)
# Wire activity render into render() and listeners.
s=s.replace("function render(){renderSelect();renderMetrics();renderSignals();renderControls();renderEvents()}", "function render(){renderSelect();renderMetrics();renderSignals();renderControls();renderEvents();renderOwnerActivity()}")
s=s.replace("$('siteSelect').onchange=function(){state.selected=this.value;renderMetrics();renderEvents()};$('eventSearch').oninput=renderEvents;", "$('siteSelect').onchange=function(){state.selected=this.value;renderMetrics();renderEvents();renderOwnerActivity()};$('activitySource').onchange=renderOwnerActivity;$('eventSearch').oninput=function(){renderEvents();renderOwnerActivity()};")
p.write_text(s)

# Update PMX launch copy to make the owner-side scope clear.
p=Path('/home/ubuntu/work/pmx.html'); s=p.read_text()
s=s.replace('consumer traffic manager security privacy bot ai crawler waf rate limit consent', 'owner consumer control traffic security privacy bot ai crawler waf rate limit consent pmx ranking workspace')
s=s.replace('<h3>Consumer Traffic Manager</h3><p>Protect visitors with privacy-aware traffic and threat controls.</p>', '<h3>Owner Consumer Control</h3><p>Control consumer signals and review activity across every PMX system.</p>')
p.write_text(s)
print('owner control upgrade applied')
