from flask import Flask, render_template, request

app = Flask(__name__)

def convert(value, conversion):

    if conversion == "m_to_ft":
        return value * 3.28084

    elif conversion == "ft_to_m":
        return value / 3.28084

    elif conversion == "kg_to_lb":
        return value * 2.20462

    elif conversion == "lb_to_kg":
        return value / 2.20462

    elif conversion == "c_to_f":
        return (value * 9/5) + 32

    elif conversion == "f_to_c":
        return (value - 32) * 5/9

    return None


@app.route("/", methods=["GET","POST"])
def home():

    result = None

    if request.method == "POST":
        value = float(request.form["value"])
        conversion = request.form["conversion"]
        result = convert(value, conversion)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8080)
