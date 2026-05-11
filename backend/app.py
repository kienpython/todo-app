from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone
import os

app = Flask(__name__)
CORS(app)

# ── Database config ────────────────────────────────────────
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_NAME = os.getenv('DB_NAME', 'tododb')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASS = os.getenv('DB_PASS', 'postgres')

app.config['SQLALCHEMY_DATABASE_URI'] = (
    f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# ── Model ──────────────────────────────────────────────────
class Todo(db.Model):
    __tablename__ = 'todos'

    id         = db.Column(db.Integer, primary_key=True)
    title      = db.Column(db.String(200), nullable=False)
    completed  = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc),
                           onupdate=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'id':         self.id,
            'title':      self.title,
            'completed':  self.completed,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }


# ── Routes ─────────────────────────────────────────────────

@app.route('/health', methods=['GET'])
def health():
    """Health check — dùng cho Docker/K8s liveness probe."""
    return jsonify({'status': 'ok', 'timestamp': datetime.now(timezone.utc).isoformat()})


@app.route('/api/todos', methods=['GET'])
def get_todos():
    """Lấy toàn bộ todo, mới nhất trước."""
    todos = Todo.query.order_by(Todo.created_at.desc()).all()
    return jsonify([t.to_dict() for t in todos])


@app.route('/api/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """Lấy một todo theo id."""
    todo = Todo.query.get_or_404(todo_id)
    return jsonify(todo.to_dict())


@app.route('/api/todos', methods=['POST'])
def create_todo():
    """Tạo todo mới."""
    data = request.get_json()

    if not data or not data.get('title', '').strip():
        return jsonify({'error': 'title is required'}), 400

    todo = Todo(title=data['title'].strip())
    db.session.add(todo)
    db.session.commit()
    return jsonify(todo.to_dict()), 201


@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Cập nhật title hoặc trạng thái completed."""
    todo = Todo.query.get_or_404(todo_id)
    data = request.get_json()

    if 'title' in data:
        if not data['title'].strip():
            return jsonify({'error': 'title cannot be empty'}), 400
        todo.title = data['title'].strip()

    if 'completed' in data:
        todo.completed = bool(data['completed'])

    todo.updated_at = datetime.now(timezone.utc)
    db.session.commit()
    return jsonify(todo.to_dict())


@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Xóa một todo."""
    todo = Todo.query.get_or_404(todo_id)
    db.session.delete(todo)
    db.session.commit()
    return jsonify({'message': f'Todo {todo_id} deleted'}), 200


# ── Init DB & run ──────────────────────────────────────────
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print('✅ Database tables created.')

    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug)
