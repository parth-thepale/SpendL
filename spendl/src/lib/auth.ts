export const token=()=>localStorage.getItem('spendl_token');
export const user=()=>{try{return JSON.parse(localStorage.getItem('spendl_user')||'null')}catch{return null}};
export const saveSession=(t:string,u:any)=>{localStorage.setItem('spendl_token',t);localStorage.setItem('spendl_user',JSON.stringify(u));};
export const logout=()=>{localStorage.removeItem('spendl_token');localStorage.removeItem('spendl_user');location.href='/login';};
