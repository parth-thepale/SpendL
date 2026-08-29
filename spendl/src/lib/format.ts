export const money=(v:any)=>new Intl.NumberFormat('en-IN',{style:'currency',currency:'INR',maximumFractionDigits:0}).format(Number(v||0));
export const moneyCompact=(v:any)=>new Intl.NumberFormat('en-IN',{style:'currency',currency:'INR',notation:'compact',maximumFractionDigits:1}).format(Number(v||0));
export const date=(v:any)=>v?new Date(v).toLocaleDateString('en-IN',{day:'2-digit',month:'short',year:'numeric'}):'—';
export const currentMonth=()=>new Date().toISOString().slice(0,7);
export const monthLabel=(m:string)=>{const [y,n]=m.split('-'); return new Date(Number(y),Number(n)-1,1).toLocaleDateString('en-IN',{month:'long',year:'numeric'});};
