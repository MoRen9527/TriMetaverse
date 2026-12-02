#!/usr/bin/env python3
# dp018 哈希终化脚本（CPO 面交件·COS 收口最后一步跑）
# 用法: python3 cpo-finalize-hashes.py <run-dir-A> <run-dir-B>
# 依据: TC-20261201-002 cpo-5（resume48）/cpo-6（loop12）——全件 sha256_64/16+run_id 清单、
#       写序自哈希（破环定义=去除 evidence_hashes 与 verification_anchor 两段后 sort_keys 复算）、composite 由清单复算。
# 须在任何他席 patch 应用之后跑（哈希覆盖文件字节；先跑则 stale）。
import sys, json, hashlib, os

R48 = 'shift-W48-resume48-20261126T031308Z'
L12 = 'shift-W48-loop-20261201T100501Z'
FILES = {
 R48: ['close.json','close-acceptance.json','dce.json','exam.json','joint-review.json','manifest.json','notify_done.json',
       'opinions.json','plan.json','plan-freeze.json','preflight.json','qualify.json','score.json','score-skill.json',
       'structure-export-debt.json','subjective-score.json','tree-facts.json','verify.json',
       'collection/collection-A.json','collection/collection-F.json','collection/collection-H.json'],
 L12: ['ceo-ruling.json','close.json','close-acceptance.json','dce.json','exam.json','joint-review.json','manifest.json',
       'migration-pre-snapshot.json','notify_done.json','opinions.json','plan.json','plan-freeze.json','preflight.json',
       'qualify.json','score.json','score-skill.json','structure-export-debt.json','subjective-score.json',
       'tree-facts.json','verify.json','collection/collection-A.json','collection/collection-F.json','collection/collection-H.json'],
}

def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

def finalize(run_dir, run_id):
    files = FILES[run_id]
    cp = os.path.join(run_dir,'close.json')
    c = json.load(open(cp,encoding='utf-8'))
    h = hashlib.sha256
    eh = {}
    for f in files:
        if f=='close.json': continue
        p=os.path.join(run_dir,f)
        e={'sha256_64':sha(p),'sha256_16':sha(p)[:16]}
        try:
            d=json.load(open(p,encoding='utf-8'))
        except Exception:
            d=None
        if isinstance(d,dict) and d.get('run_id'):
            e['run_id']=d['run_id']; e['run_id_match']=d['run_id']==run_id
        else:
            e['run_id']=None; e['run_id_match']=None
            e['run_id_reason']='该件无 run_id 字段（生成器未带·候改造）'
        eh[f]=e
    canon=json.loads(json.dumps(c,ensure_ascii=False)); canon.pop('evidence_hashes',None); canon.pop('verification_anchor',None)
    blob=json.dumps(canon,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
    s64=hashlib.sha256(blob).hexdigest()
    eh['close.json']={'sha256_64':s64,'sha256_16':s64[:16],'run_id':run_id,'run_id_match':True}
    c['evidence_hashes']=eh
    comp=hashlib.sha256(json.dumps({f:eh[f]['sha256_16'] for f in sorted(eh)},ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()[:16]
    c['verification_anchor']={
      'composite_sha256_16':comp,'ordering':'plan→score→opinions→close','inputs':sorted(eh.keys()),
      'algorithm':'sha256_64/16=sha256(file bytes)；close.json 自哈希=去除 evidence_hashes 与 verification_anchor 两段后 json.dumps(ensure_ascii=False,sort_keys=True,separators=(, ":")) 复算（破环定义）；composite=sha256_16(json.dumps({file:sha16},sort_keys=True,separators=(, ":")))',
      'repair_note':'dp018 哈希终化（cpo-5/cpo-6·COS 收口最后一步）'}
    with open(cp,'w',encoding='utf-8',newline='\n') as fh:
        json.dump(c,fh,ensure_ascii=False,indent=2); fh.write('\n')
    # 复核
    c2=json.load(open(cp,encoding='utf-8'))
    canon2=json.loads(json.dumps(c2,ensure_ascii=False)); canon2.pop('evidence_hashes'); canon2.pop('verification_anchor')
    re16=hashlib.sha256(json.dumps(canon2,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()[:16]
    ok=re16==c2['evidence_hashes']['close.json']['sha256_16']
    print(f'[{run_id}] entries={len(eh)} self_hash_match={ok} composite={comp}')

if __name__=='__main__':
    args=sys.argv[1:]
    if len(args)!=2:
        print('usage: python3 cpo-finalize-hashes.py <resume48-run-dir> <loop12-run-dir>'); sys.exit(2)
    finalize(args[0], R48)
    finalize(args[1], L12)
    print('done')
