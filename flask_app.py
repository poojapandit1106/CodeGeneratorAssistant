from flask import Flask, render_template, request
import google.generativeai as genai

app = Flask(__name__)

genai.configure(api_key="AIzaSyBnHWiEG8gffoc0k1qPqbcQonM7qf3I_9Q")

model = genai.GenerativeModel("gemini-3-flash-preview")

@app.route("/", methods=["GET","POST"])
def home():

    if request.method == "POST":

        prompt = request.form["prompt"]
        language = request.form["language"]

        final_prompt = f"""
        Generate {language} code for the following task:

        {prompt}

        Provide clean and working code.
        """

        response = model.generate_content(final_prompt)

        result = response.text

        return render_template("result.html",
                               result=result,
                               language=language)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)