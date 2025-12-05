from flask import Blueprint, request, jsonify
from ..models import Volunteer, db

volunteer_bp = Blueprint('volunteers', __name__)

@volunteer_bp.route('/', methods=['GET'])
def all_volunteers():
    items = Volunteer.query.order_by(Volunteer.created_at.desc()).all()
    return jsonify([v.to_dict() for v in items])

@volunteer_bp.route('/', methods=['POST'])
def create_volunteer():
    data = request.get_json() or {}
    name = data.get('name')
    phone = data.get('phone','')
    area = data.get('area_of_interest','')
    avail = data.get('availability','')
    if not name:
        return jsonify({'msg':'Missing name'}), 400
    v = Volunteer(name=name, phone=phone, area_of_interest=area, availability=avail)
    db.session.add(v)
    db.session.commit()
    return jsonify(v.to_dict()), 201
