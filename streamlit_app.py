"""Streamlit UI. Only the owner-configured server has access to the predictor."""
import base64, csv, hashlib, io, math, os, sys
from pathlib import Path
from html import escape
from cryptography.exceptions import InvalidTag
ROOT=Path(__file__).resolve().parent
if str(ROOT) not in sys.path: sys.path.insert(0,str(ROOT))
import streamlit as st
import saaki23 as inference
# On a live Cloud update the entry script may restart with the earlier module
# still cached in the process. Load the matching reader before accepting input.
if not hasattr(inference, "_unpack_arrays"):
    import importlib
    importlib.reload(inference)
from saaki23 import FIELDS,UNITS,EXAMPLE,ResearchModel
import languages as translations
if "privacy" not in translations.LABELS["en"]:
    import importlib
    importlib.reload(translations)
from languages import LANGS,LABELS

# Sections are display-only. The model and the exported data keep the frozen FIELDS order.
SECTIONS = (
    ("vitals", (("sbp","dbp","map"),("hr","rr")), None),
    ("gas", (("ph","lactate"),), None),
    ("renal", (("creat","bun"),), None),
    ("electrolytes", (("sodium","potassium","chloride"),("hco3","anion_gap")), "chemNote"),
    ("cbc", (("hgb","mchc"),("rdw","platelets")), None),
    ("coag", (("pt","ptt"),), None),
)
assert sorted(["shr","gv","insulin"] + [k for _,rows,_ in SECTIONS for row in rows for k in row])==sorted(FIELDS)

st.set_page_config(page_title="SA-AKI · 28-day mortality | Research",page_icon="◫",layout="wide",initial_sidebar_state="collapsed")
st.markdown("""
<style>
:root {--ink:#132d42;--teal:#086e71;--muted:#4e697a}
.stApp {background:#f4f7f9;color:var(--ink)}
[data-testid="stHeader"]{background:transparent;height:2.65rem}
[data-testid="stMainBlockContainer"]{padding:2.9rem 2.3rem 2rem;max-width:1320px}
[data-testid="stVerticalBlock"]{gap:.62rem}
[data-testid="stHorizontalBlock"]{gap:1.12rem}
[data-testid="stVerticalBlockBorderWrapper"]{background:#fff}
[data-testid="stForm"],[class*="st-key-panel_"],.st-key-summary{background:#fff;border-radius:15px}
[class*="st-key-panel_"],.st-key-summary{border:1px solid #dce6eb;padding:17px 21px 20px; box-shadow:0 2px 5px #19354b04}
.st-key-summary{border-top:4px solid #097677;padding:18px 21px;position:sticky;top:3rem}
[data-testid="stNumberInput"] input{font-variant-numeric:tabular-nums;font-size:15px;padding:.56rem .65rem;color:#182f3d}
[data-testid="stNumberInputStepUp"],[data-testid="stNumberInputStepDown"]{display:none}
[data-testid="stWidgetLabel"] p,[data-testid="stRadio"] label p{font-size:14px;color:#233f51}
[data-testid="stCaptionContainer"] p,[data-testid="stCaptionContainer"],.muted{color:#465f6f !important;opacity:1 !important;font-size:14px;line-height:1.53}
.time-window{font-size:15px;line-height:1.5;color:#314f63;margin:10px 0}
.st-key-summary .meter{margin:5px 0 14px}
.st-key-summary .result{margin:4px 0 10px}
.section{padding-bottom:6px}
[data-baseweb="input"],[data-baseweb="select"]>div{background:#f6f9fb;border:1px solid #ccdae3;border-radius:8px}
.stButton button,.stDownloadButton button {min-height:40px;border-radius:9px;font-weight:600}
button[kind="primary"]{background:var(--teal);border-color:var(--teal)}
button[kind="primary"]:hover{background:#095657;border-color:#095657}
[data-testid="stExpander"] details{background:#fff;border-color:#dae4e9;border-radius:12px}
.headline{font-size:clamp(25px,2.45vw,34px);font-weight:690;letter-spacing:-.7px;line-height:1.22;margin:5px 0 8px}
.eyebrow{font-weight:680;font-size:12px;letter-spacing:1.35px;color:var(--teal);text-transform:uppercase}
.ribbon{border-radius:8px;background:#e2f2f1;padding:8px 13px;margin:0 0 3px;font-size:14px;line-height:1.45;color:#145154}
.ribbon strong{padding-right:8px}
.section{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:670;line-height:1.32;margin:1px 0 3px}
.num{display:inline-flex;align-items:center;justify-content:center;background:#e5f2f1;color:#086b6d;font-size:13px;font-weight:680;width:29px;height:27px;border-radius:6px}
.num{flex-shrink:0}
.aux{margin-left:auto;font-size:12px;font-weight:480;color:#526b7e;flex-shrink:0}
.tag{display:inline-block;font-size:12px;font-weight:560;color:var(--teal);background:#e5f2f1;border-radius:5px;padding:3px 7px}
.score{font-size:44px;color:var(--teal);font-weight:690;letter-spacing:-1.1px;line-height:1.15;margin:5px 0 12px}
.result{font-size:20px;font-weight:670}.meter{height:5px;border-radius:6px;background:#dfebee;overflow:hidden;margin:5px 0}
.meter div{height:100%;background:#2b8987}
.rule{border-top:1px solid #dde6ea;margin:8px 0}
.smallprint{font-size:12px;color:#60798b;margin:9px 0 0;text-align:center}
.formula{font-size:14px;line-height:1.6;color:#325368;font-variant-numeric:tabular-nums}
@media(max-width:800px){[data-testid="stMainBlockContainer"]{padding:3.2rem 1rem 1.5rem}
[class*="st-key-panel_"],.st-key-summary{padding:14px}.st-key-summary{position:static}
[data-testid="stHorizontalBlock"]{gap:.65rem}.aux{font-size:11px}}
</style>""",unsafe_allow_html=True)
ss=st.session_state
MODEL_SHA='cd888dc13c3ee3404a027ef2f7b035267af70e9616b8729ba45185c8d29f4182'
COMPACT_MODEL_SHA='f180768d8b8271df5be43ada05b23eb14899d71821c6885fb0665689b3fb2264'
def check_model(b,key):
    if hashlib.sha256(b).hexdigest() not in {MODEL_SHA,COMPACT_MODEL_SHA}: raise ValueError("Bundle mismatch")
    return ResearchModel(b,key)
@st.cache_resource(show_spinner=False)
def service():
    return {'predictor':None}
state=service()
def private_setting(key,fallback):
    try: return st.secrets.get(key,fallback)
    except (FileNotFoundError,KeyError): return fallback
def install():
    if state["predictor"] is not None and state.get("source")=="settings": return 'READY'
    key=private_setting('SAAKI_23_KEY','')
    if not key: return 'EMPTY'
    section=private_setting('saaki23',{})
    if not hasattr(section,'get'): return 'FORMAT'
    text=section.get('protected','')
    if not text: return 'PAYLOAD_ABSENT'
    if not isinstance(text,str): return 'FORMAT'
    try:
        encoded=''.join(text.split())
        payload=base64.b64decode(encoded,validate=True)
    except (TypeError,ValueError): return 'ENCODING'
    if len(payload) not in (1398983,710137): return 'INCOMPLETE'
    if hashlib.sha256(payload).hexdigest() not in {MODEL_SHA,COMPACT_MODEL_SHA}: return 'VERSION'
    if not hasattr(inference, "_unpack_arrays"): return 'UPDATE_REQUIRED'
    try:
        if len(base64.b64decode(key.strip(),validate=True))!=32: return 'AUTH'
    except (ValueError,TypeError): return 'AUTH'
    try:
        predictor=check_model(payload,key)
    except InvalidTag: return 'AUTH'
    except (KeyError, IndexError): return 'LAYOUT'
    except ValueError: return 'CONTENT'
    except OSError: return 'ARCHIVE'
    except MemoryError: return 'MEMORY'
    except (AttributeError, ImportError, TypeError): return 'RUNTIME'
    except Exception: return 'INFERENCE'
    state['predictor']=predictor
    state['source']='settings'
    return 'READY'
try:setup_status=install()
except Exception:setup_status='SETTINGS'
# A matching authenticated encrypted file may bootstrap RAM on hosts with small secret stores.
# No uploaded bytes are evaluated as code. No writes are made to disk.
if st.query_params.get("setup")=="model":
    st.title('SA-AKI · Server setup')
    st.caption('Setup status '+setup_status)
    st.write('Only the configured study bundle can be loaded. Never upload patient data or a key file.')
    if state["predictor"] is not None:
        st.success('23-predictor model ready.')
        if state.get("source")=="settings": st.caption('Loaded from private settings.')
        else: st.caption('Temporary server memory only. Configure private settings for restarts.')
    elif setup_status in ('EMPTY','SETTINGS'): st.warning('The server key has not been set.')
    else:
        enc=st.file_uploader("Authenticated model bundle",type=['bin'])
        if enc is not None:
            try:
                if enc.size not in (1398983,710137): raise ValueError('Size')
                state["predictor"]=check_model(enc.getvalue(),private_setting('SAAKI_23_KEY',''))
                state['source']='memory'
                st.success('Model loaded in server memory. Set the complete private configuration for persistence after restarts.')
            except Exception: st.error('Bundle or key could not be verified.')
    st.stop()
model=state['predictor']
def html(s):st.markdown(s,unsafe_allow_html=True)
def clear_result():
    if ss.get('estimate') is not None: ss['dirty']=True
    ss['estimate']=None
def reset(use_demo):
    ss['rev']=ss.get('rev',0)+1
    ss['demo']=use_demo
    ss['estimate']=None
    ss['dirty']=False
    ss['values']=dict(EXAMPLE) if use_demo else {}
    ss['mode']='direct'
def readvalue(k,wkey):
    ss['values'][k]=ss[wkey]
    clear_result()
ss.setdefault('values',{})
ss.setdefault('mode','direct')
a,b=st.columns([3.8,1],vertical_alignment='center')
with b:
    lang=st.selectbox("Language",list(LANGS),format_func=lambda x:LANGS[x],key='language',label_visibility='collapsed')
t=LABELS[lang]
with a:
    html(f'<div class="eyebrow">SA-AKI &nbsp; / &nbsp; {t["study"]}</div><div class="headline">{t["title"]}</div>')
html(f'<div class="ribbon"><strong>{t["only"]}</strong> {t["notice"]}</div>')
st.markdown(f'<div class="time-window">{t["timing"]}</div>',unsafe_allow_html=True)
with st.expander(t['detail']):
    st.write(t['eligible'])
    st.caption(t['privacy'])
    st.write(t['window'])
    st.write(t['glucoseInfo'])
    st.write(t['missingInfo'])
    st.markdown(f"**{t['validation']}**  ·  n = 772  ·  AUROC 0.921 (95% CI 0.896–0.944)  ·  Brier 0.0522")
    st.markdown(f"**{t['external']}**  ·  n = 271  ·  AUROC 0.801 (95% CI 0.716–0.873)  ·  Brier 0.1115  ·  O/E 1.192")
    st.write(t['caution'])
    st.caption("SHR = stress hyperglycemia ratio · GV = glycemic variability · RDW = red cell distribution width · MCHC = mean corpuscular hemoglobin concentration · PT = prothrombin time · PTT = partial thromboplastin time")
left,right=st.columns([2.34,1],gap='medium')
keyprefix=f"{lang}_{ss.get('rev',0)}_"
def title(idx,label):
    aux='' if idx==1 else f'<span class="aux">{t["median"]}</span>'
    html(f'<div class="section"><span class="num">{idx:02}</span>{label}{aux}</div>')
def num(name):
    unit=UNITS.get(name,{'adm':'mg/dL','hba':'%','gmean':'mg/dL','gsd':'mg/dL'}.get(name,''))
    title=t[name]+(f' ({unit})' if unit else '')
    wk=keyprefix+name
    help_lines=[t['hgbNote']] if name=='hgb' else []
    if name in FIELDS and model:
        j=FIELDS.index(name)
        help_lines.append(f"{t['range']}  {model.low[j]:.5g} – {model.high[j]:.5g} {unit}")
    helptext="\n\n".join(help_lines) or None
    v=ss['values'].get(name)
    if wk not in ss and v is not None:
        ss[wk]=int(v) if name=='count' else float(v)
    if name=='count':
        return st.number_input(title,value=None,placeholder='≥ 3',min_value=0,max_value=100000,step=1,key=wk,on_change=readvalue,args=(name,wk))
    return st.number_input(title,value=None,format='%.6f' if name=='shr' else ('%.4f' if name=='gv' else '%.2f'),placeholder='—',help=helptext,key=wk,on_change=readvalue,args=(name,wk))
def grid(keys,cols=3):
    result={}
    for start in range(0,len(keys),cols):
        cs=st.columns(cols,gap='small',vertical_alignment='bottom')
        for name,col in zip(keys[start:start+cols],cs):
            with col:result[name]=num(name)
    return result
def move_mode(k):
    ss['mode']=ss[k];clear_result()
vals={}
with left:
    with st.container(key='panel_gly'):
        title(1,t["gly"])
        mk=keyprefix+'mode'
        mode=st.radio('SHR / GV',('direct','compute'),format_func=lambda m:t[m],index=int(ss['mode']=='compute'),key=mk,horizontal=True,label_visibility='collapsed',on_change=move_mode,args=(mk,))
        inskey=keyprefix+'insulin'
        initial=ss['values'].get('insulin')
        def ins():
            return st.selectbox(t['insulin'],[0,1],index=initial if initial in (0,1) else None,format_func=lambda x:t['yes'] if x else t['no'],placeholder='—',key=inskey,on_change=readvalue,args=('insulin',inskey))
        if mode=='direct':
            c1,c2,c3=st.columns([1,1,1.32],vertical_alignment='bottom')
            with c1:vals['shr']=num('shr')
            with c2:vals['gv']=num('gv')
            with c3:vals['insulin']=ins()
        else:
            comp=grid(['adm','hba','count','gmean','gsd'])
            vals['insulin']=ins()
            gl,ha,n,mu,sd=[comp[i] for i in ['adm','hba','count','gmean','gsd']]
            vals['shr']=gl/(28.7*ha-46.7) if gl and 0<gl<10000 and ha and 46.7/28.7<ha<=100 else None
            vals['gv']=100*sd/mu if n and n>=3 and mu and mu>0 and sd is not None and sd>=0 else None
            if vals['shr'] is not None and vals['gv'] is not None:
                st.markdown(f"**SHR {vals['shr']:.4f}**  ·  **GV {vals['gv']:.2f}%**")
        html('<div class="formula">SHR = '+t['adm']+' (mg/dL) / (28.7 × HbA1c (%) − 46.7)　 ·　 GV (%) = 100 × '+t['gsd']+' / '+t['gmean']+'</div>')
        st.caption(t['glucoseInfo'])
    for number,(group,rows,note) in enumerate(SECTIONS,start=2):
        with st.container(key='panel_'+group):
            title(number,t[group])
            for row in rows:
                vals.update(grid(row,len(row)))
            if note:
                st.caption(t[note])
with right:
    with st.container(key='summary'):
        html(f'<div class="eyebrow">Extra Trees &nbsp; · &nbsp; 23</div><div class="result">{t["result"]}</div>')
        if model is None:st.warning(t['waiting'])
        total=sum(v is not None for v in vals.values())
        html(f'<div class="muted">{t["filled"]} &nbsp; <b>{total} / 23</b></div><div class="meter"><div style="width:{100*total/23:.4f}%"></div></div>')
        c1,c2=st.columns([1.38,1],gap='small')
        c1.button(t["example"],key='example',on_click=reset,args=(True,),use_container_width=True)
        c2.button(t["reset"],key='reset',on_click=reset,args=(False,),use_container_width=True)
        if ss.get('demo'):st.caption(t['synthetic'])
        st.caption(t['note'])
        wanted=st.button(t['run'],key='run_model',type='primary',use_container_width=True,disabled=model is None)
        sig=tuple(vals.get(k) for k in FIELDS)
        if ss.get('estimate') and ss['estimate'][0]!=sig:clear_result()
        if wanted and model:
            ss['estimate']=None;ss['dirty']=False
            missing,warn,invalid=model.check(vals)
            if invalid or len(missing)==20:
                st.error(t['invalid']+' · '+(', '.join(t[k] for k in invalid) if invalid else t['note']))
            else:
                try:ss['estimate']=(sig,model.score(vals))
                except Exception:st.error(t['invalid'])
        if ss.get('estimate') is not None and model:
            pred,missing,warn=ss['estimate'][1]
            html(f'<div class="rule"></div><div class="score">{pred*100:.2f}%</div>')
            if warn:st.warning(t["outside"]+'  '+', '.join(t[k] for k in warn))
            if missing:st.warning(t['imputed']+f' ({len(missing)}) · '+', '.join(t[k] for k in missing))
            st.caption(t['caution'])
            csvout=io.StringIO()
            w=csv.writer(csvout)
            w.writerow(['model','ET23 - research only'])
            w.writerow(['28-day same-admission death probability',format(pred,'.10f')])
            w.writerow(['field','unit','value','imputed','outside_development_range'])
            for k in FIELDS:w.writerow([k,UNITS[k],vals[k],int(k in missing),int(k in warn)])
            st.download_button(t['download'],csvout.getvalue().encode('utf-8-sig'),file_name='SA_AKI_ET23_research.csv',mime='text/csv',use_container_width=True)
        else:
            if ss.get('dirty'): st.info(t['change'])
            html('<div class="rule"></div>')
            st.caption(t['caution'])
html('<div class="smallprint">SA-AKI &nbsp; · &nbsp; MIMIC-IV &amp; MIMIC-III CareVue &nbsp; · &nbsp; ET23 / 1.0</div>')
