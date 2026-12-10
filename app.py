import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import math, io, contextlib
from pathlib import Path
from statistics import NormalDist
from fractions import Fraction
from learning import activity_intro
from original_solutions import MATH14_Act1_Cordova as a1, MATH14_Act2_Cordova as a2, MATH14_Act3_Cordova as a3, MATH14_Act4_Cordova as a4, MATH14_Act5_Cordova as a5, MATH14_Act6_Cordova as a6
ROOT=Path(__file__).parent
MODULES=[a1,a2,a3,a4,a5,a6]
TITLES=['Joint Probability Table','Joint Probability Distribution','Sampling Distributions by Enumeration','Central Limit Theorem Applications','Point Estimation and Margin of Error','Confidence Intervals']
import base64
import plotly.io as pio
pio.templates['matcha']=go.layout.Template(layout=go.Layout(paper_bgcolor='#fffcf3',plot_bgcolor='#fffcf3',font=dict(color='#203d30'),colorway=['#345846','#788d43','#93643d','#a65355','#527b79'],xaxis=dict(gridcolor='#ded9c9',linecolor='#849478'),yaxis=dict(gridcolor='#ded9c9',linecolor='#849478')))
pio.templates.default='matcha'
st.set_page_config(page_title='ProbabiliTea',page_icon='🍵',layout='wide',initial_sidebar_state='expanded')
st.markdown('<style>'+ (ROOT/'assets/style.css').read_text()+'</style>',unsafe_allow_html=True)
MENU=['Classic Matcha','Strawberry Matcha','Mochi Bites','Matcha Cloud Latte','Matcha Cheesecake','Matcha Cookies']
pages=['Dashboard']+[f'{i+1}. {t}' for i,t in enumerate(TITLES)]+['Python Source Code','About the Project']
if 'entered' not in st.session_state: st.session_state.entered=False
if 'stamps' not in st.session_state: st.session_state.stamps=[]
if 'nav' not in st.session_state: st.session_state.nav='Dashboard'
def navigate(target): st.session_state.nav=target
art=base64.b64encode((ROOT/'assets/cafe.svg').read_bytes()).decode()
def hero(rain=False):
    st.markdown(f'<div class="cafehero"><img src="data:image/svg+xml;base64,{art}" alt="Pixel art matcha cafe">'+('<div class="rain"></div>' if rain else '')+'<div class="cafetitle"><strong>ProbabiliTea</strong><p>Your daily cup of statistics.</p><small>EST. 2026 · MATH 14</small></div></div>',unsafe_allow_html=True)
def ambient_cats():
    art=(ROOT/'assets/matcha_motion.svg').read_text()
    st.markdown('<div class="ambient-cats" ><div class="matcha-track"><label class="matcha-touch" title="Say hello to Matcha"><input type="checkbox" aria-label="Say hello to Matcha"><span class="matcha-hop">'+art+'<span class="matcha-hearts" aria-hidden="true">♥ ♡</span></span></label></div></div>',unsafe_allow_html=True)
if not st.session_state.entered:
    hero(True)
    ambient_cats()
    st.markdown('### Welcome to your cozy statistics café')
    st.write('Six activities, a warm cup of matcha, and one little study companion await.')
    if st.button('Enter Café 🍵',use_container_width=True):
        st.session_state.entered=True; st.rerun()
    st.stop()
st.sidebar.markdown('<div class="sidebrand"><span>PROBABILITEA CAFÉ</span><strong>ProbabiliTea</strong><small>Your daily cup of statistics.</small></div>',unsafe_allow_html=True)
st.sidebar.caption('Choose an activity below to begin studying.')
page=st.sidebar.radio('Café menu',pages,key='nav',format_func=lambda p:'Café Counter' if p=='Dashboard' else p)
mode=st.sidebar.radio('Study mode',['Assignment','Custom']); custom=mode=='Custom'
if st.sidebar.button('Reset inputs',use_container_width=True):
    for k in list(st.session_state):
        if k.startswith('input_'): del st.session_state[k]
    st.rerun()
rain=st.sidebar.toggle('Rain ambience (visual)',value=True)
st.sidebar.markdown('### Study companion')
st.sidebar.caption('Matcha · quiet café companion')
show_cats=st.sidebar.toggle('Show Matcha',value=True)
if show_cats:
    ambient_cats()
st.sidebar.caption('Tip: probabilities must be between 0 and 1.')
st.sidebar.markdown('### Loyalty card')
new_stamp=st.session_state.pop('new_stamp',None)
st.sidebar.markdown('<div class="stampgrid">'+''.join(f'<span class="stamp {"earned" if i in st.session_state.stamps else ""} {"fresh" if i==new_stamp else ""}">'+('🍵' if i in st.session_state.stamps else str(i+1))+'</span>' for i in range(6))+'</div>',unsafe_allow_html=True)
st.sidebar.progress(len(st.session_state.stamps)/6)
st.sidebar.caption(f'{len(st.session_state.stamps)}/6 activities marked complete this session')
if len(st.session_state.stamps)==6: st.sidebar.success('Statistics Barista!')
if st.sidebar.button('Leave café',use_container_width=True):
    st.session_state.entered=False; st.rerun()
st.sidebar.caption('Cordova, Alyzza Reema M. · BSCpE 3-2')
def num(label,value,minimum=None,maximum=None):
    return st.number_input(label,value=value,min_value=minimum,max_value=maximum,disabled=not custom,key='input_'+page+label)
def table(df,name):
    st.dataframe(df,use_container_width=True)
    st.download_button('Download '+name+' CSV',df.to_csv(index=True),name+'.csv',key=page+name)
def results(rows):
    df=pd.DataFrame(rows,columns=['Item / calculation','Result','Substitution / explanation']); table(df,'results')
    st.download_button('Download calculation summary',df.to_string(index=False),'summary.txt')
def source(i):
    p=ROOT/'original_solutions'/f'MATH14_Act{i+1}_Cordova.py'
    with st.expander('Original Python source'):
        st.code(p.read_text(),language='python'); st.download_button('Download script',p.read_bytes(),p.name)
def archive():
    for p in (ROOT/'downloads').iterdir():
        if p.suffix.lower()=='.zip': st.download_button('Download '+p.name,p.read_bytes(),p.name)
def require(condition,message):
    if not condition: st.error(message); st.stop()
def fmt(v): return f'{v:.4f}'
def activity1():
    st.latex(r'P(A\cap B)=n(A\cap B)/N')
    df=st.data_editor(pd.DataFrame([[54,66],[30,22],[10,18]],index=['Laptop','Desktop','Tablet'],columns=['CpE','IT']),disabled=not custom,key='input_1',use_container_width=True)
    require(all(math.isfinite(v) and v>=0 and v==int(v) for v in df.to_numpy().flatten()),'Enter nonnegative integer counts.')
    require(df.values.sum()>0,'Grand total must be positive.')
    r,c,n,j=a1.calculate(df.to_dict('index')); p=pd.DataFrame(j).T
    f=df.copy(); f['Total']=f.sum(axis=1); f.loc['Total']=f.sum(); table(f,'frequencies'); table(f/n,'probabilities')
    st.plotly_chart(px.bar(df,barmode='group',title='Device frequencies'),theme=None); st.plotly_chart(px.imshow(p,text_auto=True,title='Joint probabilities',color_continuous_scale=['#f4eed5','#a0b45f','#29463e']),theme=None)
    joint=j['Laptop']['CpE']; prod=r['Laptop']*c['CpE']/n**2
    st.info(f'Interpretation: {joint:.2%} of the current observations are CpE laptop users. The joint probability is compared with {prod:.2%}, the product of the marginal probabilities, to test independence for this event pair.')
    results([('3 Joint',fmt(joint),f'{df.iloc[0,0]}/{n}'),('4 Laptop',fmt(r['Laptop']/n),f'{r["Laptop"]}/{n}'),('4 IT',fmt(c['IT']/n),f'{c["IT"]}/{n}'),('5 Union',fmt((r['Tablet']+c['IT']-df.iloc[2,1])/n),f'({r["Tablet"]}+{c["IT"]}-{df.iloc[2,1]})/{n}'),('6 Conditional',fmt(df.iloc[1,0]/r['Desktop']) if r['Desktop'] else 'Undefined',f'{df.iloc[1,0]}/{r["Desktop"]}'),('7 Independence','Independent' if math.isclose(joint,prod) else 'Not independent',f'{joint:.4f} vs {prod:.4f}')])
def activity2():
    st.latex(r'f_X(x)=\sum_y f(x,y),\quad E(X)=\sum_x xf_X(x)')
    p=num('Component A probability',.92,0.,1.); q=num('Component B probability',.88,0.,1.)
    df=st.data_editor(pd.DataFrame([[.06,.08,.02],[.10,.18,.06],[.12,.26,.12]]),disabled=not custom,key='input_2',use_container_width=True)
    f={(x,y):float(df.iloc[x,y]) for x in range(3) for y in range(3)}
    require(all(math.isfinite(v) and v>=0 for v in f.values()) and math.isclose(sum(f.values()),1,abs_tol=1e-9),'Probabilities must be nonnegative and sum to 1.')
    mx,my=a2.marginals(f); table(pd.DataFrame({'X marginal':mx,'Y marginal':my}),'marginals'); st.plotly_chart(px.bar(pd.DataFrame({'X':mx,'Y':my}),barmode='group',title='Marginal distributions'),theme=None)
    event=st.selectbox('Highlight event',['X+Y ≤ 2','X=Y','X≤1']); pred={'X+Y ≤ 2':lambda x,y:x+y<=2,'X=Y':lambda x,y:x==y,'X≤1':lambda x,y:x<=1}[event]
    st.plotly_chart(px.imshow(df,text_auto=True,title='Joint distribution'),theme=None); st.dataframe(df.style.apply(lambda _:pd.DataFrame([['background-color: #b5dedb' if pred(x,y) else '' for y in range(3)] for x in range(3)],index=df.index,columns=df.columns),axis=None),use_container_width=True)
    st.info(f'The highlighted cells have a combined probability of {sum(v for (x,y),v in f.items() if pred(x,y)):.2%}. Marginal bars show the probability of each variable separately.')
    rows=[('1 Components',fmt(p*q),f'{p} × {q}'),('2 Die',fmt(1/12),'1/6 × 3/6'),('3 Validity','Valid',f'Sum = {sum(f.values()):.4f}'),('6 Joint',fmt(f[1,2]),'f(1,2)')]
    for item,fn in [('7 X≤1',lambda x,y:x<=1),('8 X=Y',lambda x,y:x==y),('9 X+Y≤2',lambda x,y:x+y<=2)]:
        vals=[v for (x,y),v in f.items() if fn(x,y)]; rows.append((item,fmt(sum(vals)),' + '.join(map(str,vals))))
    rows += [('10 E(X)',fmt(sum(x*v for x,v in mx.items())) ,str(mx)),('10 E(Y)',fmt(sum(y*v for y,v in my.items())),str(my)),('11 Conditional',fmt(f[2,1]/mx[2]) if mx[2] else 'Undefined',f'{f[2,1]}/{mx[2]}'),('12 Independence','Independent' if all(math.isclose(v,mx[x]*my[y],abs_tol=1e-9) for (x,y),v in f.items()) else 'Not independent','Check every cell against product of marginals')]; results(rows)
def activity3():
    raw=st.text_input('Population (comma separated)','2,4,6,8,10',disabled=not custom,key='input_population')
    try: pop=[Fraction(v.strip()) for v in raw.split(',')]
    except (ValueError,ZeroDivisionError): st.error('Enter valid numbers.'); st.stop()
    N=len(pop); require(2<=N<=30,'Population size must be 2–30.'); mu=sum(pop)/N; var=sum((v-mu)**2 for v in pop)/N
    st.latex(r'\operatorname{Var}(\bar X)=\frac{\sigma^2}{n}\frac{N-n}{N-1}')
    st.write(f'Population mean: {float(mu):.2f}; variance: {float(var):.2f}; SD: {math.sqrt(var):.2f}')
    sizes=[num('Sample size',min(3,N),1,N)] if custom else [2,3]
    for n in sizes:
        require(math.comb(N,n)<=10000,'Enumeration limit: 10,000 combinations.'); samples,means,medians=a3.sampling(pop,n); st.subheader(f'n = {n} · {len(samples)} combinations')
        table(pd.DataFrame({'Sample':[str(tuple(map(float,s))) for s in samples],'Mean':list(map(float,means)),'Median':list(map(float,medians))}),f'samples_{n}')
        rows=[]
        for label,values in [('Mean',means),('Median',medians)]:
            d=a3.distribution(values); e,v=a3.moments(d); frame=pd.DataFrame([(float(x),f,float(p)) for x,f,p in d],columns=['Value','Frequency','Probability']); table(frame,f'{label}_{n}'); st.plotly_chart(px.bar(frame,x='Value',y='Probability',title=label+' sampling distribution'),theme=None); rows.append((label,float(e),float(v),math.isclose(e,mu)))
        st.info(f'Each of the {len(samples)} equally likely samples contributes to the sampling distributions. The mean estimator has variance {rows[0][2]:.4f}; the median has variance {rows[1][2]:.4f}. Compare bias as well as variance.')
        frame=pd.DataFrame(rows,columns=['Estimator','Expected value','Variance','Unbiased']); table(frame,f'moments_{n}'); st.plotly_chart(px.bar(frame,x='Estimator',y='Variance'),theme=None); st.write(f'FPC variance = {float(var)}/{n} × ({N}-{n})/({N}-1) = {float(var/n*(N-n)/(N-1)):.4f}'); st.write('Compare variance only as an efficiency criterion for unbiased estimators; otherwise consider bias as well.')
def activity4():
    st.latex(r'SE=\sigma/\sqrt n,\quad z=(\bar x-\mu)/SE')
    rows=[]
    for label,m,s,k,cases in [('Electricity (kWh)',48.,9.,36,[(2,None,45.),(3,50.,None),(4,46.5,49.5)]),('Travel (min)',35.,8.,64,[(6,36.5,None),(7,33.5,36.)])]:
        st.subheader(label); mu=num(label+' mean',m); sigma=num(label+' SD',s,0.); n=num(label+' sample size',k,1); require(sigma>0,'SD must be positive.'); se=sigma/math.sqrt(n); st.write(f'SE = {sigma}/√{n} = {se:.4f}')
        for item,lo,hi in cases:
            if lo is not None: lo=num(f'Item {item} lower',lo)
            if hi is not None: hi=num(f'Item {item} upper',hi)
            require(lo is None or hi is None or lo<=hi,'Lower boundary must not exceed upper boundary.')
            zlo=None if lo is None else a4.z_score(lo,mu,sigma,n); zhi=None if hi is None else a4.z_score(hi,mu,sigma,n); prob=a4.probability(mu,sigma,n,lo,hi); rows.append((str(item),fmt(prob),f'Φ({zhi}) − Φ({zlo}); missing bounds are infinities'))
            st.caption(f'Interpretation: under the normal approximation, {prob:.2%} of sample means fall in the specified event. The shaded area represents that probability.')
            nd=NormalDist(mu,se); xs=[mu+se*i/40 for i in range(-160,161)]; ys=[nd.pdf(x) for x in xs]; fig=go.Figure(go.Scatter(x=xs,y=ys,name='Density')); selected=[x for x in xs if (lo is None or x>=lo) and (hi is None or x<=hi)]; fig.add_scatter(x=selected,y=[nd.pdf(x) for x in selected],fill='tozeroy',name='Event'); fig.update_layout(title=f'Item {item}: probability {prob:.4f}',xaxis_title=label,yaxis_title='Density'); st.plotly_chart(fig,theme=None)
        if label.startswith('Travel'):
            percentile=num('Cutoff percentile',.95,.0001,.9999); cut=a4.cutoff(mu,sigma,n,percentile); rows.append(('8 Cutoff',f'{cut:.2f} min',f'{mu} + Φ⁻¹({percentile}) × {se}'))
        st.caption('CLT approximation assumes independent sampling and finite variance; small samples from skewed populations may be unreliable.')
    results(rows)
def activity5():
    st.latex(r'ME=zSE,\quad n=\lceil(zs/ME)^2\rceil')
    mean=num('Sample mean (kg)',40.2); s=num('SD (kg)',1.6,0.); n=num('Mean sample size',64,1); k=num('Proportion sample size',250,1); x=num('Successes',165,0); require(x<=k,'Successes cannot exceed sample size.'); conf=num('Confidence level (%)',95.,1.,99.9); z=1.96 if not custom else NormalDist().inv_cdf((1+conf/100)/2); se=a5.se_mean(s,n); p=x/k; sp=a5.se_prop(p,k); me=a5.margin_of_error(se,z); mp=a5.margin_of_error(sp,z); target=num('Target margin (kg)',.2,.000001); require((z*s/target)**2<=100000,'Loop limit: 100,000 samples.'); f,l=a5.minimum_size(s,target,z); results([('1 Mean',mean,'Sample mean'),('2 SE',fmt(se),f'{s}/√{n}'),('3–4 Estimate ± ME',f'{mean:.2f} ± {me:.2f}',f'{z:.4f} × {se:.4f}'),('5 Proportion',fmt(p),f'{x}/{k}'),('6 SE',fmt(sp),f'√({p} × (1−{p})/{k})'),('7–8 Estimate ± ME',f'{p:.4f} ± {mp:.4f}',f'{z:.4f} × {sp:.4f}'),('10 Minimum n',f'{max(1,f)} / {l}',f'ceil(({z:.4f} × {s}/{target})²), minimum 1; formula / loop')]); st.caption('Item 9: for the original Activity 3 population both estimators are unbiased; mean variance 1.33 is smaller than median variance 2.40.')
    st.info(f'The current mean estimate is {mean:.2f} kg with margin {me:.4f} kg. The estimated proportion is {p:.2%}, with margin {mp*100:.2f} percentage points. Larger samples generally reduce the margin when other inputs stay fixed.')
    fig=go.Figure(go.Scatter(x=[mean],y=['Mean'],error_x=dict(type='data',array=[me]),mode='markers')); st.plotly_chart(fig,theme=None); ns=sorted(set([1,n,l]+[max(1,int(l*i/20)) for i in range(1,41)])); st.plotly_chart(px.line(x=ns,y=[z*a5.se_mean(s,i) for i in ns],labels={'x':'Sample size','y':'Margin (kg)'},title='Sample size versus margin'),theme=None); st.caption('Normal proportion approximation may be unreliable when success or failure counts are small.')
def activity6():
    st.latex(r'CI=\hat\theta\pm z_{\alpha/2}SE')
    m=num('Sample mean (MPa)',28.6); s=num('Sample SD',3.2,0.); n=num('Mean sample size',45,1); k=num('Proportion sample size',400,1); x=num('Success count',148,0); require(x<=k,'Successes cannot exceed sample size.'); claim=num('Claim threshold',.40,0.,1.); conf=num('Proportion confidence (%)',95.,1.,99.9); z=1.96 if not custom else NormalDist().inv_cdf((1+conf/100)/2); rows=[]; fig=go.Figure()
    for level,crit in [(90,1.645),(95,1.96),(99,2.58)]:
        lo,hi=a6.ci_mean(m,s,n,crit); rows.append((f'{level}%',lo,hi,hi-lo)); fig.add_scatter(x=[lo,m,hi],y=[str(level)+'%']*3,mode='lines+markers',name=str(level)+'%')
    frame=pd.DataFrame(rows,columns=['Confidence','LCL','UCL','Width']); table(frame,'mean_intervals'); st.plotly_chart(fig,theme=None); st.plotly_chart(px.bar(frame,x='Confidence',y='Width'),theme=None); p=x/k; lo,hi=a6.ci_prop(x,k,z); status='Supports claim' if lo>claim else 'Evidence against claim' if hi<claim else 'Insufficient evidence'; results([('1 Mean SE',fmt(a5.se_mean(s,n)),f'{s}/√{n}'),('2–5 Mean intervals','See table',f'{m} ± z × {a5.se_mean(s,n):.6f}'),('6 Proportion / SE',f'{p:.4f} / {a5.se_prop(p,k):.4f}',f'{x}/{k}'),('7–8 Proportion CI',f'{lo:.4f} to {hi:.4f} ({lo*100:.2f}%–{hi*100:.2f}%)',f'{p} ± {z:.4f} × {a5.se_prop(p,k):.6f}'),('9 Claim',status,f'Compare interval with {claim:.4f}')]); st.info(f'The current proportion interval is {lo:.2%} to {hi:.2%}. Comparing it with the claim threshold of {claim:.2%}: {status.lower()}. The interval chart shows plausible values under the stated approximation.'); fig=go.Figure(go.Scatter(x=[lo,p,hi],y=['Proportion']*3,mode='lines+markers')); fig.add_vline(x=claim,line_dash='dash'); st.plotly_chart(fig,theme=None); st.write('10. In repeated sampling, the confidence procedure captures the fixed parameter at its stated rate (approximately for large-sample intervals). 11. A good interval is as narrow as possible and has a large confidence coefficient, near 1.'); st.caption('Wald proportion intervals can extend beyond [0,1] and may be unreliable for small success/failure counts; limits are not silently clipped.')
if page=='Dashboard':
    hero(rain)
    st.title('The Café Counter')
    st.write('Choose something from our study menu. Each order opens a complete statistical activity.')
    for row in range(2):
        cols=st.columns(3)
        for j,col in enumerate(cols):
            i=row*3+j
            with col:
                with st.container(border=True):
                    st.markdown(f'<div class="menuheading"><small>ACTIVITY {i+1:02}</small><h3>{MENU[i]}</h3><p>{TITLES[i]}</p></div>',unsafe_allow_html=True)
                    st.button('Order & study',key=f'order{i}',on_click=navigate,args=(pages[i+1],),use_container_width=True)
    st.subheader('Take-home materials')
    archive()
elif page=='Python Source Code':
    st.title(page); source(TITLES.index(st.selectbox('Activity',TITLES))); archive()
elif page=='About the Project':
    st.title(page); st.write('Cordova, Alyzza Reema M. · BSCpE 3-2 · MATH 14 – Engineering Data Analysis · Cavite State University – Main Campus · College of Engineering and Information Technology. Educational extension of the original assignment, using Python, Streamlit, Pandas and Plotly. No institutional endorsement is implied.')
else:
    i=pages.index(page)-1; st.markdown(f'<div class="notebook">STUDY CORNER · {MENU[i]} · {mode} MODE</div>',unsafe_allow_html=True); st.title(page); activity_intro(i, custom); [activity1,activity2,activity3,activity4,activity5,activity6][i](); source(i)
    if not custom:
        with st.expander('Original assignment results and manual comparisons'):
            out=io.StringIO()
            with contextlib.redirect_stdout(out): MODULES[i].main()
            st.code(out.getvalue(),language='text')
    else: st.caption('Fixed assignment reference comparisons are disabled in Custom Mode.')

    if st.button('Stamp loyalty card · mark activity complete',key='stamp'+str(i)):
        if i not in st.session_state.stamps:
            st.session_state.stamps.append(i)
            st.session_state.new_stamp=i
        st.rerun()
