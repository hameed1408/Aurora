from flask import Blueprint, render_template

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
@main_bp.route('/<path:path>')
def index(path=None):
    return render_template('index.html')
