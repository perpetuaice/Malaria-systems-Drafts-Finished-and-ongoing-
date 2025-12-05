from flask import Blueprint, request, jsonify
from ..models import SymptomEntry, db
import json

sym_bp = Blueprint('symptoms', __name__)

def compute_score(symptoms, duration_days, exposure):
    mapping = {'fever':2, 'chills':1, 'headache':1, 'sweating':1, 'vomiting':1, 'body aches':1}
    score = sum(mapping.get(s.lower(),0) for s in symptoms)
    if duration_days > 2: score += 1
    if exposure: score += 2
    return score

@sym_bp.route('/', methods=['POST'])
def check_symptoms():
    data = request.get_json() or {}
    symptoms = data.get('symptoms', [])
    duration_days = data.get('duration_days', 0)
    exposure = data.get('exposure', False)
    score = compute_score(symptoms, duration_days, exposure)
    if score >= 4:
        advice = "High risk — please visit nearest clinic and get a malaria test."
    elif score >= 2:
        advice = "Moderate risk — monitor symptoms and use prevention."
    else:
        advice = "Low risk — practice mosquito prevention."
    entry = SymptomEntry(user_id=None, symptoms=json.dumps(symptoms), duration_days=duration_days, exposure=exposure, score=score, advice=advice)
    db.session.add(entry)
    db.session.commit()
    return jsonify(entry.to_dict()), 201
