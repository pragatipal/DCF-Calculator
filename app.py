from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        try:
            fcff_values = [float(request.form[f"fcff{i+1}"]) for i in range(5)]
            wacc = float(request.form["wacc"]) / 100
            g = float(request.form["g"]) / 100
            debt = float(request.form["debt"])
            cash = float(request.form["cash"])
            shares = float(request.form["shares"])

            last_fcff = fcff_values[-1]
            terminal_value = last_fcff * (1 + g) / (wacc - g)
            npv_fcff = sum(fcff / ((1 + wacc) ** (i + 1)) for i, fcff in enumerate(fcff_values))
            pv_terminal = terminal_value / ((1 + wacc) ** 5)
            enterprise_value = npv_fcff + pv_terminal
            equity_value = enterprise_value - debt + cash
            share_price = (equity_value*100000) / shares

            result = {
                "terminal_value": round(terminal_value, 2),
                "enterprise_value": round(enterprise_value, 2),
                "equity_value": round(equity_value, 2),
                "share_price": round(share_price, 2),
            }
        except Exception as e:
            result = {"error": str(e)}

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
1