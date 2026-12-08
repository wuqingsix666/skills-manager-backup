import glob, hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wcdb_key_tool_windows import collect_db_files, verify_enc_key

DB2 = r"D:/WeChat/xwechat_files/wxid_sjn3l0z8xvmv22_adc9/db_storage"
db2, s2 = collect_db_files(DB2)
p2 = {s: p1 for _r,_p,_z,s,p1 in db2}
rel_by_salt = {s: r for r,_p,_z,s,_p1 in db2}
print(f"account2 db files: {len(db2)}, salts: {len(s2)}")

hex_re = re.compile(rb"[xX]'([0-9a-fA-F]{64,192})'")
cands=set()
for fn in glob.glob(r"C:/Users/admin/AppData/Local/Temp/config_dump/*.bin"):
    blob=open(fn,"rb").read()
    for m in hex_re.finditer(blob): cands.add(m.group(1).decode().lower())
    for m in re.finditer(rb"([0-9a-fA-F]{64,192})",blob): cands.add(m.group(1).decode().lower())

found = {}  # salt_hex -> enc_key_hex
for c in cands:
    b=bytes.fromhex(c)
    if len(b)<32: continue
    for start_key in (0, 16):
        if start_key+32>len(b): continue
        k=b[start_key:start_key+32]
        for s in s2:
            if s in found: continue
            if verify_enc_key(k, p2[s]):
                found[s]=k.hex()
                print(f"  [OK] {rel_by_salt[s]}  salt={s}  key={k.hex()[:16]}...")

print(f"\nmatched {len(found)}/{len(s2)} salts")
missing=[s for s in s2 if s not in found]
for s in missing:
    print(f"  MISSING: {rel_by_salt[s]} salt={s}")

# 生成 wechat-cli all_keys.json
result={}
for rel,_p,_z,s,_p1 in db2:
    if s in found:
        result[rel]={"enc_key":found[s],"salt":s,"size_mb":round(_z/1024/1024,1)}
out_dir=os.path.expanduser("~/.wechat-cli")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir,"all_keys.json"),"w",encoding="utf-8") as f:
    json.dump(result,f,indent=2,ensure_ascii=False)
with open(os.path.join(out_dir,"config.json"),"w",encoding="utf-8") as f:
    json.dump({"db_dir":DB2},f,indent=2,ensure_ascii=False)
print(f"\nall_keys.json written: {len(result)} keys -> {out_dir}")
