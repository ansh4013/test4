from pathlib import Path
p=Path('/home/ubuntu/work/pmx.html'); s=p.read_text()
# Add command center styling while keeping the page one unified surface.
s=s.replace('.section-head{display:flex;', '.commandbar{display:flex;gap:.6rem;align-items:center;flex-wrap:wrap;margin:0 0 1.25rem}.commandbar input{flex:1;min-width:240px;border:1px solid var(--line);background:#10182bcc;color:var(--text);border-radius:12px;padding:.7rem .85rem;font:inherit}.commandbar input:focus{outline:2px solid #7aa2ff66;outline-offset:2px}.commandbar small{color:var(--muted)}.launch-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:.7rem}@media(max-width:980px){.launch-grid{grid-template-columns:repeat(2,1fr)}}@media(max-width:580px){.launch-grid{grid-template-columns:1fr}}.launch-card{display:flex;min-height:132px;flex-direction:column;justify-content:space-between;border:1px solid var(--line);border-radius:16px;background:#10182bcc;padding:1rem;transition:.18s ease}.launch-card:hover{transform:translateY(-3px);border-color:#7aa2ff88;box-shadow:0 16px 38px #0003}.launch-card[hidden]{display:none}.launch-card h3{margin:.5rem 0 .25rem;font-size:.96rem}.launch-card p{margin:0;color:var(--muted);font-size:.78rem}.launch-card .go{align-self:flex-end;color:var(--blue);font-size:.8rem;margin-top:.75rem}.launch-icon{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;background:#7aa2ff1e;color:var(--blue);font-weight:850}.section-head{display:flex;')
# Replace the grouped systems block with a flat launchpad.
start=s.find('<div class="section-head" id="systems">')
end=s.find('</section>', start)+len('</section>')
flat='''<div class="section-head" id="systems"><div><h2>Workspace launchpad</h2><p>Jump directly into any system from one unified operating view.</p></div></div>
<div class="commandbar"><input id="pmxSearch" type="search" placeholder="Search workspace systems…" aria-label="Search workspace systems"><small id="pmxSearchCount">8 systems</small></div>
<section class="launch-grid" aria-label="Workspace systems">
<a class="launch-card" data-search="workspace okr roadmap sprint experiments flags decisions risks activity" href="./analysis-workspace.html"><span class="launch-icon">W</span><div><h3>Workspace</h3><p>Plan, execute, review, and govern product work.</p></div><span class="go">Open →</span></a>
<a class="launch-card" data-search="sites website seo geo faq tracker directory" href="./sites.html"><span class="launch-icon">S</span><div><h3>Sites</h3><p>Manage connected websites and search readiness.</p></div><span class="go">Open →</span></a>
<a class="launch-card" data-search="analysis ranking growth metrics authority traffic" href="./analysis.html"><span class="launch-icon">A</span><div><h3>Analysis &amp; Ranking</h3><p>Compare performance, authority, momentum, and reach.</p></div><span class="go">Open →</span></a>
<a class="launch-card" data-search="traffic realtime visitors crawler analytics" href="./realtime-analysis.html"><span class="launch-icon">T</span><div><h3>Traffic Intelligence</h3><p>Inspect visitors, counters, sources, and AI crawler signals.</p></div><span class="go">Open →</span></a>
<a class="launch-card" data-search="week review wrapped report executive" href="./analysis-wrapped.html"><span class="launch-icon">R</span><div><h3>Week in Review</h3><p>Turn the latest signals into an executive recap.</p></div><span class="go">Open →</span></a>
<a class="launch-card" data-search="status operational uptime incident reliability system" href="./analysis-status.html"><span class="launch-icon">O</span><div><h3>System Operational</h3><p>Review uptime, response health, and incidents.</p></div><span class="go">Open →</span></a>
<a class="launch-card" data-search="changelog release history updates" href="./changelog.html"><span class="launch-icon">C</span><div><h3>Changelog</h3><p>Track releases, improvements, and workspace history.</p></div><span class="go">Open →</span></a>
<a class="launch-card" data-search="directory public entities websites" href="./sites-directory.html"><span class="launch-icon">D</span><div><h3>Directory</h3><p>See the public, dynamic registry of connected sites.</p></div><span class="go">Open →</span></a>
</section>'''
if start!=-1 and end!=-1: s=s[:start]+flat+s[end:]
# Add search behavior before the existing final IIFE.
needle='<script>\n(function(){var AS=window.AnalysisSites'
logic='''<script>
(function(){var input=document.getElementById('pmxSearch'),count=document.getElementById('pmxSearchCount'),cards=[].slice.call(document.querySelectorAll('.launch-card'));if(!input)return;input.addEventListener('input',function(){var q=input.value.trim().toLowerCase(),n=0;cards.forEach(function(c){var ok=!q||(c.textContent+' '+(c.getAttribute('data-search')||'')).toLowerCase().indexOf(q)>=0;c.hidden=!ok;if(ok)n++;});count.textContent=n+' system'+(n===1?'':'s');});})();
</script>
'''
s=s.replace(needle,logic+needle)
p.write_text(s)
print('pmx improved as one unified surface')
