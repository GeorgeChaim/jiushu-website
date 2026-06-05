# -*- coding: utf-8 -*-
import os, sys, json, re, csv, time, random, urllib.parse, urllib.request, ssl
from datetime import datetime

PRODUCTS = ["data cable","medical cable","EV cable","industrial cable","charging pile cable","sensor cable","USB C cable","robot control cable"]
INDUSTRIES = ["medical device","medical equipment","hospital","industrial automation","robotics","EV","electric vehicle","solar","photovoltaic","consumer electronics"]

class GoogleSearch:
    def __init__(self):
        self.ctx = ssl.create_default_context(); self.ctx.check_hostname = False; self.ctx.verify_mode = ssl.CERT_NONE
        self.agents = ["Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/125.0.0.0","Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:126.0) Gecko/20100101 Firefox/126.0"]
    def search(self, query, num=15):
        results=[]; seen=set()
        for start in range(0,num,10):
            url="https://www.google.com/search?q="+urllib.parse.quote(query)+"&start="+str(start)
            try:
                req=urllib.request.Request(url,headers={"User-Agent":random.choice(self.agents),"Accept-Language":"en-US,en;q=0.9"})
                with urllib.request.urlopen(req,timeout=10,context=self.ctx) as r: html=r.read().decode("utf-8",errors="replace")
                for m in re.finditer(r'<a\s+href="/url\?q=([^"&]+)',html):
                    u=urllib.parse.unquote(m.group(1)).rstrip("/")
                    if u not in seen and not any(s in u for s in ["google.com","youtube.com","support.google"]):
                        seen.add(u); results.append({"url":u,"query":query})
            except: pass
            if start+10<num: time.sleep(random.uniform(1.5,3))
        return results[:num]

class EmailFinder:
    @staticmethod
    def extract(text):
        emails=list(set(re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",text)))
        return [e for e in emails if not any(s in e.lower() for s in ["example.com","test.com","noreply","no-reply","donotreply"])]
    @staticmethod
    def crawl(url,timeout=8):
        try:
            ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
            req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/125.0.0.0"})
            with urllib.request.urlopen(req,timeout=timeout,context=ctx) as r: html=r.read().decode("utf-8",errors="replace")
            emails=EmailFinder.extract(html)
            for p in ["/contact","/contact-us","/about"]:
                try:
                    cu=url.rstrip("/")+p; cr=urllib.request.Request(cu,headers={"User-Agent":"Mozilla/5.0"})
                    with urllib.request.urlopen(cr,timeout=4,context=ctx) as cr2: emails.extend(EmailFinder.extract(cr2.read().decode("utf-8",errors="replace")))
                except: pass
                time.sleep(0.3)
            return list(set(emails))
        except: return []

class ClientDB:
    def __init__(self,db_dir=None):
        if db_dir is None: db_dir=os.path.join(os.path.dirname(__file__),"clients")
        os.makedirs(db_dir,exist_ok=True)
        self.json_path=os.path.join(db_dir,"clients.json"); self.csv_path=os.path.join(db_dir,"clients.csv")
        self._load()
    def _load(self):
        if os.path.exists(self.json_path): self.clients=json.load(open(self.json_path,"r",encoding="utf-8"))
        else: self.clients=[]
    def save(self):
        json.dump(self.clients,open(self.json_path,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
        self._export_csv()
    def _export_csv(self):
        if not self.clients: return
        fields=["company","website","industry","country","emails","contact_person","source","query","notes","status","date_found"]
        with open(self.csv_path,"w",encoding="utf-8-sig",newline="") as f:
            w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
            for c in self.clients:
                row={k:c.get(k,"") for k in fields}
                if isinstance(row.get("emails"),list): row["emails"]="; ".join(row["emails"])
                w.writerow(row)
    def add(self,info):
        for existing in self.clients:
            if existing.get("website") and info.get("website") and existing["website"].rstrip("/")==info["website"].rstrip("/"):
                for k,v in info.items():
                    if v and not existing.get(k): existing[k]=v
                self.save(); return False
        if "date_found" not in info: info["date_found"]=datetime.now().strftime("%Y-%m-%d %H:%M")
        if "status" not in info: info["status"]="new"
        self.clients.append(info); self.save(); return True
    def stats(self):
        return {"total":len(self.clients),"with_email":sum(1 for c in self.clients if c.get("emails")),"new":sum(1 for c in self.clients if c.get("status")=="new")}

class Hunter:
    def __init__(self):
        self.db=ClientDB(); self.google=GoogleSearch()
    def search_industry(self,industry,country=None,limit=15):
        ar=[]; seen=set()
        for q in [industry+" company", industry+" manufacturer", industry+" distributor"]:
            if country: q+=" "+country
            for r in self.google.search(q,limit):
                if r["url"] not in seen: seen.add(r["url"]); r["query"]=q; ar.append(r)
            if len(ar)>=limit: break
            time.sleep(1)
        return ar[:limit]
    def search_product(self,product,country=None,limit=15):
        ar=[]; seen=set()
        for q in ['"'+product+'" buyer', '"'+product+'" importer', '"'+product+'" distributor', '"'+product+'" wholesale']:
            if country: q+=" "+country
            for r in self.google.search(q,limit):
                if r["url"] not in seen: seen.add(r["url"]); r["query"]=q; ar.append(r)
            if len(ar)>=limit: break
            time.sleep(random.uniform(2,4))
        return ar[:limit]
    def enrich(self,results,max_items=15):
        enriched=[]
        for i,item in enumerate(results[:max_items]):
            emails=EmailFinder.crawl(item["url"])
            enriched.append({"company":"","website":item["url"],"emails":emails,"source":"google","query":item.get("query","")})
            if i<max_items-1: time.sleep(random.uniform(1,2))
        return enriched
    def save_results(self,enriched):
        added=0
        for item in enriched:
            ci={"company":"","website":item["website"],"emails":item["emails"],"industry":"","country":"","contact_person":"","source":"google","query":item.get("query",""),"notes":"","status":"new"}
            u=ci["website"]
            for d,c in [(".de","Germany"),(".co.uk","UK"),(".fr","France"),(".jp","Japan"),(".au","Australia"),(".it","Italy"),(".br","Brazil"),(".ca","Canada")]:
                if d in u: ci["country"]=c; break
            if self.db.add(ci): added+=1
        return added

def banner():
    print();print("="*56);print("  Jiushu Client Hunter v1.0");print("="*56)

def main():
    hunter=Hunter()
    while True:
        banner()
        s=hunter.db.stats()
        print(f"  DB: {s['total']} clients | {s['with_email']} with email | {s['new']} new")
        print();print("  1. Search All (Recommended)");print("  2. Search by Product");print("  3. Search by Industry+Country")
        print("  4. Extract Emails from URL");print("  5. Stats");print("  6. Export CSV");print("  7. Email Templates")
        print("  8. Quick Search: USA/Germany/Japan/UK");print("  0. Exit");print()
        c=input("  [0-8]: ").strip()
        if c=="1":
            p_in=input("  Products (comma, ENTER=default): ").strip()
            co_in=input("  Countries (comma, ENTER=USA,Germany,UK,Japan): ").strip()
            p_list=[x.strip() for x in p_in.split(",")] if p_in else PRODUCTS[:4]
            co_list=[x.strip() for x in co_in.split(",")] if co_in else ["USA","Germany","UK","Japan"]
            total=0
            for prod in p_list:
                for country in co_list:
                    print(f"  >>> {prod} | {country}")
                    total+=hunter.save_results(hunter.enrich(hunter.search_product(prod,country,8),5))
                    time.sleep(random.uniform(2,3))
            for ind in INDUSTRIES[:4]:
                for country in co_list[:2]:
                    print(f"  >>> {ind} | {country}")
                    total+=hunter.save_results(hunter.enrich(hunter.search_industry(ind,country,5),3))
                    time.sleep(random.uniform(2,3))
            print(f"  Done! Added: {total}")
        elif c=="2":
            kw=input("  Product: ").strip(); co=input("  Country: ").strip()
            r=hunter.search_product(kw,co if co else None,15); print(f"  Found {len(r)}")
            print(f"  Added: {hunter.save_results(hunter.enrich(r,10))}")
        elif c=="3":
            ind=input("  Industry: ").strip(); co=input("  Country: ").strip()
            r=hunter.search_industry(ind,co if co else None,15)
            print(f"  Added: {hunter.save_results(hunter.enrich(r,10))}")
        elif c=="4":
            print("  URLs (one per line, empty to stop):")
            while True:
                u=input("  URL: ").strip()
                if not u: break
                emails=EmailFinder.crawl(u)
                print(f"  Found: {', '.join(emails) if emails else 'None'}"); hunter.db.add({"website":u,"emails":emails,"source":"manual"})
        elif c=="5":
            s=hunter.db.stats(); print(f"  Total: {s['total']} | With email: {s['with_email']} | New: {s['new']}")
        elif c=="6":
            print(f"  CSV: {hunter.db.csv_path}")
        elif c=="7":
            tf=os.path.join(os.path.dirname(__file__),"client_hunter","email_templates.json")
            if os.path.exists(tf):
                with open(tf,"r",encoding="utf-8") as f: tmpls=json.load(f)
                for k,t in tmpls.items():
                    print();print(f"  [{k}] {t['name']}");print(f"  Subject: {t.get('subject','N/A')}")
                    for line in t["body"].split("\n"): print("    "+line)
                    input("  [Enter]")
        elif c=="8":
            print("  1. USA");print("  2. Germany");print("  3. Japan");print("  4. UK")
            m=input("  [1-4]: ").strip()
            mc={"1":"USA","2":"Germany","3":"Japan","4":"UK"}
            mi={"1":["medical device","3C electronics","EV"],"2":["industrial automation","robotics"],"3":["medical device","electronics"],"4":["medical device","consumer electronics"]}
            mk=mc.get(m,"USA")
            for ind in mi.get(m,["medical device"]):
                print(f"  {ind} in {mk}...")
                hunter.save_results(hunter.enrich(hunter.search_industry(ind,mk,8),4))
                time.sleep(2)
            s=hunter.db.stats(); print(f"  DB now: {s['total']} clients")
        elif c=="0":
            print();print("  Thank you! Good luck!");print();break
        else: print("  Invalid")

if __name__=="__main__":
    main()
