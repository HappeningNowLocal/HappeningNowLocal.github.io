# Free Nominatim geocoder (1 req/sec, cached). Fills in lat/lng ONLY for events missing them. Never touches existing (hand-set) coordinates; only rewrites a city file if it added something.
import json,glob,time,urllib.request,urllib.parse,math,os,re
D=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data')
UA={"User-Agent":"HappeningNowLocal/1.0 (happeningnowlocal@gmail.com)"}
cache_f=os.environ.get('HNL_GEO_CACHE','/workspace/hnl-geo/cache.json');cache=json.load(open(cache_f)) if os.path.exists(cache_f) else {}
def q(s):
  if s in cache: return cache[s]
  time.sleep(1.1)
  try:r=json.load(urllib.request.urlopen(urllib.request.Request("https://nominatim.openstreetmap.org/search?"+urllib.parse.urlencode({"q":s,"format":"json","limit":1,"countrycodes":"us"}),headers=UA),timeout=20))
  except Exception as e: print("ERR",s,e);return None
  cache[s]=[float(r[0]["lat"]),float(r[0]["lon"])] if r else None
  json.dump(cache,open(cache_f,"w"));return cache[s]
def km(a,b):return math.hypot((a[0]-b[0])*111,(a[1]-b[1])*111*math.cos(math.radians(a[0])))
names={c["id"]:c["name"] for c in json.load(open(D+'/cities.json'))["cities"]}
miss=[]
for f in sorted(glob.glob(D+'/*.json')):
  cid=os.path.basename(f)[:-5]
  if cid=="cities":continue
  j=json.load(open(f));cn=names[cid];cc=j.get("center") or q(cn);j["center"]=cc;changed=False
  for e in j["events"]:
    if e.get("lat") is not None and e.get("lng") is not None:continue
    p=e["place"];parts=[x.strip() for x in p.split(",")]
    cands=[p+", "+cn if cn.split(",")[0] not in p else p+", "+cn.split(", ")[1]]
    addr=[x for x in parts if re.match(r"^\d+ ",x)]
    if addr:cands.insert(0,addr[0]+", "+cn)
    if len(parts)>1:cands.append(parts[0]+", "+cn)
    cands.append(re.sub(r"\(.*?\)","",parts[0]).strip()+", "+cn.split(", ")[1])
    got=None
    for c in dict.fromkeys(cands):
      r=q(c)
      if r and km(r,cc)<80:got=r;break
    if got:e["lat"],e["lng"]=round(got[0],5),round(got[1],5);changed=True;print("ADDED",cid,e["id"],got)
    else:miss.append((cid,e["id"],p))
  if changed or "center" not in json.load(open(f)):json.dump(j,open(f,"w"),indent=1,ensure_ascii=False);open(f,'a').write('\n')
print("MISSING",len(miss));[print(m) for m in miss]
