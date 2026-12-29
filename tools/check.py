#!/usr/bin/env python3
"""教學品質檢查：python tools/check.py <課程>
只能抓結構問題。內容對不對、好不好懂，仍要人看。"""
import sys,re
from common import *
def check(d):
    E=[];W=[];B=d['beats'];bad=lambda b,m:E.append(f"[{b['id']}] {m}");warn=lambda b,m:W.append(f"[{b['id']}] {m}")
    steps=[(b,s) for b in B for s in b['steps']];of=lambda k:[(b,s) for b,s in steps if s['kind']==k]
    def texts(s):
        yield s['t']
        for f in('done','after','none','model'):
            if f in s: yield s[f]['t']
        for x in s.get('lines',[]): yield x['t']
        for o in s.get('opts',[]):
            yield o['t']
            if 're' in o: yield o['re']
        if 'why' in s: yield s['why']
    first=B[0]
    # 1 hook：先有謎題，最後要還
    if not any(s['kind']=='predict' for s in first['steps']): bad(first,'第一段沒有讓學生先猜（predict）')
    keys={s['key'] for _,s in of('predict')};back={s['key'] for _,s in of('reveal')}
    for k in keys-back: E.append(f'謎題 {k} 開了沒有收（缺 reveal）')
    # 2 畫面先於符號
    seen=False
    for b,s in steps:
        if s['kind'] in('do','feel'): seen=True
        if not seen and (s['kind']=='eq' or any('$' in t for t in texts(s))): bad(b,'學生還沒動手操作畫面，就先出現符號');break
    # 3 誠實推導
    for b,s in of('eq'):
        if len(s.get('why',''))<6: bad(b,f"公式沒有說明理由：{s['eq']}")
    if of('eq') and not any(re.search('適用|假設|近似|超過|範圍',s.get('why','')+s['t']) for _,s in of('eq')): E.append('推導從頭到尾沒有交代假設或適用範圍')
    for b,s in steps:
        for t in texts(s):
            m=re.search('顯然|易知|不難看出|眾所周知|同理可得|很簡單|讀者自證',t)
            if m: bad(b,f'出現「{m[0]}」：{t}')
    # 4 全景地圖
    if not any(b.get('scene')=='map' for b in B): E.append('沒有全景地圖段落（scene: map）')
    # 5 點名
    calls=of('call')+of('listen')
    if len(calls)<4: E.append(f'點名和聽力題只有 {len(calls)} 題，至少要 4 題')
    if not of('mate'): W.append('沒有同學說錯話的橋段，學生少了挑錯的機會')
    for b,s in calls:
        ok=[o for o in s['opts'] if o.get('ok')];no=[o for o in s['opts'] if not o.get('ok')]
        if len(ok)!=1: bad(b,f"要剛好一個正解：{s['t']}");continue
        if len({o['re'] for o in s['opts']})<len(s['opts']): bad(b,f"不同答案共用同一句回應：{s['t']}")
        for o in no:
            if len(o['re'])<18: bad(b,f"錯誤選項「{o['t']}」的回應太短，沒有針對迷思")
        if len(ok[0]['t'])>1.7*max(len(o['t']) for o in no): warn(b,f"正解明顯比較長，容易被猜到：{s['t']}")
    if not of('open') or steps[-1][0] is not of('open')[-1][0]: E.append('最後一段沒有換學生當老師（open）')
    # 6 五官：每種感官都要對應到一個量，而且有題目驗收
    titles={b['title'] for b in B}
    for x in d.get('senses',[]):
        if not x.get('means'): E.append('有感官設計沒說明代表什麼')
        if x.get('checked_by') not in titles: E.append(f"感官「{x.get('means')}」沒有指定驗收段落（checked_by 要填段落標題）")
    if not d.get('senses'): E.append('沒有登記感官設計（senses）')
    # 7 節奏與份量
    run=0
    for b,s in steps:
        if not b.get('src'): bad(b,'沒有註明依據（src）')
        t=s['t'];n=len(plain(t))
        if s['kind'] in('say','eq'):
            run+=n
            if run>270: warn(b,f'老師連續講了大約 {run/4.5:.0f} 秒沒有互動');run=0
        else: run=0
        for t in texts(s):
            if len(plain(t))>85: warn(b,f'一句太長（{len(plain(t))} 字）：{t[:24]}…')
    return E,W,len(calls)
if __name__=='__main__':
    d,L=load(sys.argv[1]);E,W,n=check(d)
    for x in E: print('要修  ',x)
    for x in W: print('留意  ',x)
    print(f"{len(d['beats'])} 段，{n} 題點名與聽力，{len(L)} 句旁白。",'結構檢查通過' if not E else f'{len(E)} 項要修');sys.exit(bool(E))
