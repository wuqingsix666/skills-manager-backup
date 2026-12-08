"""微信账号切换（本机 3 账号）：
用法: python switch_account.py 1|2|3
作用: 切换 ~/.wechat-cli 的活跃配置（all_keys.json + config.json）
前提: 各账号的 all_keys_accountN.json 已存在（用 extract_keys.py 生成）
"""
import json, os, shutil, sys

HOME = os.path.expanduser("~/.wechat-cli")
ACCOUNTS = {
    "1": {"db": r"E:/微信/xwechat_files/wxid_32ebc6ww7zh122_5d5c/db_storage", "key": "all_keys_account1.json"},
    "2": {"db": r"E:/微信/xwechat_files/wxid_hgsqppf2wc0022_4ddd/db_storage", "key": "all_keys_account2.json"},
    "3": {"db": r"E:/微信/xwechat_files/wxid_r5y285z5zj5d22_1952/db_storage", "key": "all_keys_account3.json"},
}

def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ACCOUNTS:
        print("用法: python switch_account.py 1|2|3")
        print("已配置: " + ", ".join(a for a, v in ACCOUNTS.items() if os.path.exists(os.path.join(HOME, v["key"]))))
        return 1
    n = sys.argv[1]
    cfg = ACCOUNTS[n]
    key_src = os.path.join(HOME, cfg["key"])
    if not os.path.exists(key_src):
        print(f"[!] {cfg['key']} 不存在，先运行 extract_keys.py 提取该账号密钥")
        return 1
    shutil.copy(key_src, os.path.join(HOME, "all_keys.json"))
    with open(os.path.join(HOME, "config.json"), "w", encoding="utf-8") as f:
        json.dump({"db_dir": cfg["db"]}, f, indent=2, ensure_ascii=False)
    print(f"[+] 已切换到账号{n}: {cfg['db']}")

if __name__ == "__main__":
    sys.exit(main())
