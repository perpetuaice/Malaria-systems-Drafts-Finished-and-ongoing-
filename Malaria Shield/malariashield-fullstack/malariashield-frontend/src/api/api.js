export const API_BASE = "http://127.0.0.1:5000/api";

export async function postSymptoms(payload){
  const res = await fetch(`${API_BASE}/symptoms/`, {
    method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(payload)
  });
  return res.json();
}

export async function getReports(){
  const res = await fetch(`${API_BASE}/reports/`);
  return res.json();
}

export async function postReport(payload){
  const res = await fetch(`${API_BASE}/reports/`, {
    method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(payload)
  });
  return res.json();
}
