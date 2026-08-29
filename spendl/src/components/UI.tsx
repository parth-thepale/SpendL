import type React from 'react';
import {LoaderCircle,Search,X} from 'lucide-react';
export function Button({children,variant='primary',className='',...p}:any){return <button className={`btn btn-${variant} ${className}`} {...p}>{children}</button>}
export function IconButton({children,...p}:any){return <button className="icon-btn" {...p}>{children}</button>}
export function Card({children,className='',...p}:any){return <section className={`card ${className}`} {...p}>{children}</section>}
type InputProps = React.InputHTMLAttributes<HTMLInputElement> & { label: string };
type SelectProps = React.SelectHTMLAttributes<HTMLSelectElement> & { label: string };
type SearchInputProps = {
  value: string;
  onChange: (event: React.ChangeEvent<HTMLInputElement>) => void;
  placeholder?: string;
};

export function Input({label,...p}:InputProps){return <label className="field"><span>{label}</span><input {...p}/></label>}
export function Select({label,children,...p}:SelectProps){return <label className="field"><span>{label}</span><select {...p}>{children}</select></label>}
export function SearchInput({value,onChange,placeholder='Search'}:SearchInputProps){return <label className="search-input"><Search size={17}/><input value={value} onChange={onChange} placeholder={placeholder}/>{value&&<button type="button" aria-label="Clear search" style={{border:0,background:'transparent',color:'inherit',padding:0,display:'grid',cursor:'pointer'}} onClick={()=>onChange({target:{value:''}} as React.ChangeEvent<HTMLInputElement>)}><X size={15}/></button>}</label>}
export function Spinner(){return <LoaderCircle className="spin" size={22}/>}
export function Skeleton({className=''}:{className?:string}){return <div className={`skeleton ${className}`}/>}
export function Empty({icon,title,text,action}:{icon?:React.ReactNode,title:string,text?:string,action?:React.ReactNode}){return <div className="empty"><div className="empty-icon">{icon}</div><h3>{title}</h3>{text&&<p>{text}</p>}{action}</div>}
export function Modal({open,title,onClose,children}:{open:boolean,title:string,onClose:()=>void,children:React.ReactNode}){if(!open)return null;return <div className="modal-backdrop" onMouseDown={e=>{if(e.target===e.currentTarget)onClose()}}><div className="modal"><div className="modal-title"><div><small>SPENDL</small><h2>{title}</h2></div><IconButton onClick={onClose}><X size={18}/></IconButton></div>{children}</div></div>}
