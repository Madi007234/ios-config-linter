import re
RULES=[
 ("SSH_V2","high",r"^ip ssh version 2$","Use SSH version 2."),
 ("HTTP_DISABLED","medium",r"^no ip http server$","Disable plaintext HTTP if not needed."),
 ("LOGGING","medium",r"^logging (host )?\S+","Configure a trusted log destination."),
 ("SECRET","high",r"^enable secret \S+","Use a protected enable secret; never share credentials.")
]
def analyze(data):
    rows=[];seen=set()
    for device in data["devices"]:
        name=device["name"];config=device["config"]
        if name in seen or not isinstance(config,str):raise ValueError("Duplicate device or invalid config")
        seen.add(name);lines=[l.rstrip() for l in config.splitlines()];clean="\n".join(lines)
        def add(rule,severity,ok,recommendation):
            rows.append({"device":name,"rule":rule,"severity":severity,"status":"PASS" if ok else "REVIEW","recommendation":recommendation})
        for rule,severity,pattern,fix in RULES:add(rule,severity,bool(re.search(pattern,clean,re.M)),fix)
        blocks=re.findall(r"^line vty[^\n]*\n((?:[ \t].*\n?)*)",clean,re.M)
        add("VTY_SSH_ONLY","high",bool(blocks) and all(re.search(r"^\s*transport input ssh\s*$",b,re.M) for b in blocks),"Allow only SSH on all VTY ranges.")
        add("VTY_AUTH","high",bool(blocks) and all(re.search(r"^\s*login (local|authentication \S+)\s*$",b,re.M) for b in blocks),"Configure local or approved AAA authentication.")
        add("SNMP_COMMUNITY","high",not bool(re.search(r"^snmp-server community ",clean,re.M)),"Prefer approved SNMPv3 policy; review legacy community configuration.")
    actionable=sum(r["status"]=="REVIEW" for r in rows)
    return {"summary":"Heuristic configuration review; raw configuration content is never included in output.","rows":rows,"metrics":{"devices_requiring_review":len({row["device"] for row in rows if row["status"]=="REVIEW"}),"devices":len(seen),"checks":len(rows),"review":actionable},"actionable":actionable}
