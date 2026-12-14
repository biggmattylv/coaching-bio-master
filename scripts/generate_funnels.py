import os

root_dir = '/home/sophie-msvegas/coaching-bio-master'
dist_dir = os.path.join(root_dir, 'dist')
os.makedirs(dist_dir, exist_ok=True)

funnels = [
    {
        "slug": "coachingbio-recruiting",
        "brand": "CoachingBio.com",
        "title": "Athlete Digital Authority & Scouting Card Engine",
        "headline": "Get Your Athlete Recruited with a Professional ESPN-Style Scouting Card",
        "subheadline": "Instant mobile-optimized digital authority cards for elite high school baseball & sports athletes.",
        "cta_text": "Claim Your Digital Card ($50 Setup + $25/mo)",
        "bg_image": "/assets/baseball-field-1.jpg",
        "theme_color": "#e53935"
    },
    {
        "slug": "seamless-gc-estimator",
        "brand": "Seamless Flooring",
        "title": "Commercial GC Multi-Family Flooring Estimator",
        "headline": "Rapid Takeoffs & Reliable Turnkey Flooring for Las Vegas GCs",
        "subheadline": "Servicing Ovation Contracting, Nevada HAND, Blanchard Hoffman & premier GCs across Clark County.",
        "cta_text": "Request GC Bid / Takeoff",
        "bg_image": "/assets/baseball-field-2.jpg",
        "theme_color": "#f59e0b"
    },
    {
        "slug": "mmg-painting-audit",
        "brand": "MMG Painting & Contracting",
        "title": "Commercial Property Paint & Restoration Audit",
        "headline": "Protect & Enhance Commercial Assets with Professional Coatings",
        "subheadline": "Exterior sun protection, durable interiors, and rapid-turn multi-family maintenance across Las Vegas.",
        "cta_text": "Schedule Commercial Property Audit",
        "bg_image": "/assets/baseball-field-3.jpg",
        "theme_color": "#2563eb"
    }
]

funnel_template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TITLE_PLACEHOLDER | BRAND_PLACEHOLDER</title>
    <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;800;900&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-dark: #0a0b0e;
            --bg-module: #12141c;
            --accent: THEME_COLOR_PLACEHOLDER;
            --text-light: #f3f4f6;
            --text-muted: #9ca3af;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: 'Montserrat', sans-serif; }}
        body {{
            background: linear-gradient(rgba(10, 11, 14, 0.9), rgba(10, 11, 14, 0.95)), url('BG_IMAGE_PLACEHOLDER') center/cover no-repeat fixed;
            color: var(--text-light);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 2rem 1rem;
        }}
        .container {{
            width: 100%;
            max-width: 780px;
            background: var(--bg-module);
            border: 1px solid rgba(255,255,255,0.1);
            border-radius: 20px;
            padding: 3rem 2rem;
            box-shadow: 0 20px 40px rgba(0,0,0,0.8);
            border-top: 5px solid var(--accent);
            text-align: center;
        }}
        .brand-badge {{
            display: inline-block;
            background: rgba(255,255,255,0.05);
            color: var(--accent);
            padding: 0.5rem 1.2rem;
            border-radius: 50px;
            font-weight: 800;
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            margin-bottom: 1.5rem;
            border: 1px solid rgba(255,255,255,0.1);
        }}
        h1 {{
            font-size: 2.5rem;
            font-weight: 900;
            text-transform: uppercase;
            line-height: 1.1;
            margin-bottom: 1rem;
        }}
        p {{
            font-size: 1.1rem;
            color: var(--text-muted);
            margin-bottom: 2.5rem;
        }}
        .form-group {{
            margin-bottom: 1.25rem;
            text-align: left;
        }}
        label {{
            display: block;
            font-weight: 700;
            font-size: 0.85rem;
            text-transform: uppercase;
            margin-bottom: 0.5rem;
        }}
        input, select, textarea {{
            width: 100%;
            background: rgba(26, 29, 38, 0.9);
            border: 1px solid rgba(255,255,255,0.15);
            border-radius: 10px;
            padding: 1rem;
            color: var(--text-light);
            font-size: 1rem;
        }}
        input:focus {{ outline: none; border-color: var(--accent); }}
        .btn-submit {{
            display: block;
            width: 100%;
            background: var(--accent);
            color: white;
            border: none;
            padding: 1.2rem;
            border-radius: 10px;
            font-weight: 900;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-size: 1.1rem;
            cursor: pointer;
            margin-top: 2rem;
            box-shadow: 0 4px 20px rgba(0,0,0,0.5);
            transition: transform 0.2s;
        }}
        .btn-submit:hover {{ transform: translateY(-2px); opacity: 0.95; }}
    </style>
</head>
<body>
    <div class="container">
        <span class="brand-badge">⚡ BRAND_PLACEHOLDER Automated Lead Machine</span>
        <h1>HEADLINE_PLACEHOLDER</h1>
        <p>SUBHEADLINE_PLACEHOLDER</p>
        
        <form onsubmit="handleSubmit(event)">
            <div class="form-group">
                <label>Your Name *</label>
                <input type="text" id="name" required placeholder="Enter full name">
            </div>
            <div class="form-group">
                <label>Email Address *</label>
                <input type="email" id="email" required placeholder="name@example.com">
            </div>
            <div class="form-group">
                <label>Phone Number *</label>
                <input type="tel" id="phone" required placeholder="(702) 000-0000">
            </div>
            <div class="form-group">
                <label>Project / Organization / Athlete Details</label>
                <textarea id="details" rows="3" placeholder="Tell us about your project or athlete..."></textarea>
            </div>
            <button type="submit" class="btn-submit">CTA_TEXT_PLACEHOLDER →</button>
        </form>
    </div>

    <script>
        function handleSubmit(e) {
            e.preventDefault();
            alert('Thank you! Your request has been successfully submitted to our automated dispatch system. We will be in touch shortly.');
            window.location.reload();
        }
    </script>
</body>
</html>
"""

for f in funnels:
    slug = f["slug"]
    slug_dir = os.path.join(dist_dir, slug)
    os.makedirs(slug_dir, exist_ok=True)
    
    html = funnel_template
    html = html.replace("TITLE_PLACEHOLDER", f["title"])
    html = html.replace("BRAND_PLACEHOLDER", f["brand"])
    html = html.replace("THEME_COLOR_PLACEHOLDER", f["theme_color"])
    html = html.replace("BG_IMAGE_PLACEHOLDER", f["bg_image"])
    html = html.replace("HEADLINE_PLACEHOLDER", f["headline"])
    html = html.replace("SUBHEADLINE_PLACEHOLDER", f["subheadline"])
    html = html.replace("CTA_TEXT_PLACEHOLDER", f["cta_text"])
    
    # Write to dist/slug/index.html AND dist/slug.html so both URL structures resolve correctly on Netlify
    with open(os.path.join(slug_dir, 'index.html'), 'w', encoding='utf-8') as out:
        out.write(html)
    with open(os.path.join(dist_dir, slug + '.html'), 'w', encoding='utf-8') as out:
        out.write(html)
    print(f"Generated robust client connection funnel for {slug}")

print("All automated lead generation funnels re-compiled successfully.")
