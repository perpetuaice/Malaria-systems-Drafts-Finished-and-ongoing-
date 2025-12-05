from flask import Blueprint, request, jsonify
from ..models import Article, db

article_bp = Blueprint('articles', __name__)

@article_bp.route('/', methods=['GET'])
def all_articles():
    items = Article.query.order_by(Article.created_at.desc()).all()
    return jsonify([a.to_dict() for a in items])

@article_bp.route('/', methods=['POST'])
def create_article():
    data = request.get_json() or {}
    title = data.get('title')
    content = data.get('content','')
    if not title:
        return jsonify({'msg':'Missing title'}), 400
    a = Article(title=title, content=content)
    db.session.add(a)
    db.session.commit()
    return jsonify(a.to_dict()), 201
