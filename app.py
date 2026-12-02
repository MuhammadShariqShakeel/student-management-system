
from flask import Flask, render_template
from routes import student_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(student_bp)

    @app.route("/")
    def home():
        return render_template("index.html")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
