import React, {useState, useEffect} from 'react';
import { postReport, getReports } from '../api/api';

export default function ReportForm(){
    const [title, setTitle] = useState('');
    const [description, setDescription] = useState('');
    const [lat, setLat] = useState('');
    const [lon, setLon] = useState('');
    const [image, setImage] = useState('');
    const [reports, setReports] = useState([]);

    useEffect(()=>{ getReports().then(setReports); }, []);

    const submit = async ()=>{
        const data = await postReport({title, description, latitude: Number(lat)||None, longitude: Number(lon)||None, image_url: image});
        setReports([data, ...reports]);
        setTitle(''); setDescription(''); setLat(''); setLon(''); setImage('');
    };

    return (
        <div style={{maxWidth:720, margin:'0 auto'}}>
            <h2>Report Breeding Site</h2>
            <div className="card">
                <input placeholder="Title" value={title} onChange={e=>setTitle(e.target.value)} />
                <textarea placeholder="Description" value={description} onChange={e=>setDescription(e.target.value)} />
                <input placeholder="Latitude" value={lat} onChange={e=>setLat(e.target.value)} />
                <input placeholder="Longitude" value={lon} onChange={e=>setLon(e.target.value)} />
                <input placeholder="Image URL (optional)" value={image} onChange={e=>setImage(e.target.value)} />
                <button onClick={submit}>Submit Report</button>
            </div>
            <h3>Recent Reports</h3>
            {reports.map(r=> <div className="card" key={r.id}><strong>{r.title}</strong><div>{r.description}</div></div>)}
        </div>
        );
}
