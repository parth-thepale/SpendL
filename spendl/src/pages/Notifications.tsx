import { useEffect, useState } from 'react';
import { AlertTriangle, Bell, Check, Info, Trash2, WalletCards } from 'lucide-react';
import { notificationsApi } from '../api';
import { msg } from '../api/client';
import { date } from '../lib/format';
import { Button, Card, Empty, Skeleton } from '../components/UI';
import { PageTitle } from '../components/Page';
import { useToast } from '../components/Toast';

export default function Notifications(){
 const [items,setItems]=useState<any[]>([]),[loading,setLoading]=useState(true);const toast=useToast();
 const load=()=>{setLoading(true);notificationsApi.list().then(r=>setItems(Array.isArray(r.data)?r.data:[])).catch(e=>toast(msg(e),'error')).finally(()=>setLoading(false))};useEffect(load,[]);
 const read=async(id:number)=>{try{await notificationsApi.read(id);setItems(x=>x.map(n=>n.id===id?{...n,is_read:true}:n))}catch(e){toast(msg(e),'error')}};
 const all=async()=>{try{await notificationsApi.readAll();setItems(x=>x.map(n=>({...n,is_read:true})));toast('All notifications marked as read.')}catch(e){toast(msg(e),'error')}};
 const remove=async(id:number)=>{try{await notificationsApi.remove(id);setItems(x=>x.filter(n=>n.id!==id));toast('Notification deleted.')}catch(e){toast(msg(e),'error')}};
 const removeAll=async()=>{if(!items.length||!confirm('Delete all notifications?'))return;try{await notificationsApi.removeAll();setItems([]);toast('Notifications cleared.')}catch(e){toast(msg(e),'error')}};
 return <div className="page"><PageTitle title="Notifications" subtitle="Important signals, without the noise." action={<div className="head-actions"><Button variant="secondary" onClick={all}><Check size={16}/>Mark all read</Button><Button variant="ghost" onClick={removeAll}><Trash2 size={16}/>Clear all</Button></div>}/><Card className="notification-card"><div className="notification-head"><div><span className="eyebrow">INBOX</span><h2>Recent notifications</h2></div><span className="count-pill">{items.filter(x=>!x.is_read).length} unread</span></div>{loading?[1,2,3].map(i=><div className="notification skeleton-row" key={i}><Skeleton/><Skeleton/><Skeleton/></div>):items.length?items.map(x=><div className={`notification ${x.is_read?'':'unread'}`} key={x.id}><div className={`notif-icon ${x.type||'info'}`}>{x.type==='budget'||x.type==='budget_warning'||x.type==='warning'?<AlertTriangle size={18}/>:x.type==='success'?<WalletCards size={18}/>:<Info size={18}/>}</div><div className="notif-copy"><strong>{x.title}</strong><p>{x.message}</p><span>{date(x.created_at)}</span></div><div className="notif-actions">{!x.is_read&&<button onClick={()=>read(x.id)} title="Mark read"><Check size={16}/></button>}<button onClick={()=>remove(x.id)} title="Delete"><Trash2 size={16}/></button></div></div>):<Empty icon={<Bell/>} title="You’re all caught up" text="New financial signals and reminders will appear here."/>}</Card></div>;
}
