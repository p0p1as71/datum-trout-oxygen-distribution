#!/usr/bin/env python3
"""Independent recurrence in mean and difference coordinates; no original changes."""
import argparse,csv,math,json,hashlib,sqlite3
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('scenarios',type=Path);p.add_argument('--profiles',type=Path);a=p.parse_args()
rows=list(csv.DictReader(a.scenarios.open())); assert len(rows)==432
assert len({(r['scenario'],r['n']) for r in rows})==432
maxerr=0; profile_errors=[]; profiles={}; refined=[]
def compute(d,b,ax,mix,add,n):
 Q=10.;q1=6.5;q2=3.5;total=564*d/3600;mean=8.;diff=0.;mins=[8.];values=[(8.,8.)]
 for i in range(n):
  w=1/n if ax=='uniform' else 2*(1-(i+.5)/n)/n
  mean+= (add if i==n//2 else 0)-total*w/Q
  diff=(diff+total*w*(b/q2-(1-b)/q1))/(1+(mix*Q/n)*(1/q1+1/q2))
  c1=mean+q2/Q*diff;c2=mean-q1/Q*diff;mins.extend([c1,c2]);values.append((c1,c2))
 return mean,min(mins),values
for r in rows:
 v=(float(r['demand_mg_kg_h']),float(r['bottom_share']),r['axial'],float(r['mixing_ratio']),float(r['addition_equiv_mg_l'])); n=int(r['n']); mean,minimum,c=compute(*v,n)
 err=max(abs(mean-float(r['mixed_outlet'])),abs(minimum-float(r['minimum'])),abs(c[-1][1]-float(r['bottom_outlet'])))
 assert err<1e-9,(r,err);maxerr=max(maxerr,err)
 if n==40:
  profiles[r['scenario']]=c
  refined.append(dict(scenario=r['scenario'],outlet=mean,min40=minimum,min80=compute(*v,80)[1],min160=compute(*v,160)[1],masked40=mean>=5 and minimum<5))
if a.profiles:
 pr=list(csv.DictReader(a.profiles.open()));assert len(pr)==72*41
 for r in pr:
  v=profiles[r['scenario']][round(float(r['x'])*40)];profile_errors.append(max(abs(v[0]-float(r['top'])),abs(v[1]-float(r['bottom']))))
 assert max(profile_errors)<1e-9
with sqlite3.connect(':memory:') as c:
 c.execute('create table s (scenario text,n int,outlet real,minimum real,overestimate real,residual real,physical text)')
 c.executemany('insert into s values (?,?,?,?,?,?,?)',[(r['scenario'],int(r['n']),float(r['mixed_outlet']),float(r['minimum']),float(r['overestimate']),float(r['residual']),r['physical']) for r in rows]);sql=c.execute('select count(*),sum(outlet>=5 and minimum<5),max(overestimate),max(residual),min(minimum) from s where n=40').fetchone()
 pair=c.execute('select a.scenario,b.scenario,a.outlet,a.minimum,b.minimum from s a join s b on abs(a.outlet-b.outlet)<1e-9 and a.n=b.n where a.n=40 and a.minimum>=5 and b.minimum<5 order by a.minimum-b.minimum desc limit 1').fetchone()
assert sql[0]==72 and sql[1]==17 and pair
print(json.dumps(dict(audit='PASS',scope='independent recurrence; SQLite aggregate; refinement after original exploratory results, not preregistered',scenarios=432,profiles_checked=len(profile_errors),max_numeric_error=maxerr,max_profile_error=max(profile_errors,default=None),n40_sql=list(sql),same_outlet_counterexample=list(pair),n80_max_abs_change=max(abs(r['min80']-r['min40']) for r in refined),n160_max_abs_change_from80=max(abs(r['min160']-r['min80']) for r in refined),n80_masked=sum(r['outlet']>=5 and r['min80']<5 for r in refined),n160_masked=sum(r['outlet']>=5 and r['min160']<5 for r in refined),source_sha256=hashlib.sha256(a.scenarios.read_bytes()).hexdigest()),indent=2))
