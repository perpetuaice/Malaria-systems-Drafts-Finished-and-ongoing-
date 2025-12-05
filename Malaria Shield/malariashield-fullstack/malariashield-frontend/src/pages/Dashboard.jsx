import React, {useState, useEffect} from 'react';
import { getReports } from '../api/api';

export default function Dashboard(){
    const [reports, setReports] = useState([]);
    useEffect(()=>{ getReports().then(setReports); }, []);
    return (
        <div style={{maxWidth:900, margin:'0 auto'}}>
            <h2>Admin Dashboard (sample)</h2>
            <div className='card'>
                <h3>Recent Breeding Reports</h3>
                {reports.map(r=> <div key={r.id} className='card'><strong>{r.title}</strong><div>Status: {r.status}</div></div>)}
            </div>
        </div>
    );
}
