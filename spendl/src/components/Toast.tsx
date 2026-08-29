import type React from 'react';
import {createContext,useContext,useState} from 'react';
const C=createContext<(m:string,t?:'error'|'success')=>void>(()=>{});
export function ToastProvider({children}:{children:React.ReactNode}){const [items,setItems]=useState<{id:number,m:string,t:string}[]>([]); const push=(m:string,t:any='success')=>{const id=Date.now();setItems(x=>[...x,{id,m,t}]);setTimeout(()=>setItems(x=>x.filter(i=>i.id!==id)),3000)};return <C.Provider value={push}>{children}<div className="toast-stack">{items.map(i=><div key={i.id} className={`toast ${i.t}`}><i/>{i.m}</div>)}</div></C.Provider>}
export const useToast=()=>useContext(C);
