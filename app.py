import argparse,re,pathlib,json

def audit(text):
    checks={'ssh-v2':r'^ip ssh version 2$', 'enable-secret':r'^enable secret .+', 'password-encryption':r'^service password-encryption$', 'local-user':r'^username .+ secret .+'}
    results={name:bool(re.search(pattern,text,re.M)) for name,pattern in checks.items()}
    blocks=re.findall(r'^line vty[^\n]*\n((?:[ \t].*\n?)*)',text,re.M)
    results['vty-ssh-only']=bool(blocks) and all(re.search(r'^\s*transport input ssh\s*$',b,re.M) for b in blocks)
    results['vty-local-auth']=bool(blocks) and all(re.search(r'^\s*login local\s*$',b,re.M) for b in blocks)
    return results
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('config');a=p.parse_args();r=audit(pathlib.Path(a.config).read_text());print(json.dumps(r,indent=2));raise SystemExit(0 if all(r.values()) else 1)
