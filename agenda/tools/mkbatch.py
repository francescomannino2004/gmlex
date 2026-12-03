# python3 mkbatch.py id1 id2 ... -> prints batch writes for clarity rewrite: set notes (if_version from db2/notes) + quote updates for changed quiz items (versions from db2/quiz)
import json,sys,os,glob
SP='/tmp/claude-0/-home-user-gmlex/9701f911-1682-5db2-8380-7d99912ad823/scratchpad'
D=SP+'/word/db2'
def ver(col,i):
  f=f'{D}/{col}/{i}.json'
  if not os.path.exists(f): return None
  return VERS.get((col,i))
NV=json.loads(os.environ.get('NV','{}'));QV=json.loads(os.environ.get('QV','{}'))
VERS=json.load(open(SP+'/vers.json')) if os.path.exists(SP+'/vers.json') else {}
w=[]
for lid in sys.argv[1:]:
  nv=NV.get(lid)
  x={'op':'set','collection':'notes','doc_id':lid,'file_path':f'{SP}/up/{lid}/notes.json'}
  if nv: x['if_version']=nv
  w.append(x)
  for q in json.load(open(f'{SP}/out/{lid}.quiz.json')):
    qid=q['id'];old=f'{D}/quiz/{qid}.json'
    cur=json.load(open(old)) if os.path.exists(old) else None
    curd=cur.get('data',cur) if cur else None
    if curd is None:
      d={k:v for k,v in q.items() if k!='id'};d.update(courseId=lid.split('-')[0],lessonId=lid)
      w.append({'op':'set','collection':'quiz','doc_id':qid,'data':d})
    else:
      ch={k:q[k] for k in ('quote','chapter') if q.get(k)!=curd.get(k)}
      if ch: w.append({'op':'update','collection':'quiz','doc_id':qid,'data':ch,'if_version':QV.get(qid,1)})
print(json.dumps(w,ensure_ascii=False))
