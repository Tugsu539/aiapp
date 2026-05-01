from flask import Flask, render_template_string, request, jsonify
import statistics

app = Flask(__name__)

students = [
    {"id":"S001","name":"Болд Баатар","age":20,"gender":"эр","grade":"А","score":95,"subject":"Математик","attendance":98,"gpa":3.9,"status":"тэнцсэн","semester":1,"city":"Улаанбаатар"},
    {"id":"S002","name":"Нарангоо Дорж","age":19,"gender":"эм","grade":"B","score":82,"subject":"Физик","attendance":90,"gpa":3.2,"status":"тэнцсэн","semester":2,"city":"Дархан"},
    {"id":"S003","name":"Мөнхзул Ганбаяр","age":21,"gender":"эм","grade":"C","score":67,"subject":"Хими","attendance":75,"gpa":2.3,"status":"анхааруулга","semester":3,"city":"Улаанбаатар"},
    {"id":"S004","name":"Тэмүүлэн Сүхбаатар","age":20,"gender":"эр","grade":"D","score":45,"subject":"Биологи","attendance":60,"gpa":1.5,"status":"тэнцээгүй","semester":2,"city":"Эрдэнэт"},
    {"id":"S005","name":"Оюунчимэг Батжаргал","age":22,"gender":"эм","grade":"А","score":98,"subject":"Математик","attendance":99,"gpa":4.0,"status":"тэнцсэн","semester":4,"city":"Улаанбаатар"},
    {"id":"S006","name":"Ганбаяр Лхагва","age":19,"gender":"эр","grade":"B","score":78,"subject":"Физик","attendance":85,"gpa":3.0,"status":"тэнцсэн","semester":1,"city":"Дархан"},
    {"id":"S007","name":"Энхтуяа Батболд","age":20,"gender":"эм","grade":"F","score":32,"subject":"Хими","attendance":45,"gpa":0.8,"status":"тэнцээгүй","semester":2,"city":"Улаанбаатар"},
    {"id":"S008","name":"Дөлгөөн Наранбаатар","age":21,"gender":"эм","grade":"А","score":91,"subject":"Биологи","attendance":95,"gpa":3.7,"status":"тэнцсэн","semester":3,"city":"Эрдэнэт"},
    {"id":"S009","name":"Алтанцэцэг Жамбал","age":19,"gender":"эм","grade":"C","score":61,"subject":"Математик","attendance":70,"gpa":2.0,"status":"анхааруулга","semester":1,"city":"Улаанбаатар"},
    {"id":"S010","name":"Батхүү Мөнхбаяр","age":22,"gender":"эр","grade":"B","score":85,"subject":"Физик","attendance":92,"gpa":3.4,"status":"тэнцсэн","semester":4,"city":"Дархан"},
    {"id":"S011","name":"Сарантуяа Дамдин","age":20,"gender":"эм","grade":"А","score":93,"subject":"Математик","attendance":97,"gpa":3.8,"status":"тэнцсэн","semester":2,"city":"Улаанбаатар"},
    {"id":"S012","name":"Мөнхбаяр Бат","age":21,"gender":"эр","grade":"D","score":50,"subject":"Хими","attendance":65,"gpa":1.8,"status":"анхааруулга","semester":3,"city":"Эрдэнэт"},
    {"id":"S013","name":"Халиун Содном","age":19,"gender":"эм","grade":"B","score":80,"subject":"Биологи","attendance":88,"gpa":3.1,"status":"тэнцсэн","semester":1,"city":"Улаанбаатар"},
    {"id":"S014","name":"Жаргал Цэрэн","age":22,"gender":"эр","grade":"F","score":28,"subject":"Физик","attendance":40,"gpa":0.5,"status":"тэнцээгүй","semester":4,"city":"Дархан"},
    {"id":"S015","name":"Энхжаргал Нямаа","age":20,"gender":"эм","grade":"А","score":96,"subject":"Математик","attendance":98,"gpa":3.9,"status":"тэнцсэн","semester":2,"city":"Улаанбаатар"},
]

def ai_chat(message):
    msg = message.lower().strip()

    if any(w in msg for w in ["бүгд","жагсаалт","нийт","хэд"]):
        passed = sum(1 for s in students if s["status"]=="тэнцсэн")
        failed = sum(1 for s in students if s["status"]=="тэнцээгүй")
        warn   = sum(1 for s in students if s["status"]=="анхааруулга")
        return f"📋 Нийт суралцагч: {len(students)} хүн\n\n✅ Тэнцсэн: {passed}\n⚠️ Анхааруулга: {warn}\n❌ Тэнцээгүй: {failed}"

    if any(w in msg for w in ["шилдэг","дээд","хамгийн сайн","топ"]):
        n = 3
        for w in msg.split():
            if w.isdigit(): n = min(int(w), len(students))
        top = sorted(students, key=lambda x: x["score"], reverse=True)[:n]
        medals = ["🥇","🥈","🥉","4️⃣","5️⃣","6️⃣","7️⃣","8️⃣","9️⃣","🔟"]
        res = f"🏆 Шилдэг {n} суралцагч:\n\n"
        for i,s in enumerate(top):
            m = medals[i] if i < len(medals) else f"{i+1}."
            res += f"{m} {s['name']} — {s['score']} оноо | {s['subject']} | GPA: {s['gpa']}\n"
        return res

    if any(w in msg for w in ["тэнцээгүй","унасан","хасагдсан"]):
        lst = [s for s in students if s["status"]=="тэнцээгүй"]
        res = f"❌ Тэнцээгүй суралцагчид ({len(lst)} хүн):\n\n"
        for s in lst:
            res += f"• {s['name']} ({s['id']}) — {s['score']} оноо | Ирц: {s['attendance']}%\n"
        res += "\n💡 Нэмэлт дэмжлэг хэрэгтэй."
        return res

    if any(w in msg for w in ["анхааруулга","сануулга"]):
        lst = [s for s in students if s["status"]=="анхааруулга"]
        res = f"⚠️ Анхааруулгатай суралцагчид ({len(lst)} хүн):\n\n"
        for s in lst:
            res += f"• {s['name']} — {s['score']} оноо | Ирц: {s['attendance']}%\n"
        return res

    if any(w in msg for w in ["статистик","дундаж","хураангуй","summary"]):
        scores = [s["score"] for s in students]
        attends = [s["attendance"] for s in students]
        gpas = [s["gpa"] for s in students]
        passed = sum(1 for s in students if s["status"]=="тэнцсэн")
        return (f"📊 Нийт статистик:\n\n"
                f"👥 Нийт: {len(students)}\n"
                f"📈 Дундаж оноо: {round(statistics.mean(scores),1)}\n"
                f"🔝 Хамгийн өндөр: {max(scores)}\n"
                f"🔻 Хамгийн доод: {min(scores)}\n"
                f"📉 Медиан: {statistics.median(scores)}\n"
                f"🏫 Дундаж ирц: {round(statistics.mean(attends),1)}%\n"
                f"⭐ Дундаж GPA: {round(statistics.mean(gpas),2)}\n"
                f"✅ Тэнцсэн: {passed}/{len(students)} ({round(passed/len(students)*100)}%)")

    if any(w in msg for w in ["ирц","attendance","ирдэггүй"]):
        lst = sorted([s for s in students if s["attendance"] < 80], key=lambda x: x["attendance"])
        if not lst:
            return "✅ Бүх суралцагчийн ирц 80%-аас дээш!"
        res = f"📅 Ирц багатай суралцагчид ({len(lst)} хүн):\n\n"
        for s in lst:
            res += f"• {s['name']} — ирц: {s['attendance']}% | {s['status']}\n"
        return res

    if any(w in msg for w in ["gpa","голч"]):
        top = sorted(students, key=lambda x: x["gpa"], reverse=True)[:5]
        res = "⭐ GPA-гаар шилдэг 5:\n\n"
        for i,s in enumerate(top,1):
            res += f"{i}. {s['name']} — GPA: {s['gpa']} | {s['subject']}\n"
        return res

    if any(w in msg for w in ["зөвлөгөө","санал","advice"]):
        failed = sum(1 for s in students if s["status"]=="тэнцээгүй")
        warned = sum(1 for s in students if s["status"]=="анхааруулга")
        return (f"💡 Зөвлөмж:\n\n"
                f"1. {failed} тэнцээгүй суралцагчид нэн даруй нэмэлт хичээл зохион байгуул\n"
                f"2. {warned} анхааруулгатай суралцагчдыг багш нарт хянуулах\n"
                f"3. Ирц 70%-аас доош суралцагчидтай ярилцлага хий\n"
                f"4. Шилдэг суралцагчдыг туторын үүрэгт оролцуул\n"
                f"5. Семестр бүрийн үнэлгээг харьцуулан дүн шинжилгээ хий")

    subjects = {"математик":"Математик","физик":"Физик","хими":"Хими","биологи":"Биологи"}
    for key, subj in subjects.items():
        if key in msg:
            lst = [s for s in students if s["subject"]==subj]
            avg = round(statistics.mean(s["score"] for s in lst), 1)
            best = max(lst, key=lambda x: x["score"])
            res = f"📚 {subj} хичээлийн суралцагчид ({len(lst)} хүн):\n\n"
            for s in lst:
                icon = "✅" if s["status"]=="тэнцсэн" else ("⚠️" if s["status"]=="анхааруулга" else "❌")
                res += f"{icon} {s['name']} — {s['score']} оноо\n"
            res += f"\n📊 Дундаж: {avg} | 🌟 Шилдэг: {best['name']} ({best['score']} оноо)"
            return res

    cities = {"улаанбаатар":"Улаанбаатар","дархан":"Дархан","эрдэнэт":"Эрдэнэт"}
    for key, city in cities.items():
        if key in msg:
            lst = [s for s in students if s["city"]==city]
            res = f"🏙️ {city} хотын суралцагчид ({len(lst)} хүн):\n\n"
            for s in lst:
                res += f"• {s['name']} — {s['score']} оноо | {s['subject']}\n"
            return res

    if any(w in msg for w in ["эмэгтэй","охид"]):
        lst = [s for s in students if s["gender"]=="эм"]
        avg = round(statistics.mean(s["score"] for s in lst), 1)
        res = f"👩 Эмэгтэй суралцагчид ({len(lst)} хүн):\n\n"
        for s in lst:
            res += f"• {s['name']} — {s['score']} оноо\n"
        res += f"\n📊 Дундаж: {avg}"
        return res

    if any(w in msg for w in ["эрэгтэй","хөвгүүд"]):
        lst = [s for s in students if s["gender"]=="эр"]
        avg = round(statistics.mean(s["score"] for s in lst), 1)
        res = f"👨 Эрэгтэй суралцагчид ({len(lst)} хүн):\n\n"
        for s in lst:
            res += f"• {s['name']} — {s['score']} оноо\n"
        res += f"\n📊 Дундаж: {avg}"
        return res

    for sem in [1,2,3,4]:
        if f"{sem}-р семестр" in msg or f"{sem}р семестр" in msg or (f"семестр" in msg and str(sem) in msg):
            lst = [s for s in students if s["semester"]==sem]
            if lst:
                avg = round(statistics.mean(s["score"] for s in lst),1)
                res = f"📖 {sem}-р семестрийн суралцагчид ({len(lst)} хүн):\n\n"
                for s in lst:
                    icon = "✅" if s["status"]=="тэнцсэн" else ("⚠️" if s["status"]=="анхааруулга" else "❌")
                    res += f"{icon} {s['name']} — {s['score']} оноо\n"
                res += f"\n📊 Дундаж оноо: {avg}"
                return res

    if "семестр" in msg:
        res = "📖 Семестрээр хуваалт:\n\n"
        for sem in [1,2,3,4]:
            lst = [s for s in students if s["semester"]==sem]
            if lst:
                avg = round(statistics.mean(s["score"] for s in lst),1)
                res += f"{sem}-р семестр: {len(lst)} хүн | Дундаж: {avg}\n"
        return res

    for s in students:
        nm = s["name"].lower()
        if nm in msg or s["id"].lower() in msg or nm.split()[0] in msg:
            icon = "✅" if s["status"]=="тэнцсэн" else ("⚠️" if s["status"]=="анхааруулга" else "❌")
            return (f"🧑‍🎓 {s['name']} ({s['id']})\n\n"
                    f"📌 Статус: {icon} {s['status'].upper()}\n"
                    f"🎯 Оноо: {s['score']} | Үнэлгээ: {s['grade']}\n"
                    f"📚 Хичээл: {s['subject']}\n"
                    f"📅 Ирц: {s['attendance']}%\n"
                    f"⭐ GPA: {s['gpa']}\n"
                    f"🎂 Нас: {s['age']}\n"
                    f"🏙️ Хот: {s['city']}\n"
                    f"📖 Семестр: {s['semester']}")

    if any(w in msg for w in ["тусламж","help","заавар"]):
        return ("🤖 Би юу хийж чадах вэ?\n\n"
                "📋 бүгд — нийт суралцагчдын тойм\n"
                "🏆 шилдэг 5 — шилдэг суралцагчид\n"
                "❌ тэнцээгүй — хасагдсан суралцагчид\n"
                "⚠️ анхааруулга — анхааруулгатай суралцагчид\n"
                "📊 статистик — нийт дүн шинжилгээ\n"
                "📅 ирц — ирцийн асуудал\n"
                "⭐ gpa — GPA дараалал\n"
                "📚 математик / физик / хими / биологи\n"
                "🏙️ улаанбаатар / дархан / эрдэнэт\n"
                "👩 эмэгтэй / 👨 эрэгтэй\n"
                "📖 1-р семестр ... 4-р семестр\n"
                "💡 зөвлөгөө\n"
                "🔍 нэр бичих — хувь суралцагч хайх")

    if any(w in msg for w in ["сайн","hello","hi","байна уу"]):
        return (f"👋 Сайн уу! Би суралцагчийн мэдээллийн AI туслах!\n\n"
                f"📊 Одоогоор {len(students)} суралцагчийн мэдээлэл байна.\n\n"
                "Юу мэдэхийг хүсч байна вэ? тусламж гэж бичвэл боломжуудыг харна уу.")

    return ("🤔 Ойлгомжгүй байна.\n\n"
            "тусламж гэж бичвэл бүх боломжуудыг харах боломжтой.\n\n"
            "Жишээ:\n• шилдэг 3\n• тэнцээгүй\n• математик\n• Болд Баатар")

@app.route("/")
def index():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    msg = data.get("message","").strip()
    if not msg:
        return jsonify({"response":"Асуулт хоосон байна."})
    return jsonify({"response": ai_chat(msg)})

@app.route("/students")
def get_students():
    return jsonify(students)

@app.route("/stats")
def get_stats():
    scores = [s["score"] for s in students]
    by_subj = {}
    for s in students:
        by_subj.setdefault(s["subject"],[]).append(s["score"])
    return jsonify({
        "total": len(students),
        "passed": sum(1 for s in students if s["status"]=="тэнцсэн"),
        "failed": sum(1 for s in students if s["status"]=="тэнцээгүй"),
        "warned": sum(1 for s in students if s["status"]=="анхааруулга"),
        "avg_score": round(statistics.mean(scores),1),
    })

HTML = r"""
<!DOCTYPE html>
<html lang="mn">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>EduAI — Суралцагчийн Систем</title>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
:root {
  --bg:       #080c12;
  --surface:  #0e1520;
  --surface2: #131d2e;
  --surface3: #1a2540;
  --border:   #1e2d45;
  --border2:  #243350;
  --accent:   #3b8beb;
  --accent2:  #5ba4f5;
  --teal:     #00d4aa;
  --purple:   #8b5cf6;
  --text:     #dce8f5;
  --text2:    #8da8c4;
  --muted:    #3d5470;
  --success:  #22c97a;
  --danger:   #f05252;
  --warning:  #f0a340;
  --mono:     'Space Mono', monospace;
}
body {
  font-family: 'DM Sans', sans-serif;
  background: var(--bg);
  color: var(--text);
  height: 100vh;
  display: flex;
  overflow: hidden;
}

/* ══════════════════════════════
   SIDEBAR
══════════════════════════════ */
.sidebar {
  width: 272px;
  flex-shrink: 0;
  background: var(--surface);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  position: relative;
  overflow: hidden;
}

/* subtle grid overlay */
.sidebar::before {
  content: '';
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(var(--border) 1px, transparent 1px),
    linear-gradient(90deg, var(--border) 1px, transparent 1px);
  background-size: 32px 32px;
  opacity: 0.18;
  pointer-events: none;
}

/* ── Logo ── */
.sb-logo {
  padding: 20px 18px 16px;
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: center;
  gap: 12px;
  position: relative;
  z-index: 1;
}
.sb-logo-icon {
  width: 38px; height: 38px;
  border-radius: 10px;
  background: linear-gradient(135deg, #1a4a9e 0%, #6b21a8 100%);
  display: flex; align-items: center; justify-content: center;
  font-size: 18px;
  box-shadow: 0 0 18px #3b8beb30;
  flex-shrink: 0;
}
.sb-logo-name {
  font-size: 16px;
  font-weight: 700;
  letter-spacing: -0.3px;
  color: var(--text);
}
.sb-logo-sub {
  font-size: 10.5px;
  color: var(--text2);
  margin-top: 1px;
  font-weight: 400;
}

/* ── Scroll area ── */
.sb-scroll {
  flex: 1;
  overflow-y: auto;
  padding: 8px 10px 12px;
  position: relative;
  z-index: 1;
}
.sb-scroll::-webkit-scrollbar { width: 3px; }
.sb-scroll::-webkit-scrollbar-thumb { background: var(--border2); border-radius: 3px; }

/* ── Section group (accordion) ── */
.sb-group { margin-bottom: 4px; }

.sb-group-header {
  display: flex;
  align-items: center;
  gap: 7px;
  padding: 9px 8px 5px;
  cursor: pointer;
  user-select: none;
}
.sb-group-header:hover .sb-group-label { color: var(--text); }

.sb-group-label {
  font-size: 10px;
  font-weight: 700;
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: 0.9px;
  flex: 1;
  transition: color 0.15s;
}
.sb-group-chevron {
  font-size: 9px;
  color: var(--muted);
  transition: transform 0.2s;
}
.sb-group.open .sb-group-chevron { transform: rotate(90deg); }

.sb-group-body {
  overflow: hidden;
  max-height: 0;
  transition: max-height 0.28s cubic-bezier(0.4, 0, 0.2, 1);
}
.sb-group.open .sb-group-body { max-height: 400px; }

/* ── Sidebar buttons ── */
.sb-btn {
  width: 100%;
  background: none;
  border: none;
  color: var(--text2);
  font-family: 'DM Sans', sans-serif;
  font-size: 13px;
  font-weight: 500;
  padding: 7px 10px;
  border-radius: 7px;
  cursor: pointer;
  text-align: left;
  display: flex;
  align-items: center;
  gap: 9px;
  transition: background 0.12s, color 0.12s, transform 0.08s;
  line-height: 1.3;
  margin-bottom: 1px;
}
.sb-btn:hover {
  background: var(--surface2);
  color: var(--text);
  transform: translateX(2px);
}
.sb-btn:active { transform: translateX(1px) scale(0.98); }
.sb-btn.active {
  background: linear-gradient(90deg, #1a3a6e20, #6b21a810);
  color: var(--accent2);
  border: 1px solid var(--border2);
}

.sb-btn .ic {
  font-size: 13px;
  width: 20px;
  text-align: center;
  flex-shrink: 0;
  opacity: 0.85;
}

/* pill inside button */
.sb-pill {
  margin-left: auto;
  font-size: 10px;
  font-weight: 700;
  font-family: var(--mono);
  padding: 1px 6px;
  border-radius: 10px;
  background: var(--surface3);
  color: var(--text2);
  flex-shrink: 0;
}
.sb-pill.red   { background: #f0525215; color: var(--danger); }
.sb-pill.green { background: #22c97a15; color: var(--success); }
.sb-pill.yellow{ background: #f0a34015; color: var(--warning); }
.sb-pill.blue  { background: #3b8beb15; color: var(--accent2); }

/* divider */
.sb-divider {
  height: 1px;
  background: var(--border);
  margin: 6px 8px;
  opacity: 0.6;
}

/* ── Bottom stats ── */
.sb-stats {
  padding: 12px 10px 14px;
  border-top: 1px solid var(--border);
  position: relative;
  z-index: 1;
}
.sb-stats-title {
  font-size: 9.5px;
  font-weight: 700;
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: 0.8px;
  margin-bottom: 8px;
  padding: 0 2px;
}
.stats-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6px;
}
.stat-box {
  background: var(--surface2);
  border: 1px solid var(--border);
  border-radius: 9px;
  padding: 9px 11px;
  position: relative;
  overflow: hidden;
  transition: border-color 0.2s;
}
.stat-box::after {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 2px;
  border-radius: 9px 9px 0 0;
}
.stat-box.blue::after   { background: var(--accent); }
.stat-box.green::after  { background: var(--success); }
.stat-box.red::after    { background: var(--danger); }
.stat-box.yellow::after { background: var(--warning); }

.stat-box .n {
  font-size: 22px;
  font-weight: 700;
  font-family: var(--mono);
  line-height: 1;
}
.stat-box .l {
  font-size: 9.5px;
  color: var(--text2);
  margin-top: 3px;
  font-weight: 500;
}
.stat-box.blue   .n { color: var(--accent2); }
.stat-box.green  .n { color: var(--success); }
.stat-box.red    .n { color: var(--danger); }
.stat-box.yellow .n { color: var(--warning); }

/* ══════════════════════════════
   MAIN
══════════════════════════════ */
.main { flex: 1; display: flex; flex-direction: column; overflow: hidden; }

.topbar {
  padding: 15px 24px;
  background: var(--surface);
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.topbar-title { font-size: 15px; font-weight: 700; }
.topbar-sub   { font-size: 11px; color: var(--text2); margin-top: 2px; }
.badge {
  background: var(--surface2);
  border: 1px solid var(--border2);
  font-size: 11px;
  font-weight: 700;
  font-family: var(--mono);
  padding: 4px 13px;
  border-radius: 20px;
  color: var(--accent2);
}

/* PANELS */
.chat-panel { display: flex; flex-direction: column; flex: 1; overflow: hidden; }
.chat-panel.hidden { display: none; }
.table-panel { display: none; flex-direction: column; flex: 1; overflow: hidden; }
.table-panel.active { display: flex; }

/* CHAT */
.chat-area {
  flex: 1; overflow-y: auto; padding: 20px 24px;
  display: flex; flex-direction: column; gap: 14px;
}
.chat-area::-webkit-scrollbar { width: 4px; }
.chat-area::-webkit-scrollbar-thumb { background: var(--border); border-radius: 4px; }

.msg { display: flex; gap: 10px; max-width: 82%; animation: fadeUp .25s ease; }
@keyframes fadeUp { from { opacity:0; transform:translateY(6px); } to { opacity:1; transform:none; } }
.msg.user { align-self: flex-end; flex-direction: row-reverse; }

.msg-av {
  width: 32px; height: 32px; border-radius: 8px; flex-shrink: 0;
  display: flex; align-items: center; justify-content: center; font-size: 15px;
}
.msg.bot .msg-av { background: linear-gradient(135deg,#1a4a9e,#3b8beb); }
.msg.user .msg-av { background: linear-gradient(135deg,#6b21a8,#8b5cf6); }

.msg-bub {
  padding: 11px 15px; border-radius: 10px; font-size: 13.5px; line-height: 1.65;
}
.msg.bot .msg-bub {
  background: var(--surface2); border: 1px solid var(--border);
  border-bottom-left-radius: 3px; white-space: pre-wrap;
}
.msg.user .msg-bub {
  background: linear-gradient(135deg, #1a3a7e, #5b21b6);
  color: #fff; border-bottom-right-radius: 3px;
}
.msg.bot .msg-bub b { color: var(--accent2); }

.typing-wrap { display: flex; gap: 4px; padding: 2px 0; }
.typing-wrap span {
  width: 6px; height: 6px; border-radius: 50%; background: var(--muted);
  animation: blink .8s infinite;
}
.typing-wrap span:nth-child(2) { animation-delay: .15s; }
.typing-wrap span:nth-child(3) { animation-delay: .3s; }
@keyframes blink { 0%,80%,100%{opacity:.3} 40%{opacity:1} }

/* INPUT */
.input-wrap {
  padding: 14px 24px 18px;
  background: var(--surface);
  border-top: 1px solid var(--border);
}
.input-row {
  display: flex; align-items: flex-end; gap: 8px;
  background: var(--surface2); border: 1px solid var(--border);
  border-radius: 10px; padding: 9px 12px;
  transition: border-color .2s;
}
.input-row:focus-within { border-color: var(--accent); }
#userInput {
  flex: 1; background: none; border: none; outline: none;
  color: var(--text); font-family: 'DM Sans', sans-serif;
  font-size: 13.5px; resize: none; max-height: 90px; line-height: 1.5;
}
#userInput::placeholder { color: var(--muted); }
#sendBtn {
  width: 34px; height: 34px; border-radius: 8px; border: none; cursor: pointer;
  background: linear-gradient(135deg, var(--accent), var(--purple));
  font-size: 15px; display: flex; align-items: center; justify-content: center;
  flex-shrink: 0; transition: opacity .15s, transform .1s;
}
#sendBtn:hover { opacity: .85; }
#sendBtn:active { transform: scale(.94); }
.hint { font-size: 11px; color: var(--muted); text-align: center; margin-top: 7px; }

/* TABLE */
.tbl-topbar {
  padding: 12px 24px; border-bottom: 1px solid var(--border);
  display: flex; gap: 8px; align-items: center;
}
.tbl-search {
  flex: 1; background: var(--surface2); border: 1px solid var(--border);
  border-radius: 7px; padding: 7px 12px; color: var(--text);
  font-family: 'DM Sans', sans-serif; font-size: 13px; outline: none;
}
.tbl-search:focus { border-color: var(--accent); }
.tbl-select {
  background: var(--surface2); border: 1px solid var(--border);
  border-radius: 7px; padding: 7px 10px; color: var(--text);
  font-family: 'DM Sans', sans-serif; font-size: 13px; outline: none; cursor: pointer;
}
.back-btn {
  background: var(--surface2); border: 1px solid var(--border);
  border-radius: 7px; padding: 7px 12px; color: var(--text);
  font-family: 'DM Sans', sans-serif; font-size: 13px; cursor: pointer;
}
.back-btn:hover { border-color: var(--accent); }
.tbl-wrap { overflow: auto; flex: 1; padding: 16px 24px; }
table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
thead th {
  background: var(--surface2); padding: 9px 12px; text-align: left;
  font-size: 10.5px; font-weight: 700; text-transform: uppercase;
  letter-spacing: .5px; color: var(--muted);
  border-bottom: 1px solid var(--border);
  position: sticky; top: 0;
}
tbody tr { border-bottom: 1px solid var(--border); transition: background .1s; }
tbody tr:hover { background: var(--surface2); }
tbody td { padding: 9px 12px; }
.pill { display: inline-block; padding: 2px 9px; border-radius: 12px; font-size: 11px; font-weight: 700; }
.pill.g { background:#22c97a20; color:var(--success); }
.pill.r { background:#f0525220; color:var(--danger); }
.pill.y { background:#f0a34020; color:var(--warning); }
</style>
</head>
<body>

<div class="sidebar">
  <div class="sb-logo">
    <div class="sb-logo-icon">🎓</div>
    <div>
      <div class="sb-logo-name">EduAI</div>
      <div class="sb-logo-sub">Суралцагчийн систем</div>
    </div>
  </div>

  <div class="sb-scroll">

    <!-- Group: Ерөнхий -->
    <div class="sb-group open" id="grp-general">
      <div class="sb-group-header" onclick="toggleGroup('grp-general')">
        <span class="sb-group-label">Ерөнхий</span>
        <span class="sb-group-chevron">▶</span>
      </div>
      <div class="sb-group-body">
        <button class="sb-btn" onclick="ask('бүгд')">
          <span class="ic">📋</span>Нийт суралцагч
          <span class="sb-pill blue">15</span>
        </button>
        <button class="sb-btn" onclick="ask('шилдэг 5')">
          <span class="ic">🏆</span>Шилдэг 5
        </button>
        <button class="sb-btn" onclick="ask('тэнцээгүй')">
          <span class="ic">❌</span>Тэнцээгүй
          <span class="sb-pill red" id="pill-fail">—</span>
        </button>
        <button class="sb-btn" onclick="ask('анхааруулга')">
          <span class="ic">⚠️</span>Анхааруулга
          <span class="sb-pill yellow" id="pill-warn">—</span>
        </button>
        <button class="sb-btn" onclick="ask('нийт статистик')">
          <span class="ic">📊</span>Статистик
        </button>
        <button class="sb-btn" onclick="ask('ирц')">
          <span class="ic">📅</span>Ирцийн асуудал
        </button>
        <button class="sb-btn" onclick="ask('gpa')">
          <span class="ic">⭐</span>GPA дараалал
        </button>
        <button class="sb-btn" onclick="ask('зөвлөгөө')">
          <span class="ic">💡</span>Зөвлөмж
        </button>
      </div>
    </div>

    <!-- Group: Хичээлээр -->
    <div class="sb-group open" id="grp-subject">
      <div class="sb-group-header" onclick="toggleGroup('grp-subject')">
        <span class="sb-group-label">Хичээлээр</span>
        <span class="sb-group-chevron">▶</span>
      </div>
      <div class="sb-group-body">
        <button class="sb-btn" onclick="ask('математик')"><span class="ic">📐</span>Математик</button>
        <button class="sb-btn" onclick="ask('физик')"><span class="ic">⚡</span>Физик</button>
        <button class="sb-btn" onclick="ask('хими')"><span class="ic">🧪</span>Хими</button>
        <button class="sb-btn" onclick="ask('биологи')"><span class="ic">🧬</span>Биологи</button>
      </div>
    </div>

    <!-- Group: Хотоор -->
    <div class="sb-group open" id="grp-city">
      <div class="sb-group-header" onclick="toggleGroup('grp-city')">
        <span class="sb-group-label">Хотоор</span>
        <span class="sb-group-chevron">▶</span>
      </div>
      <div class="sb-group-body">
        <button class="sb-btn" onclick="ask('улаанбаатар')"><span class="ic">🏙️</span>Улаанбаатар</button>
        <button class="sb-btn" onclick="ask('дархан')"><span class="ic">🏘️</span>Дархан</button>
        <button class="sb-btn" onclick="ask('эрдэнэт')"><span class="ic">🏔️</span>Эрдэнэт</button>
      </div>
    </div>

    <!-- Group: Хүйс & Семестр -->
    <div class="sb-group open" id="grp-filter">
      <div class="sb-group-header" onclick="toggleGroup('grp-filter')">
        <span class="sb-group-label">Хүйс &amp; Семестр</span>
        <span class="sb-group-chevron">▶</span>
      </div>
      <div class="sb-group-body">
        <button class="sb-btn" onclick="ask('эмэгтэй')"><span class="ic">👩</span>Эмэгтэй</button>
        <button class="sb-btn" onclick="ask('эрэгтэй')"><span class="ic">👨</span>Эрэгтэй</button>
        <div class="sb-divider"></div>
        <button class="sb-btn" onclick="ask('1-р семестр')"><span class="ic">📖</span>1-р семестр</button>
        <button class="sb-btn" onclick="ask('2-р семестр')"><span class="ic">📖</span>2-р семестр</button>
        <button class="sb-btn" onclick="ask('3-р семестр')"><span class="ic">📖</span>3-р семестр</button>
        <button class="sb-btn" onclick="ask('4-р семестр')"><span class="ic">📖</span>4-р семестр</button>
      </div>
    </div>

    <!-- Group: Хэрэгсэл -->
    <div class="sb-group open" id="grp-tools">
      <div class="sb-group-header" onclick="toggleGroup('grp-tools')">
        <span class="sb-group-label">Хэрэгсэл</span>
        <span class="sb-group-chevron">▶</span>
      </div>
      <div class="sb-group-body">
        <button class="sb-btn" onclick="showTable()"><span class="ic">📑</span>Хүснэгт харах</button>
        <button class="sb-btn" onclick="ask('тусламж')"><span class="ic">❓</span>Тусламж</button>
      </div>
    </div>

  </div>

  <!-- Bottom stats -->
  <div class="sb-stats">
    <div class="sb-stats-title">Хурдан харц</div>
    <div class="stats-grid">
      <div class="stat-box blue">
        <div class="n" id="st-total">15</div>
        <div class="l">Нийт</div>
      </div>
      <div class="stat-box green">
        <div class="n" id="st-pass">—</div>
        <div class="l">Тэнцсэн</div>
      </div>
      <div class="stat-box red">
        <div class="n" id="st-fail">—</div>
        <div class="l">Тэнцээгүй</div>
      </div>
      <div class="stat-box yellow">
        <div class="n" id="st-avg">—</div>
        <div class="l">Дундаж оноо</div>
      </div>
    </div>
  </div>
</div>

<!-- ═══════════════ MAIN ═══════════════ -->
<div class="main">
  <!-- CHAT -->
  <div class="chat-panel" id="chatPanel">
    <div class="topbar">
      <div>
        <div class="topbar-title">🤖 AI Туслах</div>
        <div class="topbar-sub">Суралцагчийн мэдээллийн систем</div>
      </div>
      <div class="badge">15 суралцагч</div>
    </div>
    <div class="chat-area" id="chatArea">
      <div class="msg bot">
        <div class="msg-av">🤖</div>
        <div class="msg-bub">👋 Сайн уу! Би суралцагчийн мэдээллийн AI туслах байна.

📊 Одоогоор <b>15 суралцагчийн</b> мэдээлэл байна.

Зүүн цэснээс сонгох эсвэл доор асуулт бичнэ үү.
<b>тусламж</b> гэж бичвэл бүх боломжуудыг харна уу.</div>
      </div>
    </div>
    <div class="input-wrap">
      <div class="input-row">
        <textarea id="userInput" rows="1" placeholder="Асуулт бичнэ үү... (жишээ: шилдэг 3 суралцагч)"></textarea>
        <button id="sendBtn" onclick="sendMsg()">➤</button>
      </div>
      <div class="hint">Enter — илгээх &nbsp;|&nbsp; Shift+Enter — мөр шинэ</div>
    </div>
  </div>

  <!-- TABLE -->
  <div class="table-panel" id="tablePanel">
    <div class="tbl-topbar">
      <button class="back-btn" onclick="showChat()">← Буцах</button>
      <input class="tbl-search" id="tblSearch" placeholder="🔍 Нэр, ID, хот хайх..." oninput="filterTbl()">
      <select class="tbl-select" id="tblFilter" onchange="filterTbl()">
        <option value="">Бүгд</option>
        <option value="тэнцсэн">✅ Тэнцсэн</option>
        <option value="анхааруулга">⚠️ Анхааруулга</option>
        <option value="тэнцээгүй">❌ Тэнцээгүй</option>
        <option value="Математик">📐 Математик</option>
        <option value="Физик">⚡ Физик</option>
        <option value="Хими">🧪 Хими</option>
        <option value="Биологи">🧬 Биологи</option>
      </select>
    </div>
    <div class="tbl-wrap">
      <table>
        <thead>
          <tr>
            <th>ID</th><th>Нэр</th><th>Нас</th><th>Хичээл</th>
            <th>Оноо</th><th>GPA</th><th>Ирц%</th>
            <th>Семестр</th><th>Хот</th><th>Статус</th>
          </tr>
        </thead>
        <tbody id="tblBody"></tbody>
      </table>
    </div>
  </div>
</div>

<script>
let allStudents = [];

fetch('/stats').then(r=>r.json()).then(d=>{
  document.getElementById('st-total').textContent = d.total;
  document.getElementById('st-pass').textContent  = d.passed;
  document.getElementById('st-fail').textContent  = d.failed;
  document.getElementById('st-avg').textContent   = d.avg_score;
  // update pills
  const pf = document.getElementById('pill-fail');
  const pw = document.getElementById('pill-warn');
  if(pf) pf.textContent = d.failed;
  if(pw) pw.textContent = d.warned;
});

// Accordion
function toggleGroup(id) {
  const g = document.getElementById(id);
  g.classList.toggle('open');
}

function addMsg(text, isUser) {
  const area = document.getElementById('chatArea');
  const div = document.createElement('div');
  div.className = 'msg ' + (isUser ? 'user' : 'bot');
  const clean = isUser ? text : text.replace(/\*\*(.*?)\*\*/g,'<b>$1</b>');
  div.innerHTML = `<div class="msg-av">${isUser?'👤':'🤖'}</div>
    <div class="msg-bub">${isUser ? text : clean}</div>`;
  area.appendChild(div);
  area.scrollTop = area.scrollHeight;
}

function showTyping() {
  const area = document.getElementById('chatArea');
  const div = document.createElement('div');
  div.className='msg bot'; div.id='typing';
  div.innerHTML='<div class="msg-av">🤖</div><div class="msg-bub"><div class="typing-wrap"><span></span><span></span><span></span></div></div>';
  area.appendChild(div); area.scrollTop=area.scrollHeight;
}
function hideTyping(){ const t=document.getElementById('typing'); if(t) t.remove(); }

async function sendMsg() {
  const inp = document.getElementById('userInput');
  const msg = inp.value.trim();
  if (!msg) return;
  inp.value=''; inp.style.height='auto';
  addMsg(msg, true);
  showTyping();
  try {
    const r = await fetch('/chat',{
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body: JSON.stringify({message: msg})
    });
    const d = await r.json();
    hideTyping();
    addMsg(d.response, false);
  } catch(e) {
    hideTyping();
    addMsg('⚠️ Сервертэй холбогдоход алдаа гарлаа.', false);
  }
}

function ask(q) {
  showChat();
  document.getElementById('userInput').value = q;
  sendMsg();
}

function showTable() {
  document.getElementById('chatPanel').classList.add('hidden');
  document.getElementById('tablePanel').classList.add('active');
  if (allStudents.length === 0) {
    fetch('/students').then(r=>r.json()).then(d=>{ allStudents=d; renderTbl(d); });
  } else { renderTbl(allStudents); }
}
function showChat() {
  document.getElementById('chatPanel').classList.remove('hidden');
  document.getElementById('tablePanel').classList.remove('active');
}
function renderTbl(data) {
  document.getElementById('tblBody').innerHTML = data.map(s=>{
    const pc = s.status==='тэнцсэн'?'g':(s.status==='тэнцээгүй'?'r':'y');
    const ic = s.status==='тэнцсэн'?'✅':(s.status==='тэнцээгүй'?'❌':'⚠️');
    return `<tr>
      <td style="color:var(--muted);font-family:var(--mono);font-size:11px">${s.id}</td>
      <td><b>${s.name}</b></td>
      <td>${s.age}</td><td>${s.subject}</td>
      <td><b>${s.score}</b></td>
      <td style="color:#5ba4f5;font-family:var(--mono)">${s.gpa}</td>
      <td>${s.attendance}%</td>
      <td>${s.semester}</td><td>${s.city}</td>
      <td><span class="pill ${pc}">${ic} ${s.status}</span></td>
    </tr>`;
  }).join('');
}
function filterTbl() {
  const q = document.getElementById('tblSearch').value.toLowerCase();
  const f = document.getElementById('tblFilter').value;
  renderTbl(allStudents.filter(s=>
    (s.name.toLowerCase().includes(q)||s.id.toLowerCase().includes(q)||s.city.toLowerCase().includes(q)) &&
    (!f || s.status===f || s.subject===f)
  ));
}

const inp = document.getElementById('userInput');
inp.addEventListener('input',function(){
  this.style.height='auto';
  this.style.height=Math.min(this.scrollHeight,90)+'px';
});
inp.addEventListener('keydown',function(e){
  if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();sendMsg();}
});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    app.run(debug=True, port=5000)