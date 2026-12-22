import datetime as dt
import json, urllib.request, os
from pathlib import Path
from collections import Counter

def render(events,today):
    counts=Counter(dt.date.fromisoformat(e['created_at'][:10]) for e in events if e.get('public') is True and e['repo']['name'].lower()!='yash5429q/yash5429q')
    days=[today-dt.timedelta(days=i) for i in reversed(range(28))]
    peak=max(1,max(counts[d] for d in days))
    total=sum(counts[d] for d in days)
    title=f'{total} public events' if total!=1 else '1 public event'
    if not total: title='No recent public events'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="196" viewBox="0 0 960 196">
    <rect width="960" height="196" rx="16" fill="#0b192a"/>
    <g font-family="Arial,sans-serif"><text x="34" y="43" fill="#e9f3ff" font-size="25" font-weight="bold">{title}</text>
    <text x="926" y="42" text-anchor="end" fill="#71ebd7" font-size="18">28 days · {days[0]:%d %b} – {today:%d %b} UTC</text>'''
    for i,d in enumerate(days):
        h=6+68*counts[d]/peak
        color=('#61ebd5' if i%7<5 else '#78bfff') if counts[d] else '#2c465c'
        svg+=f'<rect x="{34+i*32}" y="{136-h}" width="24" height="{h}" rx="3" fill="{color}"/>'
    return svg+'<text x="34" y="173" font-size="17" fill="#a7bed7">Latest 100 public events sampled · Profile repository excluded</text></g></svg>'
if __name__=='__main__':
    req=urllib.request.Request('https://api.github.com/users/Yash5429Q/events/public?per_page=100',headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'User-Agent':'Yash5429Q-profile'})
    with urllib.request.urlopen(req,timeout=20) as response:
        events=json.load(response)
    Path('activity.svg').write_text(render(events,dt.datetime.now(dt.timezone.utc).date()),encoding='utf8')
