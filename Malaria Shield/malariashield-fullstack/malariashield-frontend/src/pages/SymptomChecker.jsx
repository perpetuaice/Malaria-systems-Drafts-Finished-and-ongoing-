import React, {useState} from 'react';
import { postSymptoms } from '../api/api';

const COMMON = ['fever','chills','headache','sweating','vomiting','body aches'];

export default function SymptomChecker(){
    const [selected, setSelected] = useState([]);
    const [duration, setDuration] = useState(1);
    const [exposure, setExposure] = useState(false);
    const [result, setResult] = useState(null);

    const toggle = (s)=>{
        if(selected.includes(s)) setSelected(selected.filter(x=>x!==s));
        else setSelected([...selected, s]);
    };

    const submit = async ()=>{
        const data = await postSymptoms({symptoms:selected, duration_days: duration, exposure});
        setResult(data);
    };

    return (
        <div style={{maxWidth:720, margin:'0 auto'}}>
            <h2>Symptom Checker</h2>
            <div className="card">
                <p>Select symptoms:</p>
                {COMMON.map(s=> <label key={s} style={{display:'block'}}><input type="checkbox" checked={selected.includes(s)} onChange={()=>toggle(s)} /> {s}</label>)}
                <p>Duration (days): <input type="number" value={duration} onChange={e=>setDuration(Number(e.target.value))} min={0} /></p>
                <p><label><input type="checkbox" checked={exposure} onChange={e=>setExposure(e.target.checked)} /> Recent mosquito exposure</label></p>
                <button onClick={submit}>Check</button>
            </div>
            {result && <div className="card"><h3>Result</h3><p>Score: {result.score}</p><p>{result.advice}</p></div>}
        </div>
    );
}
