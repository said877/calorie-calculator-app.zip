from flask import Flask, render_template, request

app = Flask(__name__)

def to_metric(weight, height, system):
    """Convert to kg/cm if user selected imperial."""
    if system == "imperial":
        kg = float(weight) * 0.45359237  # lb -> kg
        cm = float(height) * 2.54        # in -> cm
        return kg, cm
    # metric
    return float(weight), float(height)

def mifflin_st_jeor_bmr(sex, kg, cm, age):
    if sex == "male":
        return 10*kg + 6.25*cm - 5*age + 5
    else:
        return 10*kg + 6.25*cm - 5*age - 161

ACTIVITY = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "very": 1.725,
    "athlete": 1.9
}

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    errors = []
    if request.method == "POST":
        try:
            age = int(request.form.get("age", "0"))
            sex = request.form.get("sex", "male")
            system = request.form.get("system", "metric")
            activity = request.form.get("activity", "moderate")
            goal = request.form.get("goal", "maintain")
            goal_rate = float(request.form.get("goal_rate", "500"))
            weight = request.form.get("weight", "").strip()
            height = request.form.get("height", "").strip()

            if not weight or not height or age <= 0:
                errors.append("Please provide age, weight, and height.")
            else:
                kg, cm = to_metric(weight, height, system)
                bmr = mifflin_st_jeor_bmr(sex, kg, cm, age)
                tdee = bmr * ACTIVITY.get(activity, 1.55)
                # Goal adjustment
                adj = 0.0
                if goal == "lose":
                    adj = -abs(goal_rate)
                elif goal == "gain":
                    adj = abs(goal_rate)
                target = tdee + adj
                result = {
                    "bmr": round(bmr),
                    "tdee": round(tdee),
                    "target": round(target),
                    "kg": round(kg, 1),
                    "cm": round(cm, 1),
                }
        except Exception as e:
            errors.append(f"Error: {e}")

    return render_template("index.html", result=result, errors=errors)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
