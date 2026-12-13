import os
import json
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, session
from pymongo import MongoClient
import cloudinary
import cloudinary.uploader

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "cm_shri_punjabi_bagh_v2_secret_991")

ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "CMS-PB-1515010")
MONGO_URI = os.environ.get("MONGO_URI", "")
CLOUDINARY_URL = os.environ.get("CLOUDINARY_URL", "")

if CLOUDINARY_URL:
    cloudinary.config(cloudinary_url=CLOUDINARY_URL)

db_collection = None
if MONGO_URI:
    try:
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        db = client["cm_shri_school_db"]
        db_collection = db["site_config"]
    except Exception as e:
        print("MongoDB connection error:", e)

DEFAULT_DATA = {
    "school": {
        "name": "CM SHRI School, Punjabi Bagh",
        "subtitle": "Directorate of Education, GNCT of Delhi",
        "tagline": "Nurturing Excellence, Scientific Temper & Holistic Leadership",
        "doe_id": "1515010",
        "cbse_aff": "2756058",
        "category": "Classes VI - XII (Boys) | All Streams",
        "address": "Road No. 57, Near S.P.M. Women College, Punjabi Bagh, New Delhi - 110026",
        "phone": "011-20850529",
        "about_text": "CM SHRI School, Punjabi Bagh is a premier government senior secondary institution under the Directorate of Education, GNCT of Delhi. Dedicated to boys from Classes VI to XII across Science, Commerce, and Humanities streams, the school blends rigorous CBSE academics with modern STEM laboratories, digital classrooms, sports excellence, and value-based mentorship.",
        "vision": "To empower every student with analytical thinking, ethical integrity, and 21st-century skills to excel in higher education and nation-building.",
        "mission": "Providing an inclusive, technology-enabled, and inspiring learning environment supported by dedicated educators and state-of-the-art campus facilities.",
        "footer_text": "© 2026 CM SHRI School, Punjabi Bagh (DoE ID: 1515010 | CBSE Aff. No: 2756058). All Rights Reserved."
    },
    "stats": [
        {"label": "Classes", "value": "VI to XII", "sub": "Boys Senior Secondary"},
        {"label": "Streams (XI-XII)", "value": "All 3", "sub": "Science • Commerce • Humanities"},
        {"label": "DoE School ID", "value": "1515010", "sub": "GNCT of Delhi"},
        {"label": "CBSE Affiliation", "value": "2756058", "sub": "Senior Secondary"}
    ],
    "principal": {
        "name": "Mr. Rajesh Kumar",
        "designation": "Head of School / Principal",
        "photo_url": "",
        "message": "At CM SHRI School, Punjabi Bagh, we believe that true education ignites curiosity, builds character, and prepares young minds to face global challenges with confidence. Our dedicated faculty nurtures every learner across academics, sports, and co-curricular pursuits so that each student discovers his highest potential."
    },
    "notices": [
        {
            "date": "11 Dec 2026",
            "tag": "Admissions",
            "title": "Registration & Admission Guidelines for Session 2027-28 (Classes VI, IX & XI)",
            "details": "Parents and students are advised to check eligibility criteria and document checklists for upcoming admissions.",
            "pdf_url": "",
            "link_url": ""
        },
        {
            "date": "05 Dec 2026",
            "tag": "Exams",
            "title": "Pre-Board Examination Date Sheet for Class X & Class XII Students",
            "details": "Reporting time is 8:15 AM sharp in proper school uniform with CBSE Admit Card / School ID.",
            "pdf_url": "",
            "link_url": ""
        }
    ],
    "achievements": [
        {
            "student": "Aarav Sharma",
            "class_stream": "Class XII - Science",
            "score": "97.6%",
            "title": "School Topper (CBSE Board Examinations)",
            "year": "2025-26"
        },
        {
            "student": "Rohan Verma",
            "class_stream": "Class XII - Commerce",
            "score": "96.2%",
            "title": "Commerce Stream Topper",
            "year": "2025-26"
        },
        {
            "student": "Kabir Singh",
            "class_stream": "Class X",
            "score": "98.0%",
            "title": "Class X School Topper (100 in Mathematics)",
            "year": "2025-26"
        }
    ],
    "academics": [
        {
            "wing": "Middle Wing (Classes VI - VIII)",
            "streams": "Foundation & Skill Curriculum",
            "desc": "Strong conceptual mastery in Mathematics, Science, English, Hindi, Sanskrit, Social Science, Coding, and Kaushal Bodh skill projects."
        },
        {
            "wing": "Secondary Wing (Classes IX - X)",
            "streams": "CBSE Secondary Curriculum",
            "desc": "Focused CBSE board preparation with regular sample paper practice, laboratory practicals, and Olympiad/NTSE mentoring."
        },
        {
            "wing": "Senior Secondary (Classes XI - XII)",
            "streams": "Science • Commerce • Humanities",
            "desc": "Specialized stream-wise instruction in Physics, Chemistry, Biology, Maths, Computer Science, Accountancy, Economics, Business Studies, History, and Political Science."
        }
    ],
    "facilities": [
        {
            "title": "Smart Digital Classrooms",
            "desc": "Interactive flat panels, audio-visual learning aids, and well-ventilated ergonomic classrooms."
        },
        {
            "title": "STEM & Science Laboratories",
            "desc": "Dedicated Physics, Chemistry, Biology, Mathematics, and Computer Science labs with modern apparatus."
        },
        {
            "title": "Library & Reading Room",
            "desc": "Extensive collection of NCERT/reference books, competitive exam guides, periodicals, and quiet study zones."
        },
        {
            "title": "Sports & Athletics Complex",
            "desc": "Spacious playgrounds and coaching for cricket, football, volleyball, basketball, athletics, and yoga."
        }
    ],
    "gallery": [
        {
            "title": "Main Academic Block",
            "category": "Campus",
            "image_url": "https://unsplash.com"
        },
                {
            "title": "Science & Innovation Lab",
            "category": "Labs",
            "image_url": "https://unsplash.com"
        }
    ],
    "directory": [
        {"level": "Union Ministry of Education (Govt. of India)", "designation": "Hon'ble Prime Minister of India", "name": "Shri Narendra Modi", "photo_url": ""},
        {"level": "Union Ministry of Education (Govt. of India)", "designation": "Hon'ble Union Minister of Education", "name": "Shri Pralhad Joshi", "photo_url": ""},
        {"level": "Union Ministry of Education (Govt. of India)", "designation": "Hon'ble Minister of State for Education", "name": "Dr. Sukanta Majumdar", "photo_url": ""},
        {"level": "Union Ministry of Education (Govt. of India)", "designation": "Hon'ble Minister of State for Education", "name": "Shri Jayant Chaudhary", "photo_url": ""},
        {"level": "Union Ministry of Education (Govt. of India)", "designation": "Secretary, Dept. of School Education & Literacy (DoSEL)", "name": "Shri T. K. Anil Kumar, IAS", "photo_url": ""},
        {"level": "Union Ministry of Education (Govt. of India)", "designation": "Secretary, Dept. of Higher Education (DoHE)", "name": "Smt. Deepti Gaur Mukerjee, IAS", "photo_url": ""},
        {"level": "Union Ministry of Education (Govt. of India)", "designation": "Additional Secretary, Dept. of School Education & Literacy", "name": "Smt. Archana Sharma Awasthi, IAS", "photo_url": ""},
        {"level": "Union Ministry of Education (Govt. of India)", "designation": "Joint Secretary, Dept. of School Education & Literacy", "name": "Smt. Amarpreet Duggal", "photo_url": ""},
        {"level": "Government of NCT of Delhi & DoE (HQ)", "designation": "Hon'ble Lieutenant Governor of Delhi", "name": "Shri Taranjit Singh Sandhu", "photo_url": ""},
        {"level": "Government of NCT of Delhi & DoE (HQ)", "designation": "Hon'ble Chief Minister of Delhi", "name": "Smt. Rekha Gupta", "photo_url": ""},
        {"level": "Government of NCT of Delhi & DoE (HQ)", "designation": "Hon'ble Minister of Education, GNCT of Delhi", "name": "Shri Ashish Sood", "photo_url": ""},
        {"level": "Government of NCT of Delhi & DoE (HQ)", "designation": "Principal Secretary / Secretary (Education), Delhi", "name": "Dr. Dilraj Kaur, IAS", "photo_url": ""},
        {"level": "Government of NCT of Delhi & DoE (HQ)", "designation": "Director of Education (DoE), GNCT of Delhi", "name": "Ms. Ankita Anand, IAS", "photo_url": ""},
        {"level": "Government of NCT of Delhi & DoE (HQ)", "designation": "State Project Director (Samagra Shiksha, Delhi)", "name": "Ms. Patil Pranjal Lahensingh, IAS", "photo_url": ""},
        {"level": "Government of NCT of Delhi & DoE (HQ)", "designation": "Additional Director of Education (School / Admin)", "name": "Sh. Nitin Kumar Jindal", "photo_url": ""},
        {"level": "Government of NCT of Delhi & DoE (HQ)", "designation": "CEO, Delhi Board of School Education (DBSE)", "name": "Sh. Krapa Shankar Upadhyay", "photo_url": ""},
        {"level": "Government of NCT of Delhi & DoE (HQ)", "designation": "DDE (CM SHRI / SoSE / DBSE)", "name": "Sh. Mohd. Shariq", "photo_url": ""},
        {"level": "Regional, District & School Administration", "designation": "Regional Director of Education (Region West)", "name": "Smt. Harsh Arya", "photo_url": ""},
        {"level": "Regional, District & School Administration", "designation": "Deputy Director of Education (District West-A)", "name": "Sh. Shashi Kant Singh", "photo_url": ""},
        {"level": "Regional, District & School Administration", "designation": "Deputy Director of Education (Zone-15)", "name": "DDE Zone-15, DoE Delhi", "photo_url": ""},
        {"level": "Regional, District & School Administration", "designation": "Head of School / Vice Principal (CM SHRI Punjabi Bagh)", "name": "Sh. Rajesh Kumar", "photo_url": ""}
       ]
}

def load_data():
    if db_collection is not None:
        doc = db_collection.find_one({"_id": "main_site"})
        if doc:
            doc.pop("_id", None)
            for k, v in DEFAULT_DATA.items():
                if k not in doc or not doc[k]:
                    doc[k] = v
            return doc
        else:
            save_data(DEFAULT_DATA)
            return DEFAULT_DATA
    if os.path.exists("school_data_v2.json"):
        with open("school_data_v2.json", "r", encoding="utf-8") as f:
            return json.load(f)
    save_data(DEFAULT_DATA)
    return DEFAULT_DATA

def save_data(data):
    if db_collection is not None:
        payload = dict(data)
        payload["_id"] = "main_site"
        db_collection.replace_one({"_id": "main_site"}, payload, upsert=True)
    else:
        with open("school_data_v2.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

def upload_to_cloud(file_obj, resource_type="auto"):
    if not file_obj or not file_obj.filename:
        return ""
    if CLOUDINARY_URL:
        try:
            if file_obj.filename.lower().endswith(".pdf"):
                res = cloudinary.uploader.upload(file_obj, resource_type="raw", format="pdf", folder="cm_shri_punjabi_bagh")
            else:
                res = cloudinary.uploader.upload(file_obj, resource_type=resource_type, folder="cm_shri_punjabi_bagh")
            return res.get("secure_url", "")
        except Exception as e:
            print("Upload error:", e)
            return ""
    return ""



@app.route("/")
def home():
    data = load_data()
    active_tab = request.args.get("tab", "home")
    return render_template("index.html", data=data, active_tab=active_tab)

@app.route("/admin")
def admin():
    data = load_data()
    logged_in = session.get("admin_logged_in", False)
    sec = request.args.get("sec", "school")
    return render_template("admin.html", data=data, logged_in=logged_in, sec=sec)

@app.route("/admin/login", methods=["POST"])
def admin_login():
    if request.form.get("password") == ADMIN_PASSWORD:
        session["admin_logged_in"] = True
        return redirect(url_for("admin"))
    flash("Incorrect password. Please try again.")
    return redirect(url_for("admin"))

@app.route("/admin/logout")
def admin_logout():
    session.pop("admin_logged_in", None)
    return redirect(url_for("admin"))

@app.route("/admin/save-school", methods=["POST"])
def save_school():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    for field in ["name", "subtitle", "tagline", "category", "doe_id", "cbse_aff", "address", "phone", "about_text", "vision", "mission", "footer_text"]:
        data["school"][field] = request.form.get(field, "")
    save_data(data)
    flash("School information updated permanently!")
    return redirect(url_for("admin", sec="school"))

@app.route("/admin/save-stats", methods=["POST"])
def save_stats():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    for i in range(len(data["stats"])):
        data["stats"][i] = {
            "label": request.form.get(f"label_{i}", ""),
            "value": request.form.get(f"value_{i}", ""),
            "sub": request.form.get(f"sub_{i}", "")
        }
    save_data(data)
    flash("Home highlight cards updated!")
    return redirect(url_for("admin", sec="stats"))

@app.route("/admin/save-principal", methods=["POST"])
def save_principal():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    data["principal"]["name"] = request.form.get("name", "")
    data["principal"]["designation"] = request.form.get("designation", "")
    data["principal"]["message"] = request.form.get("message", "")
    uploaded_url = upload_to_cloud(request.files.get("photo_file"), resource_type="image")
    if uploaded_url:
        data["principal"]["photo_url"] = uploaded_url
    save_data(data)
    flash("Principal profile updated!")
    return redirect(url_for("admin", sec="principal"))

@app.route("/admin/add-notice", methods=["POST"])
def add_notice():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    pdf_url = upload_to_cloud(request.files.get("pdf_file"), resource_type="auto")
    data["notices"].insert(0, {
        "date": datetime.now().strftime("%d %b %Y"),
        "tag": request.form.get("tag", "Circular"),
        "title": request.form.get("title", ""),
        "details": request.form.get("details", ""),
        "pdf_url": pdf_url,
        "link_url": request.form.get("link_url", "").strip()
    })
    save_data(data)
    flash("Circular published permanently!")
    return redirect(url_for("admin", sec="notices"))

@app.route("/admin/delete-notice/<int:idx>")
def delete_notice(idx):
    if session.get("admin_logged_in"):
        data = load_data()
        if 0 <= idx < len(data["notices"]):
            data["notices"].pop(idx)
            save_data(data)
            flash("Notice deleted.")
    return redirect(url_for("admin", sec="notices"))

@app.route("/admin/add-achievement", methods=["POST"])
def add_achievement():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    data["achievements"].insert(0, {
        "student": request.form.get("student", ""),
        "class_stream": request.form.get("class_stream", ""),
        "score": request.form.get("score", ""),
        "title": request.form.get("title", ""),
        "year": request.form.get("year", "")
    })
    save_data(data)
    flash("Topper / Achievement added!")
    return redirect(url_for("admin", sec="achievements"))

@app.route("/admin/delete-achievement/<int:idx>")
def delete_achievement(idx):
    if session.get("admin_logged_in"):
        data = load_data()
        if 0 <= idx < len(data["achievements"]):
            data["achievements"].pop(idx)
            save_data(data)
            flash("Achievement deleted.")
    return redirect(url_for("admin", sec="achievements"))

@app.route("/admin/save-academics", methods=["POST"])
def save_academics():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    for i in range(len(data["academics"])):
        data["academics"][i] = {
            "wing": request.form.get(f"wing_{i}", ""),
            "streams": request.form.get(f"streams_{i}", ""),
            "desc": request.form.get(f"adesc_{i}", "")
        }
    for i in range(len(data["facilities"])):
        data["facilities"][i] = {
            "title": request.form.get(f"ftitle_{i}", ""),
            "desc": request.form.get(f"fdesc_{i}", "")
        }
    save_data(data)
    flash("Academics & Facilities updated!")
    return redirect(url_for("admin", sec="academics"))

@app.route("/admin/add-photo", methods=["POST"])
def add_photo():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    img_url = upload_to_cloud(request.files.get("photo_file"), resource_type="image")
    if img_url:
        data["gallery"].insert(0, {
            "title": request.form.get("title", "School Event"),
            "category": request.form.get("category", "Campus"),
            "image_url": img_url
        })
        save_data(data)
        flash("Photo uploaded to gallery!")
    else:
        flash("Photo upload failed - check CLOUDINARY_URL in Render.")
    return redirect(url_for("admin", sec="gallery"))

@app.route("/admin/delete-photo/<int:idx>")
def delete_photo(idx):
    if session.get("admin_logged_in"):
        data = load_data()
        if 0 <= idx < len(data["gallery"]):
            data["gallery"].pop(idx)
            save_data(data)
            flash("Photo removed.")
    return redirect(url_for("admin", sec="gallery"))
@app.route("/admin/add-official", methods=["POST"])
def add_official():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    if "directory" not in data:
        data["directory"] = []
    photo_url = upload_to_cloud(request.files.get("photo_file"), resource_type="image") or request.form.get("photo_url", "").strip()
    data["directory"].append({
        "level": request.form.get("level", "").strip(),
        "designation": request.form.get("designation", "").strip(),
        "name": request.form.get("name", "").strip(),
        "photo_url": photo_url
    })
    save_data(data)
    flash("Official added to directory!")
    return redirect(url_for("admin", sec="directory"))

@app.route("/admin/delete-official/<int:idx>", methods=["POST"])
def delete_official(idx):
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    if 0 <= idx < len(data.get("directory", [])):
        data["directory"].pop(idx)
        save_data(data)
        flash("Official removed from directory!")
    return redirect(url_for("admin", sec="directory"))
@app.route("/admin/edit-official/<int:idx>", methods=["POST"])
def edit_official(idx):
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    if 0 <= idx < len(data.get("directory", [])):
        photo_url = upload_to_cloud(request.files.get("photo_file"), resource_type="image") or data["directory"][idx].get("photo_url", "")
        data["directory"][idx] = {
            "level": request.form.get("level", "").strip(),
            "designation": request.form.get("designation", "").strip(),
            "name": request.form.get("name", "").strip(),
            "photo_url": photo_url
        }
        save_data(data)
        flash("Official updated!")
    return redirect(url_for("admin", sec="directory"))
    
    @app.route("/admin/edit-stat/<int:idx>", methods=["POST"])
def edit_stat(idx):
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    if 0 <= idx < len(data.get("stats", [])):
        data["stats"][idx] = {
            "label": request.form.get("label", "").strip(),
            "value": request.form.get("value", "").strip(),
            "detail": request.form.get("detail", "").strip()
        }
        save_data(data)
        flash("Highlight updated!")
    return redirect(url_for("admin", sec="stats"))

@app.route("/admin/edit-notice/<int:idx>", methods=["POST"])
def edit_notice(idx):
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    if 0 <= idx < len(data.get("notices", [])):
        file_url = upload_to_cloud(request.files.get("notice_file")) or request.form.get("link_url", "").strip() or data["notices"][idx].get("link_url", "")
        data["notices"][idx] = {
            "date": request.form.get("date", "").strip(),
            "category": request.form.get("category", "").strip(),
            "title": request.form.get("title", "").strip(),
            "summary": request.form.get("summary", "").strip(),
            "link_url": file_url
        }
        save_data(data)
        flash("Notice updated!")
    return redirect(url_for("admin", sec="notices"))

@app.route("/admin/edit-achievement/<int:idx>", methods=["POST"])
def edit_achievement(idx):
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    if 0 <= idx < len(data.get("achievements", [])):
        data["achievements"][idx] = {
            "student": request.form.get("student", "").strip(),
            "class_stream": request.form.get("class_stream", "").strip(),
            "score": request.form.get("score", "").strip(),
            "title": request.form.get("title", "").strip(),
            "year": request.form.get("year", "").strip()
        }
        save_data(data)
        flash("Achievement updated!")
    return redirect(url_for("admin", sec="achievements"))

@app.route("/admin/edit-academic/<int:idx>", methods=["POST"])
def edit_academic(idx):
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    if 0 <= idx < len(data.get("academics", [])):
        data["academics"][idx] = {
            "stream": request.form.get("stream", "").strip(),
            "subjects": request.form.get("subjects", "").strip(),
            "facility": request.form.get("facility", "").strip()
        }
        save_data(data)
        flash("Academic stream updated!")
    return redirect(url_for("admin", sec="academics"))

@app.route("/admin/edit-photo/<int:idx>", methods=["POST"])
def edit_photo(idx):
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin"))
    data = load_data()
    if 0 <= idx < len(data.get("gallery", [])):
        image_url = upload_to_cloud(request.files.get("photo_file"), resource_type="image") or data["gallery"][idx].get("image_url", "")
        data["gallery"][idx] = {
            "title": request.form.get("title", "").strip(),
            "category": request.form.get("category", "").strip(),
            "image_url": image_url
        }
        save_data(data)
        flash("Photo updated!")
    return redirect(url_for("admin", sec="gallery"))

if __name__ == "__main__":
    app.run(debug=True)
