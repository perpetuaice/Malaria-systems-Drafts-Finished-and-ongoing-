import React, {useState, useEffect} from 'react';
import SymptomChecker from './pages/SymptomChecker';
import ReportForm from './pages/ReportForm';
import Dashboard from './pages/Dashboard';
import LoginRegister from './pages/LoginRegister';

export default function App(){
    const [page, setPage] = useState('home');
    const [token, setToken] = useState(localStorage.getItem('ms_token') || '');

    return (
        <div>
            <header>
                <h1 style={{display:'inline'}}>MalariaShield</h1>
                <div style={{float:'right'}}>
                    <button onClick={()=>setPage('home')}>Home</button>
                    <button onClick={()=>setPage('symptom')}>Symptom Checker</button>
                    <button onClick={()=>setPage('report')}>Report Breeding Site</button>
                    <button onClick={()=>setPage('dashboard')}>Dashboard</button>
                </div>
            </header>
            <main style={{padding:16}}>
                {!token ? <LoginRegister onAuth={(t,u)=>{ setToken(t); localStorage.setItem('ms_token', t); }} /> : null}
                {page==='symptom' && <SymptomChecker />}
                {page==='report' && <ReportForm />}
                {page==='dashboard' && <Dashboard />}
                {page==='home' && <div className='card'><h2>Welcome to MalariaShield</h2><p>Use the symptom checker, report breeding sites, and sign up as a volunteer.</p></div>}
            </main>
        </div>
    );
}
