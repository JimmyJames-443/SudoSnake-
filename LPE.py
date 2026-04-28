import os, sys, subprocess, pwd

def s_run(cmd):
    try:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        out, _ = p.communicate(timeout=5)
        return p.returncode, out.decode(errors="ignore")
    except: return -1, ""

def audit():
    u = pwd.getpwuid(os.getuid()).pw_name
    print(f"[*] User: {u}")
    t_rc, _ = s_run(['sudo', '-n', '-v'])
    if t_rc == 0:
        print("[!] TOKEN DETECTED - Hijacking...")
        os.system('sudo /bin/bash')
        return
    l_rc, l_out = s_run(['sudo', '-l', '-n'])
    if "NOPASSWD" in l_out:
        print("[!] NOPASSWD found:")
        for line in l_out.splitlines():
            if 'NOPASSWD' in line.upper(): print(f"  -> {line.strip()}")
    groups = os.popen('groups').read().strip()
    if 'sudo' in groups or 'wheel' in groups:
        print(f"[+] User in privileged group: {groups}")
    v_rc, v_out = s_run(['sudo', '--version'])
    print(f"[*] {v_out.splitlines()[0] if v_out else 'Unknown'}")

if __name__ == "__main__":
    audit()
