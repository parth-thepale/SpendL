import { useEffect, useMemo, useState } from 'react';
import { ArrowDownRight, ArrowUpRight, BarChart3, ChevronRight, Plus, Receipt, Wallet, MessageCircle } from 'lucide-react';
import { dashboardApi, analyticsApi } from '../api';
import { money, date } from '../lib/format';
import { PageTitle, SectionTitle } from '../components/Page';
import { Button, Card, Skeleton } from '../components/UI';
import { Link } from 'react-router-dom';

const fallback = { total_balance: 0, total_income: 0, total_expenses: 0, monthly_spending: 0, monthly_budget: 0, remaining_monthly_budget: 0, budget_usage_percentage: 0, recent_transactions: [] };

export default function Dashboard() {
  const [d, setD] = useState<any>(null);
  const [daily, setDaily] = useState<any[]>([]);
  useEffect(() => {
    Promise.all([dashboardApi.get(), analyticsApi.daily()]).then(([a, b]) => { setD({ ...fallback, ...a.data }); setDaily(Array.isArray(b.data) ? b.data : []); }).catch(() => setD(fallback));
  }, []);
  const x = d || fallback;
  const pct = Number(x.budget_usage_percentage || 0);
  const chart = useMemo(() => {
    if (!daily.length) return [];
    const step = Math.max(1, Math.ceil(daily.length / 7));
    return daily.filter((_, i) => i % step === 0 || i === daily.length - 1).slice(0, 8);
  }, [daily]);
  const max = Math.max(1, ...chart.map((v) => Number(v.spending || 0)));
  return <div className="page">
    <PageTitle title={`Good ${new Date().getHours() < 12 ? 'morning' : new Date().getHours() < 18 ? 'afternoon' : 'evening'}.`} subtitle="Here’s your financial overview." action={<Link to="/patty"><Button><MessageCircle size={17}/>Ask Patty</Button></Link>}/>
    <div className="hero-balance"><div><span className="eyebrow">TOTAL BALANCE</span><h2>{d ? money(x.total_balance) : <Skeleton className="num-sk"/>}</h2><p><span className={Number(x.total_balance) >= 0 ? 'positive' : 'negative'}>{Number(x.total_balance) >= 0 ? 'Positive balance' : 'Balance needs attention'}</span> · across your SpendL account</p></div><div className="hero-orbit"><div className="orbit-inner"><Wallet size={23}/></div></div></div>
    <div className="kpi-grid">{[["Income",x.total_income,'positive',ArrowUpRight,"All recorded income"],["Expenses",x.total_expenses,'negative',ArrowDownRight,"All recorded spending"],["Remaining budget",x.remaining_monthly_budget,Number(x.remaining_monthly_budget)<0?'negative':'cyan',Wallet,"Current month"]].map(([label,val,kind,I,sub]:any)=><Card className="kpi" key={label}><div className={`kpi-icon ${kind}`}><I size={18}/></div><div><span>{label}</span><strong>{d ? money(val) : <Skeleton className="money-sk"/>}</strong><small>{sub}</small></div></Card>)}</div>
    <div className="dashboard-grid"><Card className="spend-panel"><SectionTitle title="Spending overview" sub="Current month activity" action={<Link className="text-link" to="/analytics">View analytics <ChevronRight size={15}/></Link>}/>{chart.length ? <div className="real-chart">{chart.map((v,i)=><div className="chart-bar" key={String(v.date)+i} style={{height:`${Math.max(8, Number(v.spending||0)/max*100)}%`}}><span>{money(v.spending)}</span></div>)}</div> : <div className="quiet-empty">No spending recorded for the current month yet.</div>}</Card>
      <Card className="budget-panel"><SectionTitle title="Budget" sub="This month" action={<Link className="text-link" to="/budgets">Manage</Link>}/><div className="budget-ring" style={{'--pct':`${Math.min(100,pct)}%`} as any}><div><strong>{pct.toFixed(0)}%</strong><span>used</span></div></div><div className="budget-meta"><div><span>Budget</span><b>{money(x.monthly_budget)}</b></div><div><span>Remaining</span><b className={Number(x.remaining_monthly_budget)<0?'negative':''}>{money(x.remaining_monthly_budget)}</b></div></div><div className={`progress ${Number(x.remaining_monthly_budget)<0?'over':pct>=80?'warn':''}`}><i style={{width:`${Math.min(100,pct)}%`}}/></div></Card></div>
    <Card className="transactions"><SectionTitle title="Recent transactions" sub="Your latest activity" action={<Link className="text-link" to="/expenses">View all <ChevronRight size={15}/></Link>}/>{x.recent_transactions?.length ? <div className="transaction-list">{x.recent_transactions.slice(0,10).map((t:any,i:number)=><div className="tx" key={`${t.type}-${t.id}-${i}`}><div className={`tx-icon ${t.type==='income'?'income':''}`}><Receipt size={17}/></div><div className="tx-main"><strong>{t.name || 'Transaction'}</strong><span>{t.category_or_source || 'General'} · {date(t.date)}</span></div><b className={t.type==='income'?'positive':'negative'}>{t.type==='income'?'+':'-'}{money(Math.abs(Number(t.amount||0)))}</b></div>)}</div> : <div className="quiet-empty">No recent transactions yet. Add an expense or income to start seeing your activity here.</div>}</Card>
    <div className="quick-actions"><Link to="/expenses"><Button variant="secondary"><Plus size={17}/>Add expense</Button></Link><Link to="/income"><Button variant="secondary"><Plus size={17}/>Add income</Button></Link><Link to="/analytics"><Button variant="secondary"><BarChart3 size={17}/>Analytics</Button></Link></div>
  </div>;
}
