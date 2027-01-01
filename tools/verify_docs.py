#!/usr/bin/env python3
from pathlib import Path
import re,sys,hashlib
R=Path(__file__).resolve().parents[1]
current=['README.md','DECISIONS.md','SPEC.md','STORE-DESCRIPTION.md','LISTING-ASSETS.md','index.html','how-to-use.html','settings.html','providers.html','alerts.html','privacy.html','support.html','changelog.html']
# Historical/research packets may mention removed items when labeled; current surfaces may mention removed names only in explicit removed/not-offered context.
stale=[r'WeatherAPI',r'Visual Crossing',r'government alert',r'Providers agree',r'Provider consensus',r'Open-Meteo Free only',r'locked for Pro',r'MET Norway default',r'Forecast hours',r'Forecast days',r'Daily One Call cap',r'account limit 1000',r'cap[^\n]{0,20}\b200\b',r'Weather-To-Go/',r'Not provided',r'Best Today',r'donation link to be added',r'KiezelPay',r'One Call[^\n]{0,30}168',r'E11']
allow_context=re.compile(r'removed|skipped|not offered|not a Weather|no government|superseded|historical|do not|never|not claimed|not final|not settled|not public|stale|pending|supersedes|are not|Dash dash|D-20270101',re.I)
errors=[]
for name in current:
 p=R/name
 if not p.exists(): errors.append(f'missing {name}'); continue
 for i,line in enumerate(p.read_text(errors='ignore').splitlines(),1):
  for pat in stale:
   if re.search(pat,line,re.I) and not allow_context.search(line):
    errors.append(f'{name}:{i}: stale /{pat}/: {line[:180]}')
required={
'SPEC.md':['Open-Meteo default Free and Pro','MET Norway + DWD','NWS US hourly-only','3-hour','N/A','15/30/45/60','500 requests','Weather To Go fr970','Gap 11','Gap 13','exactly one selected provider','sole paired exception','Permutation','Device feedback','transparent RGBA','0 HTTP','p95 <=100 ms','Simulator and test coverage','real fr970 simulator glance list','native slide/ViewLoop','1.0.11 device bugs 1-5','61x56','Open-Meteo E04','provider switch','250 ms','1.0.12','57/57','still shows 1.0.11','Touch drag navigation','glance/transition fix','0x4FC3F7','black-band','454x454','1:30 PM PST','Precompute/minimize-latency','immutable render snapshots','zero storage/property/provider','zero-work counters','No full-screen bitmap assumption'],
'providers.html':['Open-Meteo, default','MET Norway + DWD','NWS','3-hour','500 requests','Gap 13','sole paired exception'],
'settings.html':['15, 30, 45, or 60','No user payload-size','500 requests','Gap 13','sole paired exception','Device feedback','0 HTTP requests','simulator/test'],
'alerts.html':['user-configured','Free: 1','Pro: 7'],
'privacy.html':['never include email','Weather To Go fr970'],
'DECISIONS.md':['Live beta','Candidate','Approved target','Historical','Gap 11','Gap 13','Exactly one selected provider','sole paired exception','permutation','D-20270101-DEVICE-FEEDBACK','simulator and test coverage','1.0.11','118baa7','55/55','38/38','36 states','uploaded to existing beta','Pending','public listing propagation pending','D-20270101-V111-BUGS','250 ms','device proof owed','1.0.12','57/57','still shows 1.0.11','D-20270101-TOUCH-DRAG','D-20270101-V112-GLANCE-TRANSITION','0x4FC3F7','black-band','hero-1440x720-v111-corrected.jpg','D-20270101-PRECOMPUTE-LATENCY','immutable render snapshots','zero-work counters','no full-screen bitmap assumption'],
}
for name,terms in required.items():
 text=(R/name).read_text() if (R/name).exists() else ''
 for term in terms:
  if term not in text: errors.append(f'{name}: missing required {term!r}')
# local links/assets in current html
for name in [x for x in current if x.endswith('.html')]:
 text=(R/name).read_text()
 for href in re.findall(r'(?:href|src)="([^"]+)"',text):
  if href.startswith(('http://','https://','#','mailto:')): continue
  target=(R/href.split('#')[0]).resolve()
  if not target.exists(): errors.append(f'{name}: broken local link {href}')
  if re.search(r'free-v108|pro-v108|pro-moods-v108|free-screens|pro-screens|assets/cover\.png',href):
   errors.append(f'{name}: stale photo referenced {href}')
# duplicate referenced photos
refs=[]
for name in [x for x in current if x.endswith('.html')]:
 refs += [h for h in re.findall(r'src="([^"]+)"',(R/name).read_text()) if not h.startswith('http')]
hashes={}
for ref in refs:
 p=R/ref
 if p.exists():
  h=hashlib.sha256(p.read_bytes()).hexdigest()
  if h in hashes and hashes[h]!=ref: errors.append(f'duplicate photo content {hashes[h]} and {ref}')
  hashes[h]=ref
if errors:
 print('FAIL'); print('\n'.join(errors)); sys.exit(1)
print(f'PASS current surfaces={len(current)} local_refs={len(refs)} stale_patterns={len(stale)}')
