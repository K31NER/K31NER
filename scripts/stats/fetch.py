"""Fetch GitHub profile stats via GraphQL. Needs GITHUB_TOKEN env var. Writes data.json."""
import os, json, urllib.request, datetime as dt
USER=os.environ.get('GH_USER','K31NER'); TOKEN=os.environ['GITHUB_TOKEN']
def gql(q,v=None):
    r=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':q,'variables':v or {}}).encode(),
        {'Authorization':f'bearer {TOKEN}','Content-Type':'application/json','User-Agent':'readme-stats'})
    d=json.load(urllib.request.urlopen(r))
    if 'errors' in d: raise SystemExit(d['errors'])
    return d['data']
base=gql('''query($u:String!){user(login:$u){createdAt followers{totalCount}
 pullRequests{totalCount} issues{totalCount}
 contributionsCollection{totalCommitContributions restrictedContributionsCount}
 repositories(ownerAffiliations:OWNER,isFork:false,first:100,orderBy:{field:STARGAZERS,direction:DESC}){totalCount
  nodes{stargazerCount languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}}}''',{'u':USER})['user']
# calendar for every year since account creation (for streaks)
days={}
start=dt.datetime.fromisoformat(base['createdAt'].replace('Z','+00:00')).year
now=dt.datetime.now(dt.timezone.utc)
for y in range(start,now.year+1):
    f=f'{y}-01-01T00:00:00Z'; t=min(dt.datetime(y,12,31,23,59,59,tzinfo=dt.timezone.utc),now).strftime('%Y-%m-%dT%H:%M:%SZ')
    c=gql('''query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){contributionsCollection(from:$f,to:$t){contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}''',{'u':USER,'f':f,'t':t})
    for w in c['user']['contributionsCollection']['contributionCalendar']['weeks']:
        for d in w['contributionDays']: days[d['date']]=d['contributionCount']
last=gql('''query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}''',{'u':USER})['user']['contributionsCollection']['contributionCalendar']
langs={}
for r in base['repositories']['nodes']:
    for e in r['languages']['edges']:
        n=e['node']['name']; langs.setdefault(n,[0,e['node']['color']]); langs[n][0]+=e['size']
# streaks
ds=sorted(days); longest=cur=run=0; ls=le=None; rs=None
for d in ds:
    if days[d]>0:
        run+=1; rs=rs or d
        if run>longest: longest,ls,le=run,rs,d
    else: run=0; rs=None
today=now.date().isoformat(); i=len(ds)-1
if ds and days[ds[i]]==0 and ds[i]==today: i-=1   # today not yet counted
cs=None
while i>=0 and days[ds[i]]>0: cur+=1; cs=ds[i]; i-=1
out=dict(user=USER,generated=now.isoformat(),followers=base['followers']['totalCount'],
 prs=base['pullRequests']['totalCount'],issues=base['issues']['totalCount'],
 commits_year=base['contributionsCollection']['totalCommitContributions']+base['contributionsCollection']['restrictedContributionsCount'],
 repos=base['repositories']['totalCount'],stars=sum(r['stargazerCount'] for r in base['repositories']['nodes']),
 total_last_year=last['totalContributions'],total_all=sum(days.values()),since=start,
 current_streak=cur,current_start=cs,longest_streak=longest,longest_range=[ls,le],
 calendar=[[d['contributionCount'] for d in w['contributionDays']] for w in last['weeks']],
 cal_first=last['weeks'][0]['contributionDays'][0]['date'],
 languages=sorted(([n,s,c] for n,(s,c) in langs.items()),key=lambda x:-x[1]))
json.dump(out,open('data.json','w'),indent=1)
print({k:v for k,v in out.items() if k not in('calendar','languages')}); print(out['languages'][:8])
