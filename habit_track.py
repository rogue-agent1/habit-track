#!/usr/bin/env python3
"""habit_track - CLI habit tracker with streaks."""
import sys, json, os, datetime
DB=os.path.expanduser("~/.habits.json")
def load(): return json.load(open(DB)) if os.path.exists(DB) else {"habits":{}}
def save(data): json.dump(data,open(DB,"w"),indent=2)
def add_habit(name):
    d=load(); d["habits"][name]={"dates":[],"created":str(datetime.date.today())}; save(d)
    print(f"Added habit: {name}")
def check(name):
    d=load(); today=str(datetime.date.today())
    if name not in d["habits"]: print(f"Unknown: {name}"); return
    if today not in d["habits"][name]["dates"]:
        d["habits"][name]["dates"].append(today); save(d)
    print(f"✅ {name} checked for {today}")
def streak(dates):
    if not dates: return 0
    today=datetime.date.today(); count=0
    for i in range(365):
        day=str(today-datetime.timedelta(days=i))
        if day in dates: count+=1
        else: break
    return count
def status():
    d=load(); today=str(datetime.date.today())
    for name,info in d["habits"].items():
        done="✅" if today in info["dates"] else "⬜"
        s=streak(info["dates"]); total=len(info["dates"])
        fire="🔥" if s>=3 else ""
        print(f"  {done} {name:20s} streak: {s}d {fire} total: {total}")
if __name__=="__main__":
    if len(sys.argv)<2: status(); sys.exit(0)
    cmd=sys.argv[1]
    if cmd=="add": add_habit(" ".join(sys.argv[2:]))
    elif cmd=="check": check(" ".join(sys.argv[2:]))
    elif cmd=="status": status()
    else: print("Usage: habit_track <add|check|status>")
