import math, random, json
def profile(seed=42,days=14):
    r=random.Random(seed)
    return [(max(0,3*math.sin(math.pi*(h%24-6)/12))*r.uniform(.4,1), .4+(.8 if 18<=h%24<=23 else 0)+r.random()*.3) for h in range(days*24)]
def dispatch(rows,reserve=False,capacity=5):
    soc=capacity/2; unmet=spill=served=0; trace=[]
    for h,(solar,load) in enumerate(rows):
        direct=min(solar,load); surplus=solar-direct; deficit=load-direct
        charge=min(surplus,(capacity-soc)/.95,2)
        soc+=charge*.95; spill+=surplus-charge
        floor=capacity*.3 if reserve and 6<=h%24<18 else 0
        discharge=min(deficit,max(0,soc-floor)*.95,2)
        soc-=discharge/.95
        unmet+=deficit-discharge; served+=direct+discharge
        trace.append(soc)
    return dict(unmet_kwh=unmet,served_kwh=served,curtailed_kwh=spill,min_soc=min(trace),max_soc=max(trace))
def experiment():
    rows=profile()
    return {k:dispatch(rows,v) for k,v in [('greedy',False),('reserve_aware',True)]}
if __name__=='__main__': print(json.dumps(experiment(),indent=2))
