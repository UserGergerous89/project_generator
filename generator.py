from flask import Flask, render_template, request
import pyjokes

app = Flask(__name__)

VALID_LANGUAGES = {"en", "ru"}
DEFAULT_LANGUAGE = "en"


@app.route("/")
def index():
    language = request.args.get("lang", DEFAULT_LANGUAGE)

    if language not in VALID_LANGUAGES:
        language = DEFAULT_LANGUAGE

    error = None
    try:
        joke = pyjokes.get_joke(language=language)
    except Exception:
        joke = None
        error = "Не удалось получить шутку. Попробуйте ещё раз."

    return render_template(
        "html.html",
        joke=joke,
        error=error,
        language=language,
        languages=sorted(VALID_LANGUAGES),
    )


if __name__ == "__main__":
    app.run(debug=True)