import { FormEvent, useState } from 'react';
import { Link, useNavigate, useSearchParams } from 'react-router-dom';
import { ArrowRight, Eye, EyeOff, ShieldCheck } from 'lucide-react';
import { authApi } from '../api';
import { msg } from '../api/client';
import { saveSession } from '../lib/auth';
import { Button, Input } from '../components/UI';

function AuthLayout({ children, title, sub }: { children: React.ReactNode; title: string; sub: string }) {
  return <div className="auth-page"><div className="auth-glow"/><div className="auth-brand"><img src="/spendl-logo.png" alt="SpendL" className="auth-logo"/></div><div className="auth-grid"><div className="auth-pitch"><span className="kicker">A calmer way to manage money</span><h1>Know your money.<br/><i>Move smarter.</i></h1><p>Track spending, understand patterns and make better decisions from one beautifully simple financial workspace.</p><div className="trust"><ShieldCheck size={18}/><span>Your financial workspace is private to your account.</span></div></div><div className="auth-card"><span className="eyebrow">WELCOME TO SPENDL</span><h2>{title}</h2><p>{sub}</p>{children}</div></div></div>;
}

function Password({ label='Password', value, onChange }: { label?: string; value: string; onChange: (e: React.ChangeEvent<HTMLInputElement>)=>void }) {
  const [show,setShow]=useState(false);
  return <label className="field pass"><span>{label}</span><input type={show?'text':'password'} value={value} onChange={onChange} required/><button type="button" onClick={()=>setShow(x=>!x)}>{show?<EyeOff size={17}/>:<Eye size={17}/>}</button></label>;
}

export function Login(){
 const [email,setEmail]=useState(''),[password,setPassword]=useState(''),[busy,setBusy]=useState(false),[err,setErr]=useState('');const nav=useNavigate();
 const submit=async(e:FormEvent)=>{e.preventDefault();setBusy(true);setErr('');try{const r=await authApi.login({email,password});saveSession(r.data.access_token,{email});const u=await authApi.me();localStorage.setItem('spendl_user',JSON.stringify(u.data));nav('/')}catch(e){setErr(msg(e))}finally{setBusy(false)}};
 return <AuthLayout title="Welcome back" sub="Sign in to your financial workspace."><form onSubmit={submit} className="auth-form"><Input label="Email" type="email" value={email} onChange={e=>setEmail(e.target.value)} placeholder="you@example.com"/><Password value={password} onChange={e=>setPassword(e.target.value)}/>{err&&<div className="form-error">{err}</div>}<div className="form-row"><span/><Link to="/forgot-password">Forgot password?</Link></div><Button disabled={busy}>{busy?'Signing in…':'Sign in'}<ArrowRight size={17}/></Button></form><div className="auth-foot">New to SpendL? <Link to="/signup">Create an account</Link></div></AuthLayout>;
}

export function Signup(){
 const [name,setName]=useState(''),[email,setEmail]=useState(''),[password,setPassword]=useState(''),[confirm,setConfirm]=useState(''),[err,setErr]=useState(''),[busy,setBusy]=useState(false);const nav=useNavigate();
 const submit=async(e:FormEvent)=>{e.preventDefault();if(password!==confirm){setErr('Passwords do not match.');return}setBusy(true);setErr('');try{await authApi.signup({name,email,password});nav('/login')}catch(e){setErr(msg(e))}finally{setBusy(false)}};
 return <AuthLayout title="Create your account" sub="A private space for your money, insights and goals."><form onSubmit={submit} className="auth-form"><Input label="Name" value={name} onChange={e=>setName(e.target.value)} placeholder="Your name"/><Input label="Email" type="email" value={email} onChange={e=>setEmail(e.target.value)} placeholder="you@example.com"/><Password value={password} onChange={e=>setPassword(e.target.value)}/><Password label="Confirm password" value={confirm} onChange={e=>setConfirm(e.target.value)}/>{err&&<div className="form-error">{err}</div>}<Button disabled={busy}>{busy?'Creating…':'Create account'}<ArrowRight size={17}/></Button></form><div className="auth-foot">Already have an account? <Link to="/login">Sign in</Link></div></AuthLayout>;
}

export function Forgot(){
 const [email,setEmail]=useState(''),[done,setDone]=useState(false),[busy,setBusy]=useState(false),[err,setErr]=useState('');
 const submit=async(e:FormEvent)=>{e.preventDefault();setBusy(true);setErr('');try{await authApi.forgot({email});setDone(true)}catch(e){setErr(msg(e))}finally{setBusy(false)}};
 return <AuthLayout title="Reset your password" sub="We’ll send reset instructions if the account exists."><form onSubmit={submit} className="auth-form"><Input label="Email" type="email" value={email} onChange={e=>setEmail(e.target.value)} required/><Button disabled={busy}>{busy?'Sending…':'Send reset link'}</Button>{err&&<div className="form-error">{err}</div>}{done&&<div className="success-note">If that email exists, reset instructions have been sent.</div>}</form><div className="auth-foot"><Link to="/login">Back to sign in</Link></div></AuthLayout>;
}

export function Reset(){
 const [sp]=useSearchParams();const [token,setToken]=useState(sp.get('token')||''),[password,setPassword]=useState(''),[done,setDone]=useState(false),[busy,setBusy]=useState(false),[err,setErr]=useState('');const nav=useNavigate();
 const submit=async(e:FormEvent)=>{e.preventDefault();setBusy(true);setErr('');try{await authApi.reset({token,new_password:password});setDone(true);setTimeout(()=>nav('/login'),1200)}catch(e){setErr(msg(e))}finally{setBusy(false)}};
 return <AuthLayout title="Choose a new password" sub="Enter your reset token and a new password."><form onSubmit={submit} className="auth-form"><Input label="Reset token" value={token} onChange={e=>setToken(e.target.value)} required/><Password value={password} onChange={e=>setPassword(e.target.value)}/>{err&&<div className="form-error">{err}</div>}<Button disabled={busy}>{busy?'Updating…':'Update password'}</Button>{done&&<div className="success-note">Password updated. Redirecting to sign in…</div>}</form></AuthLayout>;
}
