from flask import Flask, render_template, request, redirect, url_for
from database import init_db, add_feedback, get_all_feedback

app = Flask(__name__, template_folder='../templates', static_folder='../static')

@app.route('/')
def index():
    feedbacks = get_all_feedback()
    return render_template('index.html', feedbacks=feedbacks)

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name', '').strip()
    feedback = request.form.get('feedback', '').strip()
    if name and feedback:
        add_feedback(name, feedback)
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=False)
