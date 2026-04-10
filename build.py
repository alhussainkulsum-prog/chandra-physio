import os

style_css = """
:root {
    --primary: #1f6e62;
    --primary-light: #2d9484;
    --primary-dark: #144941;
    --secondary: #3b82f6;
    --bg-light: #e6f4f1;
    --bg-gradient: linear-gradient(135deg, #ffffff 0%, #e6f4f1 100%);
    --text-dark: #1f2937;
    --text-muted: #4b5563;
    --white: #ffffff;
    --font-main: 'Outfit', sans-serif;
    --radius: 16px;
    --shadow: 0 10px 30px rgba(31, 110, 98, 0.15);
}

* { margin: 0; padding: 0; box-sizing: border-box; scroll-behavior: smooth; }
body { font-family: var(--font-main); color: var(--text-dark); background-color: var(--white); overflow-x: hidden; }

/* Navbar */
.navbar {
    display: flex; justify-content: space-between; align-items: center;
    padding: 15px 5%; background-color: var(--white); box-shadow: 0 4px 15px rgba(0,0,0,0.05);
    position: sticky; top: 0; z-index: 1000;
}
.logo-container { display: flex; align-items: center; gap: 15px; }

/* Increase Logo Size as requested */
.logo-img img { height: 100px; width: auto; object-fit: contain; }

.logo-text { font-size: 1.8rem; font-weight: 800; color: var(--primary); text-transform: uppercase; letter-spacing: 1px; }

.nav-links { display: flex; list-style: none; gap: 25px; }
.nav-links li a { text-decoration: none; color: var(--primary); font-weight: 600; font-size: 1.1rem; padding: 5px 10px; transition: all 0.3s; }
.nav-links li a:hover { color: var(--primary-light); }
.nav-links li.active a { font-weight: 800; border-bottom: 3px solid var(--primary); }

.btn-primary { background-color: #3b7ea1; color: var(--white); border: none; padding: 12px 28px; border-radius: 30px; font-weight: 600; font-size: 1.05rem; cursor: pointer; transition: all 0.3s ease; box-shadow: 0 6px 15px rgba(59, 126, 161, 0.3); }
.btn-primary:hover { background-color: #2b5f7a; transform: translateY(-3px) scale(1.02); }

/* Hero Section */
.hero-section { display: flex; align-items: center; justify-content: center; gap: 50px; padding: 80px 10%; background: var(--bg-gradient); min-height: 85vh; }
.carousel-container { width: 60%; max-width: 900px; perspective: 1000px; }
.swiper { width: 100%; padding-top: 40px; padding-bottom: 60px; }
.swiper-slide { background-position: center; background-size: cover; width: 400px !important; height: 400px !important; border-radius: var(--radius); background-color: var(--white); box-shadow: 0 15px 35px rgba(0,0,0,0.15); overflow: hidden; position: relative; }
.slide-content { display: flex; flex-direction: column; height: 100%; background-color: var(--white); text-decoration: none; color: inherit; }
.slide-content h3 { text-align: center; padding: 18px; color: var(--primary); font-weight: 800; font-size: 1.4rem; text-transform: uppercase; letter-spacing: 1px; }
.slide-content img { width: 100%; height: calc(100% - 60px); object-fit: cover; transition: transform 0.5s ease; }
.swiper-slide-active:hover .slide-content img { transform: scale(1.05); }

/* Profile Card on Home */
.profile-card { width: 400px; height: 500px; background: var(--white); border-radius: var(--radius); overflow: hidden; box-shadow: 0 20px 40px rgba(0,0,0,0.15); border: 4px solid var(--primary); transform-style: preserve-3d; cursor: pointer; transition: box-shadow 0.3s ease; position: relative; }
.profile-img { width: 100%; height: 100%; object-fit: cover; }
.profile-name { position: absolute; bottom: 0; left: 0; right: 0; background: linear-gradient(to right, rgba(31, 110, 98, 0.95), rgba(45, 148, 132, 0.95)); color: var(--white); text-align: center; padding: 25px; font-weight: 800; font-size: 1.6rem; transform: translateZ(60px); }

/* Split Sections for new pages */
.split-page { display: flex; align-items: center; justify-content: center; gap: 60px; padding: 80px 10%; min-height: 85vh; background: var(--bg-gradient); }
.split-image-container { flex: 1; display: flex; justify-content: center; transform-style: preserve-3d; }
.split-image { width: 100%; max-width: 500px; border-radius: var(--radius); box-shadow: var(--shadow); object-fit: cover; height: 500px; border: 4px solid var(--white); transform: translateZ(30px); }
.split-content { flex: 1; }
.split-content h2 { font-size: 3rem; color: var(--primary); margin-bottom: 30px; font-weight: 800; }
.split-content p { font-size: 1.2rem; line-height: 1.8; color: var(--text-muted); margin-bottom: 20px; }

/* Grid blocks directly inside split-content */
.split-grid { display: grid; gap: 20px; margin-top: 30px; }
.split-card { background: var(--white); padding: 25px; border-radius: 12px; box-shadow: var(--shadow); border-left: 5px solid var(--primary); transform-style: preserve-3d; transition: transform 0.3s; }
.split-card h4 { color: var(--primary); font-size: 1.4rem; margin-bottom: 10px; transform: translateZ(20px); }
.split-card p { color: var(--text-muted); font-size: 1.1rem; transform: translateZ(10px); }

.swiper-pagination-bullet { background: var(--primary) !important; opacity: 0.5; width: 10px !important; height: 10px !important; }
.swiper-pagination-bullet-active { background: var(--primary-dark) !important; opacity: 1; width: 20px !important; border-radius: 5px !important; }

/* fade up animation */
.fade-up { opacity: 0; transform: translateY(30px); animation: fadeUp 0.8s forwards; }
@keyframes fadeUp { to { opacity: 1; transform: translateY(0); } }

/* Button outlines */
.btn-outline { background-color: transparent; color: var(--primary); border: 2px solid var(--primary); padding: 12px 24px; border-radius: 30px; font-weight: 700; font-size: 1rem; cursor: pointer; transition: all 0.3s ease; margin-top: 15px; }
.btn-outline:hover { background-color: var(--primary); color: var(--white); }
"""

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(style_css)

def generate_header(active_page):
    links = [
        ("index.html", "Home"),
        ("location.html", "Location Schedule"),
        ("who.html", "Whom I Help"),
        ("how.html", "How I Help"),
        ("about.html", "About Me")
    ]
    
    li_elements = []
    for url, text in links:
        active_class = ' class="active"' if url == active_page else ''
        li_elements.append(f'<li{active_class}><a href="{url}">{text}</a></li>')
        
    nav_links = "\n            ".join(li_elements)
    
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Physio Chandra - {active_page.replace('.html', '').capitalize()}</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/swiper@10/swiper-bundle.min.css"/>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <nav class="navbar">
        <div class="logo-container">
            <div class="logo-img">
                <img src="assets/logo.jpeg" alt="Physio Chandra Logo">
            </div>
            <div class="logo-text">PHYSIO CHANDRA</div>
        </div>
        <ul class="nav-links">
            {nav_links}
        </ul>
        <button class="btn-primary">Book appointment</button>
    </nav>
"""

footer = """
    <script src="https://cdnjs.cloudflare.com/ajax/libs/vanilla-tilt/1.8.0/vanilla-tilt.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/swiper@10/swiper-bundle.min.js"></script>
    <script src="script.js"></script>
</body>
</html>
"""

# index.html
index_content = generate_header("index.html") + """
    <main>
        <section class="hero-section fade-up">
            <div class="carousel-container">
                <div class="swiper mySwiper">
                    <div class="swiper-wrapper">
                        <div class="swiper-slide" data-tilt>
                            <a href="who.html" class="slide-content">
                                <h3>HEADACHE & VERTIGO</h3>
                                <img src="assets/carousel1.jpg" alt="Vertigo Therapy">
                            </a>
                        </div>
                        <div class="swiper-slide" data-tilt>
                            <a href="how.html" class="slide-content">
                                <h3>MANUAL THERAPY</h3>
                                <img src="assets/carousel2.jpg" alt="Manual Therapy">
                            </a>
                        </div>
                        <div class="swiper-slide" data-tilt>
                            <a href="about.html" class="slide-content">
                                <h3>REHAB EXERCISES</h3>
                                <img src="assets/carousel3.jpg" alt="Rehab Exercises">
                            </a>
                        </div>
                    </div>
                    <div class="swiper-pagination"></div>
                </div>
            </div>
            <div class="profile-card" data-tilt data-tilt-glare data-tilt-max-glare="0.5">
                <img src="https://images.unsplash.com/photo-1622253692010-333f2da6031d?w=800&q=80" alt="Chandra Matla" class="profile-img">
                <div class="profile-name">Chandra Matla</div>
            </div>
        </section>
    </main>
""" + footer

# location.html
location_content = generate_header("location.html") + """
    <main class="split-page fade-up">
        <div class="split-image-container" data-tilt>
            <img src="assets/carousel3.jpg" alt="Locations" class="split-image">
        </div>
        <div class="split-content">
            <h2>Work Locations & Schedule</h2>
            <div class="split-grid">
                <div class="split-card" data-tilt>
                    <h4>Central District Clinic</h4>
                    <p><strong>Time:</strong> Mon - Wed, 9:00 AM - 5:00 PM</p>
                    <p>123 Wellness Blvd, City Center</p>
                    <button class="btn-outline">Book an appointment</button>
                </div>
                <div class="split-card" data-tilt>
                    <h4>Northfield Health Center</h4>
                    <p><strong>Time:</strong> Thu - Fri, 10:00 AM - 6:00 PM</p>
                    <p>456 Health Ave, North Suburbs</p>
                    <button class="btn-outline">Book an appointment</button>
                </div>
            </div>
        </div>
    </main>
""" + footer

# who.html
who_content = generate_header("who.html") + """
    <main class="split-page fade-up">
        <div class="split-image-container" data-tilt>
            <img src="assets/carousel1.jpg" alt="Whom I Help" class="split-image">
        </div>
        <div class="split-content">
            <h2>Whom I Help</h2>
            <p>I specialize in providing high-quality physiotherapy tailored to individuals struggling with various physical challenges. If you fit into any of these categories, I can help you achieve a pain-free, active lifestyle.</p>
            <div class="split-grid">
                <div class="split-card" data-tilt>
                    <h4>Athletes & Sports Enthusiasts</h4>
                    <p>Performance enhancement, injury prevention, and fast recovery routines.</p>
                </div>
                <div class="split-card" data-tilt>
                    <h4>Seniors & Elders</h4>
                    <p>Fall prevention, arthritis management, and sustained mobility.</p>
                </div>
                <div class="split-card" data-tilt>
                    <h4>Desk Workers & Corporate</h4>
                    <p>Postural correction and repetitive strain injury management from desk work.</p>
                </div>
            </div>
        </div>
    </main>
""" + footer

# how.html
how_content = generate_header("how.html") + """
    <main class="split-page fade-up">
        <div class="split-image-container" data-tilt>
            <img src="assets/carousel2.jpg" alt="How I Help" class="split-image">
        </div>
        <div class="split-content">
            <h2>How I Help</h2>
            <p>My treatment approach is patient-centered and hands-on. I utilize evidence-based practices to ensure you get the absolute best outcomes for your recovery journey.</p>
            <div class="split-grid">
                <div class="split-card" data-tilt>
                    <h4>Advanced Manual Therapy</h4>
                    <p>Precision hands-on techniques, tissue mobilization, and joint adjustments for immediate relief.</p>
                </div>
                <div class="split-card" data-tilt>
                    <h4>Functional Rehab</h4>
                    <p>Custom-tailored exercise prescriptions designed to build enduring strength and flexibility.</p>
                </div>
                <div class="split-card" data-tilt>
                    <h4>Holistic Education</h4>
                    <p>Empowering you with ergonomic strategies and self-management protocols for long-term health.</p>
                </div>
            </div>
        </div>
    </main>
""" + footer

# about.html
about_content = generate_header("about.html") + """
    <main class="split-page fade-up">
        <div class="split-image-container" data-tilt data-tilt-glare data-tilt-max-glare="0.4">
            <img src="https://images.unsplash.com/photo-1622253692010-333f2da6031d?w=800&q=80" alt="Chandra Matla" class="split-image" style="height: 600px;">
        </div>
        <div class="split-content">
            <h2>About Me</h2>
            <p style="font-size: 1.4rem;"><strong>Welcome! I am Chandra, a dedicated clinical physiotherapist.</strong></p>
            <p>With extensive experience in helping patients overcome pain, regain mobility, and elevate their performance, I am deeply committed to your physiological wellbeing.</p>
            <p>My approach goes beyond simply treating the symptoms; I look at the whole picture to uncover the root cause of your discomfort. With a personalized and evidence-based approach, my mission is to provide premium care tailored to your unique lifestyle and goals.</p>
            <br>
            <button class="btn-primary">Book an appointment with me</button>
        </div>
    </main>
""" + footer

for name, content in [('index.html', index_content), ('location.html', location_content), ('who.html', who_content), ('how.html', how_content), ('about.html', about_content)]:
    with open(name, 'w', encoding='utf-8') as f:
        f.write(content)

script_js = """
// 3D Carousel Setup
if(document.querySelector('.mySwiper')) {
    const swiper = new Swiper('.mySwiper', {
        effect: 'coverflow',
        grabCursor: true,
        centeredSlides: true,
        slidesPerView: 'auto',
        coverflowEffect: {
            rotate: 20, 
            stretch: 0,
            depth: 350,   
            modifier: 1, 
            slideShadows: true,
        },
        pagination: {
            el: '.swiper-pagination',
            clickable: true,
        },
        loop: true,
        autoplay: {
            delay: 3500,
            disableOnInteraction: false,
        }
    });
}

// 3D Tilt Effect
VanillaTilt.init(document.querySelectorAll("[data-tilt]"), {
    max: 12,
    speed: 600,
    glare: true,
    "max-glare": 0.15,
    perspective: 1000
});
"""

with open('script.js', 'w', encoding='utf-8') as f:
    f.write(script_js)
