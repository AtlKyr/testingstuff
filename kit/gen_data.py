import re, sys
def gen(prev_n, n, defaults, new_section):
    src = open(f'/home/claude/short/ep{prev_n}/s{prev_n}_data.py').read()
    marker = f'# ---- #{prev_n}:'
    head = src.split(marker)[0]
    head = head.replace(f'final_mix_{prev_n}', f'final_mix_{n}').replace(f'results{prev_n}', f'results{n}').replace(f'sim{prev_n}', f'sim{n}')
    tail = src[src.index('for _k in ('):]
    m = re.search(r'\nT = dict\((.*?)\)\nT\["rev1"\]', src, re.S).group(1)
    keys = re.findall(r'(\w+)=wi\(', m)
    keys += re.findall(r'T\["(\w+)"\]\s*=', src[src.index('\nT = dict('):src.index('for _k in (')])
    loop = "for _k in (" + ",".join(repr(k) for k in sorted(set(keys))) + "):\n    T.setdefault(_k, 0.0)\n"
    open(f'/home/claude/short/ep{n}/s{n}_data.py', 'w').write(head + f'# ---- #{prev_n} defaults (chained scene code)\n' + defaults + '\n' + new_section + '\n' + tail + loop)
