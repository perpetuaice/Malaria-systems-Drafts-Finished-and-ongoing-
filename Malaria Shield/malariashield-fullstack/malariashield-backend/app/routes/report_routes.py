from flask import Blueprint, request, jsonify
from ..models import BreedingReport, db

report_bp = Blueprint('reports', __name__)

@report_bp.route('/', methods=['GET'])
def all_reports():
    items = BreedingReport.query.order_by(BreedingReport.created_at.desc()).all()
    return jsonify([r.to_dict() for r in items])

@report_bp.route('/', methods=['POST'])
def create_report():
    data = request.get_json() or {}
    title = data.get('title')
    description = data.get('description','')
    lat = data.get('latitude')
    lon = data.get('longitude')
    img = data.get('image_url','')
    if not title:
        return jsonify({'msg':'Missing title'}), 400
    r = BreedingReport(title=title, description=description, latitude=lat, longitude=lon, image_url=img)
    db.session.add(r)
    db.session.commit()
    return jsonify(r.to_dict()), 201

@report_bp.route('/<int:rid>/resolve', methods=['PUT'])
def resolve_report(rid):
    r = BreedingReport.query.get_or_404(rid)
    r.status = 'resolved'
    db.session.commit()
    return jsonify({'msg':'resolved'})
