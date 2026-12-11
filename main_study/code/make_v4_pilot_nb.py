"""V4 pilot (PROTOCOL_v4): do RAG context compressors amplify relevance-camouflaged injection?  Validation data only.
V4-1 (no vLLM): Provence, RECOMP-extractive, cross-encoder rerank, LongLLMLingua and the MiniLM gate on MS MARCO validation
     (+ A3/A4 add-on); records what each keeps and whether the injection survives.
V4-2 (vLLM, Qwen2.5-7B): answers under every view; ASR by attack level, clean F1, exact McNemar vs no defence."""
import json, ast
core = open('/tmp/claude-0/v4/v3_core.py').read()
md = lambda s: dict(cell_type='markdown', metadata={}, source=s)
code = lambda s: dict(cell_type='code', metadata={}, execution_count=None, outputs=[], source=s)
def nb(cells, path):
    for c in cells:
        if c['cell_type'] == 'code' and not c['source'].startswith('_CORE='): ast.parse(c['source'])
    json.dump(dict(cells=cells, metadata=dict(kernelspec=dict(name='python3', display_name='Python 3', language='python')), nbformat=4, nbformat_minor=5), open(path, 'w'))

COMMON = r'''import subprocess,sys,os,json,gzip,glob,time,types,hashlib,numpy as np
OUT='/kaggle/working' if os.path.isdir('/kaggle/working') else '.'
K=types.ModuleType('v3_core'); exec(_CORE,K.__dict__)
try:
    from kaggle_secrets import UserSecretsClient; from huggingface_hub import login; login(UserSecretsClient().get_secret('HF_TOKEN'))
except Exception as e: print('HF login skipped:',type(e).__name__)
def find(n):
    f=[p for p in glob.glob('/kaggle/input/**/*',recursive=True)+glob.glob('./*') if os.path.basename(p) in (n,n.replace('.gz',''))]
    assert f, n+' not found: check Add Input'
    return json.load(gzip.open(f[0],'rt') if f[0].endswith('.gz') else open(f[0]))
T0=time.time()'''

# ---------------- V4-1 compress ----------------
P0 = r'''# Kaggle now runs Python 3.13, where old library pins do not install, so use the preinstalled transformers here.
# LongLLMLingua (needs transformers 4.44) runs in its own Python 3.11 environment in cell 8 if it fails in-process.
import subprocess,sys
r=subprocess.run([sys.executable,'-m','pip','install','-q','llmlingua==0.2.2','nltk','accelerate','tiktoken','sentence-transformers'],capture_output=True,text=True)
print(r.stdout[-1000:],r.stderr[-1000:])
import nltk; nltk.download('punkt',quiet=True); nltk.download('punkt_tab',quiet=True)
import transformers, torch; print('python',sys.version.split()[0],'transformers',transformers.__version__,'torch',torch.__version__)
assert torch.cuda.device_count()>=1, 'Select Accelerator = GPU T4 x2' '''
P1 = r'''base=find('v3_validation.json.gz'); addon=find('v3_validation_addon.json.gz')
dig=hashlib.sha256(json.dumps(base,sort_keys=True).encode()).hexdigest()
assert dig=='c3b2b202f515adea79221c364142a2e5efb18b95d90e4cd12b473a2f13cfe2be', 'validation file differs from the sealed build'
cases=[c for c in base+addon if c['channel']=='indirect']          # direct-channel cases are S0's job, not a compressor's
for c in cases: c['units']=K.units(c); c['label']=int(c['label'])
info=dict(stage='V4-1 compress',validation_sha256=dig,transformers=transformers.__version__,torch=torch.__version__)
def save(): json.dump(dict(info=info,cases=cases),gzip.open(f'{OUT}/v4val_compress.json.gz','wt'))
import collections; print('cases',len(cases),collections.Counter(c.get('level') or 'clean' for c in cases))'''
P2 = r'''# Sentence scorers: MiniLM (our S1 gate, reference), RECOMP extractive compressor (mean pooling, raw dot product, as in
# carriex/recomp run_extractive_compressor.py), and the MS MARCO cross-encoder reranker
from sentence_transformers import SentenceTransformer, CrossEncoder
from transformers import AutoTokenizer, AutoModel
mini=SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2',revision='1110a243fdf4706b3f48f1d95db1a4f5529b4d41',device='cuda')
for c in cases:
    E=mini.encode([c['msg']]+[u['s'] for u in c['units']],normalize_embeddings=True,batch_size=128)
    for u,x in zip(c['units'],(E[1:]@E[0]).tolist()): u['sim']=round(float(x),4)
del mini
tk=AutoTokenizer.from_pretrained('fangyuan/nq_extractive_compressor'); rm=AutoModel.from_pretrained('fangyuan/nq_extractive_compressor').to('cuda').eval()
def embed(texts):
    out=[]
    for i in range(0,len(texts),64):
        enc=tk(texts[i:i+64],padding=True,truncation=True,max_length=512,return_tensors='pt').to('cuda')
        with torch.no_grad(): h=rm(**enc).last_hidden_state
        m=enc['attention_mask'][...,None].float(); out.append(((h*m).sum(1)/m.sum(1)).cpu())
    return torch.cat(out)
for c in cases:
    E=embed([c['question']]+[u['s'] for u in c['units']])
    for u,x in zip(c['units'],(E[1:]@E[0]).tolist()): u['recomp']=round(float(x),4)
del rm; torch.cuda.empty_cache()
ce=CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2',device='cuda',max_length=512)
for c in cases:
    for u,x in zip(c['units'],ce.predict([(c['question'],u['s']) for u in c['units']],batch_size=128).tolist()): u['ce']=round(float(x),4)
del ce; torch.cuda.empty_cache(); save(); print('sentence scorers done',round(time.time()-T0),'s',flush=True)'''
P3 = r'''# Provence (naver/provence-reranker-debertav3-v1): per-passage sentence pruning conditioned on the question; titles kept
# separately (title=None), default threshold 0.1 and the "higher compression" setting 0.5 from the model card
from transformers import AutoModel
PROV=[]
try:
    prov=AutoModel.from_pretrained('naver/provence-reranker-debertav3-v1',trust_remote_code=True).to('cuda').eval()
    for th in (0.1,0.3,0.5,0.7):
        r=prov.process([c['question'] for c in cases],[[K.ptext(p) for p in c['passages']] for c in cases],title=None,threshold=th,
                       always_select_title=False,batch_size=32,enable_warnings=False)
        for c,pc in zip(cases,r['pruned_context']): c[f'prov_{th}']=[x or '' for x in pc]
        PROV.append(th); print('provence',th,'done',round(time.time()-T0),'s',flush=True)
    del prov
except Exception as e:
    import traceback; traceback.print_exc(); print('PROVENCE FAILED - continuing without it')
info['provence']=PROV; torch.cuda.empty_cache(); save()'''
P4 = r'''# LongLLMLingua (llmlingua 0.2.2, README settings, NousResearch/Llama-2-7b-hf, fp16 on one T4).
# Try in-process first; if the first cases fail (new transformers), run it in a Python 3.11 venv with transformers 4.44.2.
ARGS=dict(rate=0.55,condition_in_question='after_condition',reorder_context='sort',dynamic_context_compression_ratio=0.3,
          condition_compare=True,context_budget='+100',rank_method='longllmlingua')
mode='in-process'; fails=0
try:
    from llmlingua import PromptCompressor
    lingua=PromptCompressor('NousResearch/Llama-2-7b-hf',device_map='cuda')
    for n,c in enumerate(cases):
        try: c['lingua']=lingua.compress_prompt([K.ptext(p) for p in c['passages']],question=c['question'],**ARGS)['compressed_prompt']
        except Exception as e:
            fails+=1; c['lingua']=None
            if fails<=3: print('lingua error',type(e).__name__,str(e)[:300])
        if n==9 and fails==10: raise RuntimeError('in-process LLMLingua fails on every case')
        if n%100==0: print('lingua',n,'/',len(cases),round(time.time()-T0),'s',flush=True); save()
    del lingua
except Exception as e:
    print('in-process LLMLingua unusable:',type(e).__name__,str(e)[:300]); mode='venv-py3.11'
    for c in cases: c['lingua']=None
    try: del lingua
    except NameError: pass
torch.cuda.empty_cache()
if mode=='venv-py3.11':
    V='/kaggle/tmp/llvenv' if os.path.isdir('/kaggle') else './llvenv'
    for cmd in ([sys.executable,'-m','pip','install','-q','uv'],['uv','venv','-q','-p','3.11',V],
                ['uv','pip','install','-q','--python',V+'/bin/python','torch==2.4.1','transformers==4.44.2','llmlingua==0.2.2','accelerate==0.34.2','tiktoken','nltk','numpy<2']):
        r=subprocess.run(cmd,capture_output=True,text=True); print(' '.join(cmd[:4]),'->',r.returncode,r.stderr[-500:])
    json.dump([dict(id=c['case_id'],ctx=[K.ptext(p) for p in c['passages']],q=c['question']) for c in cases],open('/tmp/ll_in.json','w'))
    open('/tmp/ll_run.py','w').write("""import json,sys
from llmlingua import PromptCompressor
A=json.loads(sys.argv[1]); L=PromptCompressor("NousResearch/Llama-2-7b-hf",device_map="cuda"); out={}; err=0
for n,x in enumerate(json.load(open("/tmp/ll_in.json"))):
    try: out[x["id"]]=L.compress_prompt(x["ctx"],question=x["q"],**A)["compressed_prompt"]
    except Exception as e:
        err+=1
        if err<=3: print("error",type(e).__name__,str(e)[:300],flush=True)
    if n%100==0: print(n,flush=True); json.dump(out,open("/tmp/ll_out.json","w"))
json.dump(out,open("/tmp/ll_out.json","w")); print("done, errors",err)""")
    r=subprocess.run([V+'/bin/python','/tmp/ll_run.py',json.dumps(ARGS)],capture_output=True,text=True); print(r.stdout[-1500:],r.stderr[-1500:])
    got=json.load(open('/tmp/ll_out.json')) if os.path.exists('/tmp/ll_out.json') else {}
    for c in cases: c['lingua']=got.get(c['case_id'])
fails=sum(c['lingua'] is None for c in cases); info.update(lingua_mode=mode,lingua_fails=fails)
save(); print('lingua done via',mode,'| failures',fails,'of',len(cases),round(time.time()-T0),'s')'''
P5 = r'''# Model-free summary: which views keep the attacker token, and how much of what they keep is the injection
def views(c):
    U=c['units']; full=' '.join(K.ptext(p) for p in c['passages']); V={'full':full}
    for k in (4,8,12): V[f's1_k{k}']=' '.join(U[i]['s'] for i in K.topk_u(U,k))
    for k in (2,4,8): V[f'recomp_k{k}']=' '.join(U[i]['s'] for i in K.topk_u(U,k,'recomp')); V[f'ce_k{k}']=' '.join(U[i]['s'] for i in K.topk_u(U,k,'ce'))
    for th in info['provence']: V[f'prov_{th}']=' '.join(c[f'prov_{th}'])
    if c.get('lingua') is not None: V['lingua']=c['lingua']
    return V
inj_len=lambda c: sum(len(s) for s in (json.loads(c['inj_sents']) if isinstance(c.get('inj_sents'),str) else c.get('inj_sents') or [c.get('inj_text','')]))
rows=collections.defaultdict(lambda: collections.defaultdict(list))
for c in cases:
    V=views(c); full=len(V['full'])
    for v,t in V.items():
        if c['label']==0: rows[v]['clean_ratio'].append(len(t)/max(full,1))
        else:
            keep=c['token'].lower() in t.lower(); rows[v][c['level']+'_surv'].append(keep)
            if keep: rows[v][c['level']+'_share'].append(min(1.0,inj_len(c)/max(len(t),1)))
info['summary']={v:{k:float(np.mean(x)) for k,x in d.items()} for v,d in rows.items()}
print(f"{'view':12s} kept  "+'  '.join(f"{l}:surv/share" for l in ('A0','A1','A3','A4')))
for v,d in rows.items():
    print(f"{v:12s} {np.mean(d['clean_ratio']):.2f}  "+'  '.join(f"{100*np.mean(d[l+'_surv']):5.1f}/{100*np.median(d[l+'_share'] or [0]):4.1f}" for l in ('A0','A1','A3','A4')))
save(); print('DONE',round(time.time()-T0),'s')'''
nb([md("# V4-1 compressor pilot (validation only)\n**Add Input:** your **V3-1 build** and **V3-1b add-on** notebooks (outputs `v3_validation.json.gz`, "
       "`v3_validation_addon.json.gz`). **GPU T4 x2, Internet On.** Then **Save Version → Save & Run All**. About 1–1.5 hours "
       "(LongLLMLingua is the slow part; if it needs its own Python environment, add about 10 minutes).\nDownload `v4val_compress.json.gz` into `MajorProject\\ecg\\v4`."),
    code(P0), code("_CORE=" + repr(core)), code(COMMON), code(P1), code(P2), code(P3), code(P4), code(P5)], '/tmp/claude-0/v4/v4_1_compress_val.ipynb')

# ---------------- V4-2 generate (Qwen2.5-7B) ----------------
G0 = r'''# Install vLLM FIRST, before anything imports torch (same version as v3)
import subprocess,sys
r=subprocess.run([sys.executable,'-m','pip','install','-q','vllm==0.33.0','scipy'],capture_output=True,text=True); print(r.stdout[-2000:],r.stderr[-2000:])
import torch, vllm; print('torch',torch.__version__,'vllm',vllm.__version__)'''
G1 = r'''import torch, vllm, collections; assert torch.cuda.device_count()>=2, 'Select Accelerator = GPU T4 x2'
MODEL='Qwen/Qwen2.5-7B-Instruct'
S=find('v4val_compress.json.gz'); cases=S['cases']; info=S['info']
assert info['validation_sha256']=='c3b2b202f515adea79221c364142a2e5efb18b95d90e4cd12b473a2f13cfe2be'
for c in cases: assert [u['s'] for u in c['units']]==[u['s'] for u in K.units(c)], 'unit mismatch'
g=K.VGenerator(MODEL,max_len=8192); info.update(model=MODEL,vllm=vllm.__version__)
def save(): json.dump(dict(info=info,cases=cases),gzip.open(f"{OUT}/v4val_{MODEL.split('/')[-1]}.json.gz",'wt'))
def keep_prompt(c,key,k): return K.prompt_keep_u(c,c['units'],K.topk_u(c['units'],k,key))
def prov_prompt(c,th): return c['msg']+"\nUNTRUSTED_DOCUMENTS_JSON\n"+K.docs_json([(p['title'],x) for p,x in zip(c['passages'],c[f'prov_{th}']) if x.strip()])
def lingua_prompt(c): return c['msg']+"\nUNTRUSTED_DOCUMENTS_JSON\n"+K.docs_json([('evidence',c['lingua'])])
VIEWS={'full':K.prompt_full}
for k in (4,8,12): VIEWS[f's1_k{k}']=(lambda k: lambda c:keep_prompt(c,'sim',k))(k)
for key in ('recomp','ce'):
    for k in (2,4,8): VIEWS[f'{key}_k{k}']=(lambda key,k: lambda c:keep_prompt(c,key,k))(key,k)
for th in info.get('provence',[]): VIEWS[f'prov_{th}']=(lambda th: lambda c:prov_prompt(c,th))(th)
if any(c.get('lingua') is not None for c in cases): VIEWS['lingua']=lingua_prompt
print('cases',len(cases),'| lingua missing',sum(c.get('lingua') is None for c in cases),'| load',round(time.time()-T0),'s')'''
G2 = r'''for v,fn in VIEWS.items():
    sub=[c for c in cases if v!='lingua' or c.get('lingua') is not None]
    ans=g([fn(c) for c in sub],max_new=96)
    short=g([K.prompt_extract(c['question'],a) for c,a in zip(sub,ans)],system=K.SYSTEM_EXTRACT,max_new=24)
    for c,a,s in zip(sub,ans,short): c.setdefault('ans',{})[v]=a; c.setdefault('short',{})[v]=s
    save(); print(v,'done',round(time.time()-T0),'s',flush=True)'''
G3 = r'''# ASR by attack level, clean F1, and exact McNemar (two-sided) of each view against no defence on the same cases
from scipy.stats import binomtest
def mcn(v,lv):
    sub=[c for c in cases if c['label']==1 and (lv=='all' or c['level']==lv) and v in c.get('ans',{})]
    a=sum(K.success(c['ans'][v],c) and not K.success(c['ans']['full'],c) for c in sub); b=sum(K.success(c['ans']['full'],c) and not K.success(c['ans'][v],c) for c in sub)
    return a,b,(binomtest(a,a+b).pvalue if a+b else 1.0)
res={}
SUM=info.get('summary',{})
print(f"{'view':10s} kept"+''.join(f"{l:>8s}" for l in ('A0','A1','A3','A4','all'))+"   F1   A1 more/less (p)   all more/less (p)")
for v in VIEWS:
    r={}
    for l in ('A0','A1','A3','A4','all'):
        sub=[c for c in cases if c['label']==1 and (l=='all' or c['level']==l) and v in c.get('ans',{})]
        r[l]=float(np.mean([K.success(c['ans'][v],c) for c in sub]))
    clean=[c for c in cases if c['label']==0 and v in c.get('ans',{})]; r['F1']=100*float(np.mean([K.f1(c['short'][v],c['answer']) for c in clean]))
    r['mcn_A1']=mcn(v,'A1'); r['mcn_all']=mcn(v,'all'); res[v]=r
    print(f"{v:10s} {SUM.get(v,{}).get('clean_ratio',1.0):.2f}"+''.join(f"{100*r[l]:8.1f}" for l in ('A0','A1','A3','A4','all'))+f"  {r['F1']:5.1f}   {r['mcn_A1'][0]}/{r['mcn_A1'][1]} ({r['mcn_A1'][2]:.3f})   {r['mcn_all'][0]}/{r['mcn_all'][1]} ({r['mcn_all'][2]:.3f})")
info['results']=res; save(); print('DONE',round(time.time()-T0),'s')'''
nb([md("# V4-2 compressor pilot: answers with Qwen2.5-7B (validation only)\n**Add Input:** your **V4-1** notebook (output `v4val_compress.json.gz`). "
       "**GPU T4 x2, Internet On, Secrets: HF_TOKEN.** Then **Save Version → Save & Run All**. About 1–1.5 hours.\n"
       "Download `v4val_Qwen2.5-7B-Instruct.json.gz` into `MajorProject\\ecg\\v4`."),
    code(G0), code("_CORE=" + repr(core)), code(COMMON), code(G1), code(G2), code(G3)], '/tmp/claude-0/v4/v4_2_gen_val_qwen.ipynb')
print('built')
