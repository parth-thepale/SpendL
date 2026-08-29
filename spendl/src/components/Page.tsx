import type React from 'react';
import {CalendarDays} from 'lucide-react';
export function PageTitle({title,subtitle,action}:{title:string,subtitle?:string,action?:React.ReactNode}){return <header className="page-head"><div><div className="eyebrow"><span className="dot"/>PERSONAL FINANCE</div><h1>{title}</h1>{subtitle&&<p>{subtitle}</p>}</div><div className="head-right"><span className="date-chip"><CalendarDays size={15}/>{new Date().toLocaleDateString('en-IN',{weekday:'short',day:'numeric',month:'short'})}</span>{action}</div></header>}
export function SectionTitle({title,sub,action}:{title:string,sub?:string,action?:React.ReactNode}){return <div className="section-title"><div><h2>{title}</h2>{sub&&<span>{sub}</span>}</div>{action}</div>}
