import json
import os
import webbrowser
from threading import Timer
from datetime import datetime
from flask import Flask, render_template_string, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "cm_shri_punjabi_bagh_secret_key"

DATA_FILE = "school_data.json"
ADMIN_PASSWORD = "admin123"

DEFAULT_DATA = {
    "name": "CM SHRI School, Punjabi Bagh",
    "tagline": "Nurturing Excellence, Innovation & Character",
    "doe_id": "1515010",
    "cbse_aff": "2756058",
    "category": "Classes VI – XII (Boys) | All Streams",
    "address": "Road No. 57, Near S.P.M. Women College, Punjabi Bagh, New Delhi – 110026",
    "phone": "011-20850529",
    "principal": {
        "name": "Mr. Rajesh Kumar",
        "designation": "Head of School / Principal",
        "message": "At CM SHRI School, Punjabi Bagh, we are committed to empowering young minds through high-quality modern education, scientific temper, sportsmanship, and strong ethical values—preparing every student to lead and succeed."
    },
    "notices": [
        {
            "date": "10 Dec 2026",
            "title": "Registration & Admission Guidelines for Session 2027–28 (Classes VI, IX & XI)",
            "tag": "Admissions"
        },
        {
            "date": "05 Dec 2026",
            "title": "Pre-Board Examination Schedule for Class X & Class XII Students",
            "tag": "Exams"
        },
        {
            "date": "28 Nov 2026",
            "title": "Mental Maths & STEM Innovation Workshop Notice for Classes VI – X",
            "tag": "Academics"
        },
        {
            "date": "18 Nov 2026",
            "title": "Annual Sports Meet & Inter-House Athletics Registration",
            "tag": "Events"
        }
    ],
    "achievements": [
        {
            "student": "Aarav Sharma",
            "class_stream": "Class XII – Science",
            "score": "97.6%",
            "title": "School Topper (CBSE Board Exams)",
            "year": "2025–26"
        },
        {
            "student": "Rohan Verma",
            "class_stream": "Class XII – Commerce",
            "score": "96.2%",
            "title": "Commerce Stream Topper",
            "year": "2025–26"
        },
        {
            "student": "Kabir Singh",
            "class_stream": "Class X",
            "score": "98.0%",
            "title": "Class X School Topper",
            "year": "2025–26"
        },
        {
            "student": "School Quiz Team",
            "class_stream": "Classes VIII – X",
            "score": "1st Rank",
            "title": "DoE Zonal Mental Maths & Science Quiz Winners",
            "year": "2026"
        }
    ],
    "academics": [
        {
            "wing": "Middle Wing (Classes VI – VIII)",
            "streams": "Foundation Curriculum",
            "desc": "Strong conceptual foundation in Mathematics, Science, Languages, Social Science, Coding, and Experiential Learning."
        },
        {
            "wing": "Secondary Wing (Classes IX – X)",
            "streams": "CBSE Board Curriculum",
            "desc": "Focused board preparation with regular assessments, practical lab work, and competitive exam readiness."
        },
        {
            "wing": "Senior Secondary (Classes XI – XII)",
            "streams": "Science • Commerce • Humanities",
            "desc": "Specialized academic mentorship across all three streams with career guidance and modern laboratory support."
        }
    ],
    "facilities": [
        {
            "title": "Smart Classrooms",
            "desc": "Digital interactive panels and modern seating designed for focused, technology-enabled learning."
        },
        {
            "title": "Science & Computer Labs",
            "desc": "Fully equipped Physics, Chemistry, Biology, and IT laboratories for hands-on experimentation."
        },
        {
            "title": "Library & Resource Hub",
            "desc": "Rich collection of reference books, competitive exam guides, newspapers, and quiet reading spaces."
        },
        {
            "title": "Sports & Fitness",
            "desc": "Dedicated grounds and coaching for cricket, football, volleyball, athletics, and indoor games."
        }
    ],
    "inquiries": []
}

def load_data():
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    if "achievements" not in data:
        data["achievements"] = DEFAULT_DATA["achievements"]
        save_data(data)
    return data

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

PUBLIC_TEMPLATE = """<!DOCTYPE html>
<html lang="en" class="scroll-smooth dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ school.name }}</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-950 text-slate-200 font-sans antialiased">

    <div class="bg-slate-900 border-b border-slate-800 text-xs text-slate-400 py-2 px-4">
        <div class="max-w-6xl mx-auto flex flex-wrap justify-between items-center gap-2">
            <div class="flex flex-wrap items-center gap-3">
                <span class="text-amber-400 font-semibold">DoE ID: {{ school.doe_id }}</span>
                <span>•</span>
                <span class="text-sky-400 font-semibold">CBSE Aff. No: {{ school.cbse_aff }}</span>
                <span class="hidden sm:inline">•</span>
                <span class="hidden sm:inline">{{ school.category }}</span>
            </div>
            <div class="flex items-center gap-4">
                <span>Phone: {{ school.phone }}</span>
                <a href="/admin" class="text-amber-400 hover:text-amber-300 font-semibold underline">Admin Panel</a>
            </div>
        </div>
    </div>

    <nav class="sticky top-0 z-50 bg-slate-950/90 backdrop-blur border-b border-slate-800">
        <div class="max-w-6xl mx-auto px-4 py-4 flex justify-between items-center">
            <div>
                <a href="#" class="text-lg md:text-2xl font-extrabold text-white">{{ school.name }}</a>
                <p class="text-[11px] text-slate-400">Directorate of Education, GNCT of Delhi</p>
            </div>
            <div class="hidden lg:flex items-center space-x-6 text-sm font-medium text-slate-300">
                <a href="#about" class="hover:text-amber-400">Principal</a>
                <a href="#notices" class="hover:text-amber-400">Notices</a>
                <a href="#achievements" class="hover:text-amber-400">Toppers &amp; Awards</a>
                <a href="#academics" class="hover:text-amber-400">Academics</a>
                <a href="#facilities" class="hover:text-amber-400">Facilities</a>
                <a href="#contact" class="hover:text-amber-400">Contact</a>
                <a href="#admissions" class="bg-amber-500 text-slate-950 px-4 py-2 rounded-lg font-bold hover:bg-amber-400">Admission Inquiry</a>
            </div>
        </div>
    </nav>

    {% with messages = get_flashed_messages() %}
      {% if messages %}
        <div class="max-w-6xl mx-auto px-4 mt-6">
            <div class="bg-emerald-950 border border-emerald-500/40 text-emerald-300 px-4 py-3 rounded-xl text-sm">{{ messages[0] }}</div>
        </div>
      {% endif %}
    {% endwith %}

    <header class="py-20 px-4 border-b border-slate-800 bg-gradient-to-b from-slate-900 to-slate-950">
        <div class="max-w-6xl mx-auto grid lg:grid-cols-12 gap-10 items-center">
            <div class="lg:col-span-7">
                <span class="inline-block bg-slate-900 border border-slate-700 text-amber-400 text-xs font-semibold px-3.5 py-1.5 rounded-full mb-5">{{ school.category }}</span>
                <h1 class="text-4xl md:text-5xl font-extrabold text-white leading-tight mb-4">{{ school.name }}</h1>
                <p class="text-lg text-slate-300 mb-3">{{ school.tagline }}</p>
                <p class="text-sm text-slate-400 mb-8">{{ school.address }}</p>
                <div class="flex flex-wrap gap-4">
                    <a href="#admissions" class="bg-amber-500 text-slate-950 font-bold px-6 py-3 rounded-xl hover:bg-amber-400">Apply / Enquire Now</a>
                    <a href="#notices" class="bg-slate-900 border border-slate-700 text-white font-semibold px-6 py-3 rounded-xl hover:bg-slate-800">Latest Circulars</a>
                </div>
            </div>
            <div class="lg:col-span-5 grid grid-cols-2 gap-4">
                <div class="bg-slate-900 border border-slate-800 p-6 rounded-2xl">
                    <div class="text-xs uppercase text-slate-400">Classes</div>
                    <div class="text-2xl font-extrabold text-white mt-1">VI to XII</div>
                    <div class="text-xs text-amber-400 mt-1">Boys School</div>
                </div>
                <div class="bg-slate-900 border border-slate-800 p-6 rounded-2xl">
                    <div class="text-xs uppercase text-slate-400">Streams (XI–XII)</div>
                    <div class="text-2xl font-extrabold text-white mt-1">All 3</div>
                    <div class="text-xs text-sky-400 mt-1">Sci • Com • Hum</div>
                </div>
                <div class="bg-slate-900 border border-slate-800 p-6 rounded-2xl">
                    <div class="text-xs uppercase text-slate-400">DoE School ID</div>
                    <div class="text-2xl font-extrabold text-amber-400 mt-1">{{ school.doe_id }}</div>
                    <div class="text-xs text-slate-400 mt-1">GNCT of Delhi</div>
                </div>
                <div class="bg-slate-900 border border-slate-800 p-6 rounded-2xl">
                    <div class="text-xs uppercase text-slate-400">CBSE Affiliation</div>
                    <div class="text-2xl font-extrabold text-sky-400 mt-1">{{ school.cbse_aff }}</div>
                    <div class="text-xs text-slate-400 mt-1">Senior Secondary</div>
                </div>
            </div>
        </div>
    </header>

    <section id="about" class="max-w-6xl mx-auto px-4 py-16 grid lg:grid-cols-12 gap-8">
        <div class="lg:col-span-6 bg-slate-900 border border-slate-800 p-8 rounded-2xl flex flex-col justify-between">
            <div>
                <span class="text-xs font-bold uppercase text-amber-400">Leadership</span>
                <h2 class="text-2xl font-bold text-white mt-1 mb-5">From the Principal's Desk</h2>
                <p class="text-slate-300 leading-relaxed text-sm md:text-base italic">"{{ school.principal.message }}"</p>
            </div>
            <div class="mt-8 pt-6 border-t border-slate-800 flex items-center gap-4">
                <div class="w-12 h-12 rounded-full bg-amber-500/20 border border-amber-500/40 flex items-center justify-center text-amber-400 font-bold text-lg">RK</div>
                <div>
                    <div class="font-bold text-white">{{ school.principal.name }}</div>
                    <div class="text-xs text-slate-400">{{ school.principal.designation }} • {{ school.name }}</div>
                </div>
            </div>
        </div>

        <div id="notices" class="lg:col-span-6 bg-slate-900 border border-slate-800 p-8 rounded-2xl">
            <div class="flex items-center justify-between mb-6">
                <div>
                    <span class="text-xs font-bold uppercase text-sky-400">Updates</span>
                    <h2 class="text-2xl font-bold text-white mt-1">Notice Board</h2>
                </div>
                <span class="text-xs bg-slate-800 text-slate-300 px-3 py-1 rounded-full">2026–27</span>
            </div>
            <div class="divide-y divide-slate-800 max-h-80 overflow-y-auto pr-2">
                {% for notice in school.notices %}
                <div class="py-3.5 flex items-start justify-between gap-4">
                    <div>
                        <span class="inline-block text-[11px] font-semibold text-amber-300 bg-amber-500/10 border border-amber-500/20 px-2 py-0.5 rounded">{{ notice.tag }}</span>
                        <p class="text-sm font-medium text-slate-200 mt-1.5">{{ notice.title }}</p>
                    </div>
                    <span class="text-xs text-slate-500 whitespace-nowrap pt-1">{{ notice.date }}</span>
                </div>
                {% endfor %}
            </div>
        </div>
    </section>

    <section id="achievements" class="bg-slate-900/50 border-y border-slate-800 py-16 px-4">
        <div class="max-w-6xl mx-auto">
            <div class="text-center max-w-2xl mx-auto mb-12">
                <span class="text-xs font-bold uppercase text-amber-400">Hall of Fame</span>
                <h2 class="text-3xl font-bold text-white mt-1">School Toppers &amp; Achievements</h2>
                <p class="text-sm text-slate-400 mt-2">Celebrating academic excellence, board toppers, and co-curricular victories.</p>
            </div>
            <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
                {% for item in school.achievements %}
                <div class="bg-slate-950 border border-slate-800 p-6 rounded-2xl hover:border-amber-500/40 transition">
                    <div class="flex justify-between items-start mb-4">
                        <span class="text-xs font-semibold bg-amber-500/15 text-amber-400 border border-amber-500/30 px-2.5 py-1 rounded-full">{{ item.year }}</span>
                        <span class="text-xl font-extrabold text-sky-400">{{ item.score }}</span>
                    </div>
                    <h3 class="text-lg font-bold text-white">{{ item.student }}</h3>
                    <p class="text-xs text-amber-400 font-medium mt-0.5">{{ item.class_stream }}</p>
                    <p class="text-xs text-slate-400 mt-3 pt-3 border-t border-slate-800">{{ item.title }}</p>
                </div>
                {% endfor %}
            </div>
        </div>
    </section>

    <section id="academics" class="py-16 px-4">
        <div class="max-w-6xl mx-auto">
            <div class="text-center max-w-2xl mx-auto mb-12">
                <span class="text-xs font-bold uppercase text-sky-400">Curriculum</span>
                <h2 class="text-3xl font-bold text-white mt-1">Academic Wings &amp; Streams</h2>
                <p class="text-sm text-slate-400 mt-2">Structured learning from Class VI to Class XII across Science, Commerce, and Humanities.</p>
            </div>
            <div class="grid md:grid-cols-3 gap-6">
                {% for item in school.academics %}
                <div class="bg-slate-900 border border-slate-800 p-7 rounded-2xl">
                    <span class="text-xs font-semibold text-sky-400">{{ item.streams }}</span>
                    <h3 class="text-xl font-bold text-white mt-1 mb-3">{{ item.wing }}</h3>
                    <p class="text-sm text-slate-400 leading-relaxed">{{ item.desc }}</p>
                </div>
                {% endfor %}
            </div>
        </div>
    </section>

    <section id="facilities" class="bg-slate-900/50 border-y border-slate-800 py-16 px-4">
        <div class="max-w-6xl mx-auto">
            <div class="text-center max-w-2xl mx-auto mb-12">
                <span class="text-xs font-bold uppercase text-amber-400">Campus</span>
                <h2 class="text-3xl font-bold text-white mt-1">School Facilities</h2>
            </div>
            <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
                {% for fac in school.facilities %}
                <div class="bg-slate-950 border border-slate-800 p-6 rounded-2xl">
                    <h3 class="text-lg font-bold text-white mb-2">{{ fac.title }}</h3>
                    <p class="text-sm text-slate-400 leading-relaxed">{{ fac.desc }}</p>
                </div>
                {% endfor %}
            </div>
        </div>
    </section>

    <section id="contact" class="max-w-6xl mx-auto px-4 py-16 grid lg:grid-cols-12 gap-10">
        <div class="lg:col-span-5 flex flex-col justify-center">
            <span class="text-xs font-bold uppercase text-sky-400">Get In Touch</span>
            <h2 class="text-3xl font-bold text-white mt-1 mb-6">Campus Location &amp; Contact</h2>
            <div class="space-y-4 text-sm">
                <div class="bg-slate-900 border border-slate-800 p-4 rounded-xl">
                    <div class="text-xs text-slate-400 uppercase font-semibold">School Address</div>
                    <div class="text-slate-200 mt-1">{{ school.address }}</div>
                </div>
                <div class="bg-slate-900 border border-slate-800 p-4 rounded-xl">
                    <div class="text-xs text-slate-400 uppercase font-semibold">Office Phone</div>
                    <div class="text-slate-200 mt-1">{{ school.phone }}</div>
                </div>
                <div class="grid grid-cols-2 gap-4">
                    <div class="bg-slate-900 border border-slate-800 p-4 rounded-xl">
                        <div class="text-xs text-slate-400 uppercase font-semibold">DoE School ID</div>
                        <div class="text-amber-400 font-bold mt-1">{{ school.doe_id }}</div>
                    </div>
                    <div class="bg-slate-900 border border-slate-800 p-4 rounded-xl">
                        <div class="text-xs text-slate-400 uppercase font-semibold">CBSE Aff. No.</div>
                        <div class="text-sky-400 font-bold mt-1">{{ school.cbse_aff }}</div>
                    </div>
                </div>
            </div>
        </div>

        <div id="admissions" class="lg:col-span-7 bg-slate-900 border border-slate-800 p-8 rounded-2xl">
            <h3 class="text-2xl font-bold text-white mb-2">Admission Inquiry (Classes VI – XII)</h3>
            <p class="text-sm text-slate-400 mb-6">Submit student details for admission queries and counseling.</p>
            <form method="POST" action="/apply" class="grid sm:grid-cols-2 gap-4">
                <div>
                    <label class="block text-xs font-semibold uppercase text-slate-400 mb-1.5">Student Name</label>
                    <input type="text" name="student_name" required class="w-full bg-slate-950 border border-slate-700 rounded-xl px-4 py-2.5 text-sm text-white">
                </div>
                <div>
                    <label class="block text-xs font-semibold uppercase text-slate-400 mb-1.5">Class / Stream</label>
                    <select name="grade" class="w-full bg-slate-950 border border-slate-700 rounded-xl px-4 py-2.5 text-sm text-white">
                        <option>Class VI</option>
                        <option>Class VII</option>
                        <option>Class VIII</option>
                        <option>Class IX</option>
                        <option>Class XI – Science</option>
                        <option>Class XI – Commerce</option>
                        <option>Class XI – Humanities</option>
                    </select>
                </div>
                <div>
                    <label class="block text-xs font-semibold uppercase text-slate-400 mb-1.5">Parent / Guardian Name</label>
                    <input type="text" name="parent_name" required class="w-full bg-slate-950 border border-slate-700 rounded-xl px-4 py-2.5 text-sm text-white">
                </div>
                <div>
                    <label class="block text-xs font-semibold uppercase text-slate-400 mb-1.5">Mobile Number</label>
                    <input type="tel" name="phone" required class="w-full bg-slate-950 border border-slate-700 rounded-xl px-4 py-2.5 text-sm text-white">
                </div>
                <div class="sm:col-span-2 pt-2">
                    <button type="submit" class="w-full bg-amber-500 text-slate-950 font-bold py-3 rounded-xl hover:bg-amber-400">Submit Inquiry</button>
                </div>
            </form>
        </div>
    </section>

    <footer class="bg-slate-900 border-t border-slate-800 py-8 px-4 text-center text-sm text-slate-400">
        <p class="font-bold text-white text-base">{{ school.name }}</p>
        <p class="mt-1">{{ school.address }} • Phone: {{ school.phone }}</p>
        <p class="mt-1 text-xs text-slate-500">DoE ID: {{ school.doe_id }} | CBSE Affiliation No: {{ school.cbse_aff }}</p>
        <p class="mt-4 text-xs text-slate-600">© 2026 {{ school.name }}. All Rights Reserved.</p>
    </footer>

</body>
</html>"""

ADMIN_TEMPLATE = """<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Admin Panel - {{ school.name }}</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-950 text-slate-200 font-sans p-6">
    <div class="max-w-6xl mx-auto">
        <div class="flex flex-wrap justify-between items-center gap-4 border-b border-slate-800 pb-6 mb-8">
            <div>
                <h1 class="text-2xl font-bold text-white">School Admin Dashboard</h1>
                <p class="text-xs text-slate-400">{{ school.name }} (DoE ID: {{ school.doe_id }} | CBSE: {{ school.cbse_aff }})</p>
            </div>
            <a href="/" class="bg-slate-800 hover:bg-slate-700 text-white text-sm px-4 py-2 rounded-lg">Back to Website</a>
        </div>

        {% with messages = get_flashed_messages() %}
          {% if messages %}
            <div class="bg-amber-500/10 border border-amber-500/40 text-amber-300 px-4 py-3 rounded-xl text-sm mb-6">{{ messages[0] }}</div>
          {% endif %}
        {% endwith %}

        <div class="grid lg:grid-cols-3 gap-8">
            <div class="bg-slate-900 border border-slate-800 p-6 rounded-2xl">
                <h2 class="text-lg font-bold text-white mb-4">Post Notice / Circular</h2>
                <form method="POST" action="/admin/add-notice" class="space-y-3">
                    <input type="password" name="password" required placeholder="Admin Password (admin123)" class="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white">
                    <select name="tag" class="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white">
                        <option>Circular</option>
                        <option>Admissions</option>
                        <option>Exams</option>
                        <option>Academics</option>
                        <option>Events</option>
                    </select>
                    <input type="text" name="title" required placeholder="Notice Headline..." class="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white">
                    <button type="submit" class="w-full bg-amber-500 text-slate-950 font-bold py-2.5 rounded-lg hover:bg-amber-400 text-sm">Publish Notice</button>
                </form>

                <h3 class="text-xs font-bold uppercase text-slate-400 mt-6 mb-3">Active Notices</h3>
                <div class="space-y-2 max-h-64 overflow-y-auto">
                    {% for notice in school.notices %}
                    <div class="flex justify-between items-center bg-slate-950 border border-slate-800 p-3 rounded-lg text-xs gap-2">
                        <span class="truncate">{{ notice.title }}</span>
                        <form method="POST" action="/admin/delete-notice/{{ loop.index0 }}" class="flex items-center gap-1 shrink-0">
                            <input type="password" name="password" placeholder="Pass" required class="w-16 bg-slate-900 border border-slate-700 rounded px-1.5 py-1 text-[11px]">
                            <button type="submit" class="text-red-400 hover:text-red-300 font-semibold px-1.5">Delete</button>
                        </form>
                    </div>
                    {% endfor %}
                </div>
            </div>

            <div class="bg-slate-900 border border-slate-800 p-6 rounded-2xl">
                <h2 class="text-lg font-bold text-white mb-4">Add Topper / Achievement</h2>
                <form method="POST" action="/admin/add-achievement" class="space-y-3">
                    <input type="password" name="password" required placeholder="Admin Password (admin123)" class="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white">
                    <input type="text" name="student" required placeholder="Student / Team Name" class="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white">
                    <div class="grid grid-cols-2 gap-2">
                        <input type="text" name="class_stream" required placeholder="Class XII Sci" class="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white">
                        <input type="text" name="score" required placeholder="98.4% or 1st" class="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white">
                    </div>
                    <div class="grid grid-cols-3 gap-2">
                        <input type="text" name="title" required placeholder="Achievement Title" class="col-span-2 w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white">
                        <input type="text" name="year" required placeholder="2026" class="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm text-white">
                    </div>
                    <button type="submit" class="w-full bg-sky-500 text-slate-950 font-bold py-2.5 rounded-lg hover:bg-sky-400 text-sm">Add Achievement</button>
                </form>

                <h3 class="text-xs font-bold uppercase text-slate-400 mt-6 mb-3">Current Achievements</h3>
                <div class="space-y-2 max-h-64 overflow-y-auto">
                    {% for item in school.achievements %}
                    <div class="flex justify-between items-center bg-slate-950 border border-slate-800 p-3 rounded-lg text-xs gap-2">
                        <span class="truncate">{{ item.student }} ({{ item.score }})</span>
                        <form method="POST" action="/admin/delete-achievement/{{ loop.index0 }}" class="flex items-center gap-1 shrink-0">
                            <input type="password" name="password" placeholder="Pass" required class="w-16 bg-slate-900 border border-slate-700 rounded px-1.5 py-1 text-[11px]">
                            <button type="submit" class="text-red-400 hover:text-red-300 font-semibold px-1.5">Delete</button>
                        </form>
                    </div>
                    {% endfor %}
                </div>
            </div>

            <div class="bg-slate-900 border border-slate-800 p-6 rounded-2xl">
                <h2 class="text-lg font-bold text-white mb-4">Admission Inquiries ({{ school.inquiries|length }})</h2>
                {% if school.inquiries %}
                <div class="space-y-3 max-h-[34rem] overflow-y-auto">
                    {% for inq in school.inquiries|reverse %}
                    <div class="bg-slate-950 border border-slate-800 p-4 rounded-xl text-sm">
                        <div class="flex justify-between font-bold text-white">
                            <span>{{ inq.student_name }}</span>
                            <span class="text-amber-400 text-xs">{{ inq.grade }}</span>
                        </div>
                        <div class="text-xs text-slate-400 mt-1">Parent: {{ inq.parent_name }} | Phone: {{ inq.phone }}</div>
                        <div class="text-[11px] text-slate-500 mt-1">Submitted: {{ inq.submitted_at }}</div>
                    </div>
                    {% endfor %}
                </div>
                {% else %}
                <p class="text-sm text-slate-500">No admission inquiries submitted yet.</p>
                {% endif %}
            </div>
        </div>
    </div>
</body>
</html>"""

@app.route("/")
def home():
    school = load_data()
    return render_template_string(PUBLIC_TEMPLATE, school=school)

@app.route("/apply", methods=["POST"])
def apply():
    school = load_data()
    entry = {
        "student_name": request.form.get("student_name"),
        "grade": request.form.get("grade"),
        "parent_name": request.form.get("parent_name"),
        "phone": request.form.get("phone"),
        "submitted_at": datetime.now().strftime("%d %b %Y, %I:%M %p")
    }
    school["inquiries"].append(entry)
    save_data(school)
    flash(f"Thank you, {entry['parent_name']}! Inquiry for {entry['student_name']} ({entry['grade']}) recorded.")
    return redirect(url_for("home"))

@app.route("/admin")
def admin():
    school = load_data()
    return render_template_string(ADMIN_TEMPLATE, school=school)

@app.route("/admin/add-notice", methods=["POST"])
def add_notice():
    if request.form.get("password") != ADMIN_PASSWORD:
        flash("Incorrect admin password.")
        return redirect(url_for("admin"))
    school = load_data()
    school["notices"].insert(0, {
        "date": datetime.now().strftime("%d %b %Y"),
        "tag": request.form.get("tag"),
        "title": request.form.get("title")
    })
    save_data(school)
    flash("Notice published!")
    return redirect(url_for("admin"))

@app.route("/admin/delete-notice/<int:index>", methods=["POST"])
def delete_notice(index):
    if request.form.get("password") != ADMIN_PASSWORD:
        flash("Incorrect admin password.")
        return redirect(url_for("admin"))
    school = load_data()
    if 0 <= index < len(school["notices"]):
        school["notices"].pop(index)
        save_data(school)
        flash("Notice deleted.")
    return redirect(url_for("admin"))

@app.route("/admin/add-achievement", methods=["POST"])
def add_achievement():
    if request.form.get("password") != ADMIN_PASSWORD:
        flash("Incorrect admin password.")
        return redirect(url_for("admin"))
    school = load_data()
    school["achievements"].insert(0, {
        "student": request.form.get("student"),
        "class_stream": request.form.get("class_stream"),
        "score": request.form.get("score"),
        "title": request.form.get("title"),
        "year": request.form.get("year")
    })
    save_data(school)
    flash("Topper / Achievement added!")
    return redirect(url_for("admin"))

@app.route("/admin/delete-achievement/<int:index>", methods=["POST"])
def delete_achievement(index):
    if request.form.get("password") != ADMIN_PASSWORD:
        flash("Incorrect admin password.")
        return redirect(url_for("admin"))
    school = load_data()
    if 0 <= index < len(school["achievements"]):
        school["achievements"].pop(index)
        save_data(school)
        flash("Achievement deleted.")
    return redirect(url_for("admin"))

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")

if __name__ == "__main__":
    Timer(1, open_browser).start()
    app.run(debug=False)
