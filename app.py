from flask import Flask, request, render_template_string, redirect
from datetime import datetime

app = Flask(__name__)

# ================= الخدمات =================
services = [
    "تحليل دم",
    "فيتامينات",
    "سكر",
    "فحص شامل"
]

# ================= الدكاترة (معدّلين) =================
doctors = [
    {
        "name": "د. لينة بنت سعد الأحْمري",
        "days": ["الأحد", "الإثنين"],
        "start": 17,
        "end": 21
    },
    {
        "name": "د. أنس",
        "days": ["الثلاثاء", "الأربعاء"],
        "start": 16,
        "end": 20
    }
]

# ================= الحجوزات =================
bookings = []

# ================= الصفحة =================
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        name = request.form["name"]
        service = request.form["service"]
        doctor = request.form["doctor"]
        date = request.form["date"]
        time = request.form["time"]

        booking = {
            "name": name,
            "service": service,
            "doctor": doctor,
            "date": date,
            "time": time,
            "created": str(datetime.now())
        }

        bookings.append(booking)

        return redirect("/")

    return render_template_string(HTML, services=services, doctors=doctors, bookings=bookings)


# ================= الواجهة =================
HTML = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<title>نظام عافية الذكي</title>

<style>
body{
    margin:0;
    font-family:Arial;
    background: linear-gradient(135deg,#0f172a,#0ea5e9,#22c55e);
    min-height:100vh;
}

.header{
    text-align:center;
    color:white;
    padding:25px;
    font-size:26px;
    font-weight:bold;
}

.card{
    width:400px;
    margin:auto;
    background:white;
    padding:25px;
    border-radius:18px;
    box-shadow:0 20px 50px rgba(0,0,0,0.3);
}

input,select{
    width:100%;
    padding:12px;
    margin:8px 0;
    border-radius:10px;
    border:1px solid #ddd;
}

button{
    width:100%;
    padding:12px;
    background:linear-gradient(90deg,#0ea5e9,#22c55e);
    color:white;
    border:none;
    border-radius:10px;
    font-size:16px;
    cursor:pointer;
}

table{
    width:92%;
    margin:40px auto;
    background:white;
    border-collapse:collapse;
    border-radius:12px;
    overflow:hidden;
}

th{
    background:#0ea5e9;
    color:white;
    padding:12px;
}

td{
    padding:10px;
    text-align:center;
}
</style>
</head>

<body>

<div class="header">
🏥 نظام عافية الذكي للحجوزات
</div>

<div class="card">

<form method="POST">

<input name="name" placeholder="اسم المريض" required>

<select name="service">
{% for s in services %}
<option>{{s}}</option>
{% endfor %}
</select>

<select name="doctor">
{% for d in doctors %}
<option>{{d.name}}</option>
{% endfor %}
</select>

<input type="date" name="date" required>
<input type="time" name="time" required>

<button>تأكيد الحجز</button>

</form>

</div>

<table>

<tr>
<th>الاسم</th>
<th>الخدمة</th>
<th>الدكتور</th>
<th>التاريخ</th>
<th>الوقت</th>
</tr>

{% for b in bookings %}
<tr>
<td>{{b.name}}</td>
<td>{{b.service}}</td>
<td>{{b.doctor}}</td>
<td>{{b.date}}</td>
<td>{{b.time}}</td>
</tr>
{% endfor %}

</table>

</body>
</html>
"""

# ================= تشغيل =================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)