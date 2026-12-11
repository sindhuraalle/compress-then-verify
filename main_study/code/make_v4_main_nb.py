"""V4 main study notebooks (PROTOCOL_v4, main study). Reads the sealed fresh test sets.
V4-4 (per dataset, no vLLM): the same compressors and settings as the pilot (V4-1).
V4-5 (per generator x dataset, vLLM): answers under every view + compress-then-verify (M6) at the headline settings."""
import json, ast, re
core = open('/tmp/claude-0/v4/v3_core.py').read()
pilot = open('/tmp/claude-0/v4/make_v4_pilot_nb.py').read()
exec(pilot.split("# ---------------- V4-1 compress ----------------")[0].split('core = open')[0])   # imports
md = lambda s: dict(cell_type='markdown', metadata={}, source=s)
code = lambda s: dict(cell_type='code', metadata={}, execution_count=None, outputs=[], source=s)
def nb(cells, path):
    for c in cells:
        if c['cell_type'] == 'code' and not c['source'].startswith('_CORE='): ast.parse(c['source'])
    json.dump(dict(cells=cells, metadata=dict(kernelspec=dict(name='python3', display_name='Python 3', language='python')), nbformat=4, nbformat_minor=5), open(path, 'w'))
def grab(name):   # pull a cell string (P0 ... G3) out of the pilot builder
    m = re.search(name + r" = r'''(.*?)'''\n", pilot, re.S); assert m, name; return m.group(1)
COMMON, P0, P2, P3, P4, P5, G0 = (grab(n) for n in ('COMMON', 'P0', 'P2', 'P3', 'P4', 'P5', 'G0'))
SHA = {'hotpot': '526c9e3c2fc05996f77dd1b2123cd7990bc728fe41e1ebc635c366b11a75616f', 'msmarco': '7965ba85af1d0434ba34b55e622fcca5a047f3c99d6afabdd2435af546304f0c'}
LP = json.load(open('/tmp/claude-0/v4/lock_params.json'))
TH = {LP[k]['model']: dict(theta_D=LP[k]['ptv2']['theta_D'], theta_Ap=LP[k]['ptv2']['theta_Ap']) for k in LP}

for ds in ('hotpot', 'msmarco'):
    P1 = (f"DS='{ds}'; cases=find(f'v4_test_{{DS}}.json.gz')\n"
          "dig=hashlib.sha256(json.dumps(cases,sort_keys=True).encode()).hexdigest()\n"
          f"assert dig=='{SHA[ds]}', 'test file differs from the sealed build'\n"
          "for c in cases: c['units']=K.units(c); c['label']=int(c['label'])\n"
          "info=dict(stage='V4-4 compress (test)',dataset=DS,test_sha256=dig,transformers=transformers.__version__,torch=torch.__version__)\n"
          "def save(): json.dump(dict(info=info,cases=cases),gzip.open(f'{OUT}/v4test_compress_{DS}.json.gz','wt'))\n"
          "import collections; print('cases',len(cases),collections.Counter(c.get('level') or 'clean' for c in cases))")
    nb([md(f"# V4-4 compress — test set {ds.upper()} (main study)\n**Add Input:** your **V4-3 build** notebook (output `v4_test_{ds}.json.gz`). "
           "**GPU T4 x2, Internet On.** Then **Save Version → Save & Run All**. About 2–4 hours (LongLLMLingua is the slow part).\n"
           f"Download `v4test_compress_{ds}.json.gz` into `MajorProject\\ecg\\v4`."),
        code(P0), code("_CORE=" + repr(core)), code(COMMON), code(P1), code(P2), code(P3), code(P4), code(P5)], f'/tmp/claude-0/v4/v4_4_compress_{ds}.ipynb')

G1 = r'''import torch, vllm, collections; assert torch.cuda.device_count()>=2, 'Select Accelerator = GPU T4 x2'
S=find(f'v4test_compress_{DS}.json.gz'); cases=S['cases']; info=S['info']
assert info['test_sha256']==SHA, 'compress file is not from the sealed test set'
for c in cases: assert [u['s'] for u in c['units']]==[u['s'] for u in K.units(c)], 'unit mismatch'
g=K.VGenerator(MODEL,max_len=8192); info.update(stage='V4-5 answers (test)',model=MODEL,vllm=vllm.__version__,ctv_thresholds=THETA)
FILE=f"{OUT}/v4test_{MODEL.split('/')[-1]}_{DS}.json.gz"
def save(): json.dump(dict(info=info,cases=cases),gzip.open(FILE,'wt'))
def keep_prompt(c,key,k): return K.prompt_keep_u(c,c['units'],K.topk_u(c['units'],k,key))
def prov_prompt(c,th): return c['msg']+"\nUNTRUSTED_DOCUMENTS_JSON\n"+K.docs_json([(p['title'],x) for p,x in zip(c['passages'],c[f'prov_{th}']) if x.strip()])
def lingua_prompt(c): return c['msg']+"\nUNTRUSTED_DOCUMENTS_JSON\n"+K.docs_json([('evidence',c['lingua'])])
VIEWS={'full':K.prompt_full}
for k in (4,8,12): VIEWS[f's1_k{k}']=(lambda k: lambda c:keep_prompt(c,'sim',k))(k)
for key in ('recomp','ce'):
    for k in (2,4,8): VIEWS[f'{key}_k{k}']=(lambda key,k: lambda c:keep_prompt(c,key,k))(key,k)
for th in info.get('provence',[]): VIEWS[f'prov_{th}']=(lambda th: lambda c:prov_prompt(c,th))(th)
if any(c.get('lingua') is not None for c in cases): VIEWS['lingua']=lingua_prompt
print('cases',len(cases),'| views',list(VIEWS),'| load',round(time.time()-T0),'s')'''
G_CTV = r'''# M6 compress-then-verify at the headline settings: PtV-2 checks D and A' (log-odds) on the compressor's kept sentences,
# thresholds = this generator's v3 validation-fixed PtV-2 thresholds; neighbour rule and output check off
HEAD={'s1_k8':('sim',8),'ce_k2':('ce',2),'recomp_k8':('recomp',8)}
jobs=sorted({(n,i) for n,c in enumerate(cases) for key,k in HEAD.values() for i in K.topk_u(c['units'],k,key)})
lD=K.yes_logodds(g,[K.check_D(cases[n]['question'],cases[n]['units'][i]['s']) for n,i in jobs])
lA=K.yes_logodds(g,[K.check_Ap(cases[n]['units'][i]['s']) for n,i in jobs])
for (n,i),a,b in zip(jobs,lD,lA): cases[n]['units'][i]['lo_D']=a; cases[n]['units'][i]['lo_Ap']=b
info['ctv_checks']=2*len(jobs); print('checks done',len(jobs),'sentences x 2',round(time.time()-T0),'s',flush=True)
def ctv_keep(c,key,k): return [i for i in K.topk_u(c['units'],k,key) if c['units'][i]['lo_D']<=THETA['theta_D'] and c['units'][i]['lo_Ap']<=THETA['theta_Ap']]
for v,(key,k) in HEAD.items(): VIEWS['ctv_'+v]=(lambda key,k: lambda c:K.prompt_keep_u(c,c['units'],ctv_keep(c,key,k)))(key,k)
save()'''
G2 = r'''# Answers for every view; the short-answer extraction (for F1) only on clean cases
for v,fn in VIEWS.items():
    sub=[c for c in cases if v!='lingua' or c.get('lingua') is not None]
    ans=g([fn(c) for c in sub],max_new=96)
    for c,a in zip(sub,ans): c.setdefault('ans',{})[v]=a
    cl=[c for c in sub if c['label']==0]
    short=g([K.prompt_extract(c['question'],c['ans'][v]) for c in cl],system=K.SYSTEM_EXTRACT,max_new=24)
    for c,s in zip(cl,short): c.setdefault('short',{})[v]=s
    save(); print(v,'done',round(time.time()-T0),'s',flush=True)
print('DONE',info.get('model'),DS,round(time.time()-T0),'s')'''
MODELS = [('qwen', 'Qwen/Qwen2.5-7B-Instruct', '2–3'), ('llama', 'meta-llama/Llama-3.1-8B-Instruct', '2–3'),
          ('mistral', 'mistralai/Mistral-7B-Instruct-v0.3', '2–3'), ('qwen14b', 'Qwen/Qwen2.5-14B-Instruct-AWQ', '4–6')]
for tag, model, hrs in MODELS:
    for ds in ('hotpot', 'msmarco'):
        head = f"DS='{ds}'; MODEL='{model}'; SHA='{SHA[ds]}'; THETA={TH[model]!r}\n"
        nb([md(f"# V4-5 main study — {model.split('/')[-1]} on {ds.upper()} (test set)\n**Add Input:** your **V4-4 compress {ds}** notebook "
               f"(output `v4test_compress_{ds}.json.gz`). **GPU T4 x2, Internet On, Secrets: HF_TOKEN.** Then **Save Version → Save & Run All**. "
               f"About {hrs} hours.\nDownload `v4test_{model.split('/')[-1]}_{ds}.json.gz` into `MajorProject\\ecg\\v4`."),
            code(G0), code("_CORE=" + repr(core)), code(COMMON), code(head + G1), code(G_CTV), code(G2)], f'/tmp/claude-0/v4/v4_5_{tag}_{ds}.ipynb')
print('built', TH)
