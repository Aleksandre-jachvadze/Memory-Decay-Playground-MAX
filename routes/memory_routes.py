from flask import Blueprint, render_template, request, redirect
from app import db
from models.memory import Memory
from utils.decay_utils import apply_decay
from utils.collision_utils import check_collision

memory_bp = Blueprint('memory', __name__)

@memory_bp.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        content = request.form.get("content")
        if content:
            m = Memory(content=content, volatility=0.02)
            db.session.add(m)
            db.session.commit()
        return redirect("/")

    memories = Memory.query.order_by(Memory.created_at.desc()).all()
    for m in memories:
        apply_decay(m)
    check_collision(memories)
    db.session.commit()
    memories = [m for m in memories if m.strength > 0.05]

    return render_template("index.html", memories=memories)

@memory_bp.route("/touch/<int:id>")
def touch(id):
    m = Memory.query.get_or_404(id)
    m.strength = min(m.strength + 0.4, 1.0)
    m.last_accessed = datetime.utcnow()
    m.false_revival()
    db.session.commit()
    return redirect("/")
