import React, {useState} from 'react';

export default function LoginRegister({onAuth}){
    const [isLogin, setIsLogin] = useState(true);
    const [form, setForm] = useState({email:'', password:'', username:''});
    const submit = async (e)=>{
        e.preventDefault();
        const base = 'http://127.0.0.1:5000/api/auth';
        const url = isLogin ? `${base}/login` : `${base}/register`;
        const res = await fetch(url, {
            method:'POST',
            headers:{'Content-Type':'application/json'},
            body: JSON.stringify(isLogin ? {email:form.email, password:form.password} : {email:form.email, password:form.password, username:form.username})
        });
        const data = await res.json();
        if(data.token){
            onAuth(data.token, data.user);
        } else {
            alert(data.msg || 'Error');
        }
    };
    return (
        <div className="card" style={{maxWidth:480, margin:'16px auto'}}>
            <h2>{isLogin ? 'Login' : 'Register'}</h2>
            {!isLogin && <input placeholder="Username" value={form.username} onChange={e=>setForm({...form, username:e.target.value})} />}
            <input placeholder="Email" value={form.email} onChange={e=>setForm({...form, email:e.target.value})} />
            <input placeholder="Password" type="password" value={form.password} onChange={e=>setForm({...form, password:e.target.value})} />
            <button onClick={submit}>{isLogin ? 'Login' : 'Register'}</button>
            <p style={{textAlign:'center', marginTop:8}}><a href="#" onClick={(e)=>{e.preventDefault(); setIsLogin(!isLogin);}}>{isLogin ? "Create an account" : "Have an account? Log in"}</a></p>
        </div>
    );
}
