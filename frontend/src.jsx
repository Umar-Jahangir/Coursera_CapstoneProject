import {useEffect, useState} from 'react';
import {createRoot} from 'react-dom/client';
import {
  Activity, ArrowLeft, ArrowUpRight, BookOpen, ChevronDown, CircleCheck,
  Contact, LayoutDashboard, Plus, Search, Server, ShieldCheck, Users, X
} from 'lucide-react';

const endpoints={Overview:'/',Accounts:'/accounts',Activity:'/activity','Service status':'/status','API reference':'/docs'};
const icons={Overview:LayoutDashboard,Accounts:Users,Activity:Activity,'Service status':Server,'API reference':BookOpen};
const statusOptions=['active','pending','inactive'];
const clean={name:'',email:'',company:'',status:'active'};
const initialPage=Object.keys(endpoints).find((name)=>endpoints[name]===location.pathname)??'Overview';

async function api(path, options={}) {
  const {body,...other}=options;
  const response=await fetch(path,{...other,...(body?{headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{})});
  const data=await response.json();
  if (!response.ok) throw new Error(data.error?.message??'Request failed');
  return data;
}

function Badge({status}) {return <span className={'badge '+status}><i/>{status}</span>}

function AccountTable({rows, onSelect}) {
  return <div className="table-wrap"><table><thead><tr><th>Customer</th><th>Company</th><th>Status</th><th>Account ID</th><th><span className="sr">Details</span></th></tr></thead>
    <tbody>{rows.map((row)=><tr key={row.id}>
      <td><div className="identity"><div className={'avatar tint-'+row.id%4}>{row.name.split(' ').map((part)=>part[0]).slice(0,2).join('')}</div>
        <div><button className="text-action" onClick={()=>onSelect(row.id)}>{row.name}</button><small>{row.email}</small></div></div></td>
      <td>{row.company}</td><td><Badge status={row.status}/></td><td className="muted">AO-{String(row.id).padStart(4,'0')}</td>
      <td><button className="icon-button" aria-label={'View '+row.name} onClick={()=>onSelect(row.id)}><ArrowUpRight size={17}/></button></td>
    </tr>)}</tbody></table>{!rows.length&&<p className="empty">No accounts match these filters.</p>}</div>;
}

function Dialog({selection, dismiss, refresh}) {
  const [record,setRecord]=useState(selection.record??clean);
  const [editing,setEditing]=useState(!selection.record);
  const [confirm,setConfirm]=useState(false);
  const [error,setError]=useState('');
  const [busy,setBusy]=useState(false);
  const id=selection.record?.id;
  useEffect(()=>{
    const listener=(event)=>{if(event.key==='Escape') dismiss()};
    document.addEventListener('keydown',listener);
    return ()=>document.removeEventListener('keydown',listener);
  },[dismiss]);
  async function save(event) {
    event.preventDefault();
    setBusy(true);setError('');
    const {name,email,company,status}=record;
    try {
      await api(id?'/api/accounts/'+id:'/api/accounts',{method:id?'PUT':'POST',body:{name,email,company,status}});
      refresh(id?'Account updated.':'Account created.');
    } catch (reason) {setError(reason.message)} finally {setBusy(false)}
  }
  async function deactivate() {
    setBusy(true);setError('');
    try {await api('/api/accounts/'+id,{method:'DELETE'});refresh('Account deactivated.')}
    catch (reason) {setError(reason.message)} finally {setBusy(false)}
  }
  return <div className="overlay"><section className="dialog" role="dialog" aria-modal="true" aria-labelledby="dialog-title">
    <header className="spread"><div><h2 id="dialog-title">{id?(editing?'Edit account':'Account details'):'New account'}</h2>
      <p className="muted">{id?'AO-'+String(id).padStart(4,'0'):'Register a customer in the account directory.'}</p></div>
      <button className="icon-button" aria-label="Close" onClick={dismiss}><X size={20}/></button></header>
    {error&&<p role="alert" className="message error">{error}</p>}
    {editing?<form onSubmit={save}>
      {Object.entries({name:'Full name',email:'Email address',company:'Company'}).map(([key,label])=><label key={key}>{label}<input autoFocus={key==='name'} required minLength={2} maxLength={{name:100,email:254,company:120}[key]} type={key==='email'?'email':'text'} value={record[key]} onChange={(e)=>setRecord({...record,[key]:e.target.value})}/></label>)}
      <label>Status<select value={record.status} onChange={(e)=>setRecord({...record,status:e.target.value})}>{statusOptions.map((item)=><option key={item}>{item}</option>)}</select></label>
      <div className="actions"><button type="button" disabled={busy} className="secondary" onClick={dismiss}>Cancel</button><button className="primary" disabled={busy}>{id?'Save changes':'Create account'}</button></div>
    </form>:<><dl><dt>Full name</dt><dd>{record.name}</dd><dt>Email address</dt><dd>{record.email}</dd><dt>Company</dt><dd>{record.company}</dd><dt>Status</dt><dd><Badge status={record.status}/></dd></dl>
      {confirm&&<p role="status" className="message">Deactivate this account? Its history will be preserved.</p>}
      <div className="actions">{record.status!=='inactive'&&<button disabled={busy} className="danger" onClick={()=>confirm?deactivate():setConfirm(true)}>{confirm?'Confirm deactivation':'Deactivate'}</button>}
      <button className="primary" onClick={()=>setEditing(true)}>Edit account</button></div></>}
  </section></div>;
}

function App() {
  const [page,setPage]=useState(initialPage),[rows,setRows]=useState([]),[totals,setTotals]=useState({}),[total,setTotal]=useState(0),[offset,setOffset]=useState(0);
  const [filter,setFilter]=useState(''),[search,setSearch]=useState(''),[selection,setSelection]=useState(null);
  const [error,setError]=useState(''),[notice,setNotice]=useState(''),[revision,setRevision]=useState(0);
  const [activity,setActivity]=useState([]),[health,setHealth]=useState({}),[telemetry,setTelemetry]=useState({}),[schema,setSchema]=useState(null);
  const size=10;
  function navigate(next) {
    if(next===page) return;
    setPage(next);setError('');setOffset(0);setNotice('');
    history.pushState(null,'',endpoints[next]);
  }
  useEffect(()=>{
    const listener=()=>{setPage(Object.keys(endpoints).find((key)=>endpoints[key]===location.pathname)??'Overview');setOffset(0);setError('')};
    window.addEventListener('popstate',listener);return ()=>window.removeEventListener('popstate',listener);
  },[]);
  useEffect(()=>{
    let current=true;
    async function load() {
      try {
        if (page==='Overview'||page==='Accounts') {
          const params=new URLSearchParams({limit:String(page==='Overview'?5:size),offset:String(page==='Overview'?0:offset)});
          if(page==='Accounts'&&search) params.set('q',search);
          if(page==='Accounts'&&filter) params.set('status',filter);
          const [counts,list]=await Promise.all([api('/api/summary'),api('/api/accounts/search?'+params)]);
          if(current){setTotals(counts);setRows(list.items);setTotal(list.total)}
        } else if (page==='Activity') {
          const data=await api('/api/activity');if(current) setActivity(data.items);
        } else if (page==='Service status') {
          const results=await Promise.allSettled([api('/health'),api('/ready'),api('/api/activity'),api('/api/telemetry')]);
          if(current){setHealth(Object.fromEntries(['Account API','Account database','Activity API'].map((name,i)=>[name,results[i].status==='fulfilled'])));setTelemetry(results[3].value??{})}
        } else {
          const data=await api('/openapi.json');if(current) setSchema(data);
        }
      } catch (reason) {if(current)setError(reason.message)}
    }
    load();
    const interval=page==='Activity'||page==='Service status'?setInterval(load,3000):null;
    return ()=>{current=false;if(interval) clearInterval(interval)};
  },[page,filter,search,offset,revision]);
  async function select(id) {
    try {setSelection({record:await api('/api/accounts/'+id)})}
    catch (reason) {setError(reason.message)}
  }
  const descriptions={Overview:'Track customer accounts, lifecycle changes and service health.',Accounts:'Search, review and manage customer records.',Activity:'Review account lifecycle events delivered by the Activity service.','Service status':'Check readiness and inspect live account API telemetry.','API reference':'Inspect the OpenAPI contract published by the Account service.'};
  const stats=[['Total accounts','total',Users],['Active','active',CircleCheck],['Pending','pending',Activity],['Inactive','inactive',Contact]];
  return <div className="layout">
    <aside><div className="brand"><div className="brand-icon"><ShieldCheck size={22}/></div><div>AccountOps<small>Account management</small></div></div>
      <nav aria-label="Main menu">{Object.keys(endpoints).map((name)=>{const Icon=icons[name];return <button key={name} className={page===name?'selected':''} onClick={()=>navigate(name)}><Icon size={18}/>{name}</button>})}</nav>
      <div className="aside-footer"><span className="online"/>Local demonstration</div>
    </aside>
    <main><div className="topbar"><span>Operations workspace</span><span className="workspace"><span className="online"/> Synthetic data</span></div>
      <div className="content">
        <header className="spread hero"><div><h1>{page==='Overview'?'Account overview':page}</h1><p>{descriptions[page]}</p></div>
          {(page==='Overview'||page==='Accounts')&&<button className="primary" onClick={()=>setSelection({})}><Plus size={18}/>New account</button>}</header>
        {error&&<div className="message error" role="alert">{error}</div>}
        {notice&&<div className="message success" role="status">{notice}</div>}
        {page==='Overview'&&<div className="stats">{stats.map(([label,key,Icon])=><section className="card metric" key={key}><span className={'metric-icon '+key}><Icon size={19}/></span><p>{label}</p><strong>{totals[key]??'—'}</strong></section>)}</div>}
        {(page==='Overview'||page==='Accounts')&&<section className="card">
          <div className="spread section-head"><div><h2>{page==='Overview'?'Recent accounts':'Account directory'}</h2><p>{page==='Overview'?'Most recently registered customers.':total+' matching accounts'}</p></div>
            {page==='Overview'&&<button className="secondary" onClick={()=>navigate('Accounts')}>View all accounts <ArrowUpRight size={16}/></button>}</div>
          {page==='Accounts'&&<div className="filters"><label className="search"><span className="sr">Search accounts</span><Search size={17}/><input placeholder="Search name, email or company" value={search} onChange={(e)=>{setSearch(e.target.value);setOffset(0)}}/></label>
            <label className="filter"><span className="sr">Filter by status</span><select value={filter} onChange={(e)=>{setFilter(e.target.value);setOffset(0)}}><option value="">All statuses</option>{statusOptions.map((item)=><option key={item}>{item}</option>)}</select><ChevronDown size={14}/></label></div>}
          <AccountTable rows={rows} onSelect={select}/>
          {page==='Accounts'&&total>size&&<div className="actions page-controls"><button className="secondary" disabled={offset===0} onClick={()=>setOffset(offset-size)}><ArrowLeft size={15}/>Previous</button><span>{offset+1}–{Math.min(offset+size,total)} of {total}</span><button className="secondary" disabled={offset+size>=total} onClick={()=>setOffset(offset+size)}>Next</button></div>}
        </section>}
        {page==='Activity'&&<section className="card"><div className="section-head"><h2>Activity history</h2></div><div className="table-wrap"><table><thead><tr><th>Action</th><th>Account</th><th>Customer</th><th>Recorded time</th></tr></thead><tbody>{activity.map((event)=><tr key={event.id}><td className="capitalize">{event.action}</td><td>AO-{String(event.account_id).padStart(4,'0')}</td><td>{event.name}</td><td>{new Date(event.occurred_at).toLocaleString()}</td></tr>)}</tbody></table>{!activity.length&&<p className="empty">No delivered activity yet.</p>}</div></section>}
        {page==='Service status'&&<><div className="stats service-grid">{Object.entries(health).map(([name,ok])=><section className="card metric" key={name}><p>{name}</p><Badge status={ok?'active':'inactive'}/></section>)}</div><div className="stats">{Object.entries({'Requests':telemetry.requests,'Requests / second':telemetry.requests_per_second,'Mean duration (ms)':telemetry.mean_ms,'Server error (%)':telemetry.error_percent}).map(([name,value])=><section className="card metric" key={name}><p>{name}</p><strong>{value??'—'}</strong></section>)}</div><a href="/metrics">Prometheus metrics</a></>}
        {page==='API reference'&&<section className="card"><div className="spread section-head"><div><h2>{schema?.info?.title??'OpenAPI'}</h2><p>Version {schema?.info?.version??'—'}</p></div><a className="secondary" href="/openapi.json">OpenAPI JSON <ArrowUpRight size={16}/></a></div>
          <div className="api-list">{Object.entries(schema?.paths??{}).flatMap(([path,methods])=>Object.entries(methods).map(([method,definition])=><details key={method+path}><summary><strong className={'method '+method}>{method.toUpperCase()}</strong><code>{path}</code><span>{definition.summary}</span></summary><pre>{JSON.stringify(definition,null,2)}</pre></details>))}</div></section>}
      </div><footer>AccountOps · independent IBM DevOps capstone demonstration</footer>
    </main>{selection&&<Dialog selection={selection} dismiss={()=>setSelection(null)} refresh={(message)=>{setSelection(null);setNotice(message);setError('');setRevision(revision+1)}}/>}
  </div>;
}

createRoot(document.getElementById('root')).render(<App/>);
