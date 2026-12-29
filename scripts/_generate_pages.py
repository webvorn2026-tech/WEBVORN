#!/usr/bin/env python3
"""Generate all Webvorn inner service and legal pages."""

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if os.path.basename(os.path.dirname(os.path.abspath(__file__))) == 'scripts' else os.path.dirname(os.path.abspath(__file__))

SHARED_HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{meta_desc}">
    <title>{title} — Webvorn Digital Agency</title>
    <link rel="icon" type="image/svg+xml" href="logo-icon.svg">
    <link rel="stylesheet" href="_shared.css">
</head>
<body>
"""

SHARED_FOOT = """
    <script src="_nav-footer.js"></script>
</body>
</html>"""

NAV_PLACEHOLDER = ""  # injected by JS

FOOTER_PLACEHOLDER = ""  # injected by JS


def feature_card(icon_path, title, desc):
    return f"""
        <div class="feature-card">
            <div class="fc-icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"
                     stroke-linecap="round" stroke-linejoin="round" style="width:24px;height:24px;color:var(--gold2)">
                    {icon_path}
                </svg>
            </div>
            <h3>{title}</h3>
            <p>{desc}</p>
        </div>"""


def step(num, title, desc):
    return f"""
        <div class="step">
            <div class="step-num">{num}</div>
            <div class="step-body"><h4>{title}</h4><p>{desc}</p></div>
        </div>"""


def pricing(name, price, suffix, features, popular=False):
    popular_class = " popular" if popular else ""
    feat_items = "".join(f"<li>{f}</li>" for f in features)
    return f"""
        <div class="pricing-card{popular_class}">
            <h3>{name}</h3>
            <div class="price">{price}<span>{suffix}</span></div>
            <ul>{feat_items}</ul>
            <a href="contact.html" class="btn">Get Started <span class="arr">→</span></a>
        </div>"""


def cta_strip(headline, sub):
    return f"""
    <div class="cta-strip">
        <h2>{headline}</h2>
        <p>{sub}</p>
        <a href="contact.html" class="btn">Start a Project <span class="arr">→</span></a>
    </div>"""


def page_hero(tag, title, lead, breadcrumb_label, image_filename=None):
    if image_filename:
        return f"""
<div class="page-hero">
    <div class="gb gb1"></div><div class="gb gb2"></div>
    <div class="page-hero-inner has-image">
        <div class="page-hero-text">
            <div class="breadcrumb">
                <a href="LANDING.HTML">Home</a>
                <span>/</span>
                <span>{breadcrumb_label}</span>
            </div>
            <div class="page-hero-tag">{tag}</div>
            <h1 class="page-title">{title.replace(chr(10), '<br>')}</h1>
            <p class="lead">{lead}</p>
            <a href="contact.html" class="btn">Get a Free Quote <span class="arr">→</span></a>
        </div>
        <div class="page-hero-image">
            <img src="{image_filename}" alt="{breadcrumb_label} Showcase" class="hero-showcase-img">
        </div>
    </div>
</div>"""
    else:
        return f"""
<div class="page-hero">
    <div class="gb gb1"></div><div class="gb gb2"></div>
    <div class="page-hero-inner">
        <div class="breadcrumb">
            <a href="LANDING.HTML">Home</a>
            <span>/</span>
            <span>{breadcrumb_label}</span>
        </div>
        <div class="page-hero-tag">{tag}</div>
        <h1 class="page-title">{title.replace(chr(10), '<br>')}</h1>
        <p class="lead">{lead}</p>
        <a href="contact.html" class="btn">Get a Free Quote <span class="arr">→</span></a>
    </div>
</div>"""


# ─────────────────────────────────────────────
# PAGE DEFINITIONS
# ─────────────────────────────────────────────

PAGES = {}

# ── Website Design ─────────────────────────────
PAGES["website-design.html"] = {
    "title": "Website Design",
    "meta_desc": "Premium website design services by Webvorn — pixel-perfect, mobile-first, and conversion-focused.",
    "body": (
        page_hero(
            "Web Design", "Stunning Websites\nThat Convert",
            "We craft visually spectacular, fast-loading websites that captivate your audience and turn visitors into loyal customers. Every pixel is intentional.",
            "Website Design", "img-web-design.webp"
        )
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="eyebrow red">What We Offer</div>
    <h2 class="sh">Design That Drives Results</h2>
    <div class="features-grid">"""
        + feature_card('<rect x="2" y="3" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/>', "Responsive Design", "Flawlessly adapts to every screen — mobile, tablet, and desktop.")
        + feature_card('<path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/>', "UI/UX Strategy", "User journeys designed to guide visitors to action with minimal friction.")
        + feature_card('<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>', "Performance First", "Pages optimised for Core Web Vitals with sub-2s load times.")
        + feature_card('<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>', "SEO Ready", "Semantic HTML, meta tags, and structured data baked in from day one.")
        + feature_card('<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"/>', "CMS Integration", "Easy-to-manage content with WordPress, Webflow, or custom CMS.")
        + feature_card('<circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/>', "Brand Consistency", "Colours, typography, and tone aligned perfectly with your brand.")
        + """
    </div>

    <div class="eyebrow red" style="margin-top:4rem">Our Process</div>
    <h2 class="sh">How We Work</h2>
    <div class="process-steps">"""
        + step(1, "Discovery & Brief", "We deep-dive into your brand, audience, and goals to build a clear creative direction.")
        + step(2, "Wireframes & Prototypes", "Low-fi wireframes evolve into clickable prototypes — no surprises at handoff.")
        + step(3, "Visual Design", "High-fidelity designs crafted in Figma with your feedback at every stage.")
        + step(4, "Development", "Pixel-perfect HTML/CSS/JS or CMS integration with clean, scalable code.")
        + step(5, "QA & Launch", "Cross-browser testing, performance audit, and a smooth launch day.")
        + """
    </div>

    <div class="eyebrow red" style="margin-top:4rem">Pricing</div>
    <h2 class="sh">Transparent Packages</h2>
    <div class="pricing-cards">"""
        + pricing("Starter", "₹9,999", "/one-time", ["Up to 5 pages", "Mobile responsive", "Basic SEO setup", "Contact form", "2 revision rounds"])
        + pricing("Business", "₹29,999", "/one-time", ["Up to 12 pages", "Custom UI design", "CMS integration", "Advanced SEO", "4 revision rounds", "Analytics setup"], popular=True)
        + pricing("Enterprise", "₹59,999+", "/project", ["Unlimited pages", "Full brand kit", "Custom animations", "E-commerce ready", "Priority support", "Monthly care plan"])
        + """
    </div>"""
        + cta_strip("Ready to Launch Your Dream Website?", "Get a free consultation and discover how Webvorn can transform your online presence.")
        + """
  </div>
</section>"""
    )
}

# ── Website Development ─────────────────────────────
PAGES["website-development.html"] = {
    "title": "Website Development",
    "meta_desc": "Expert website development by Webvorn — fast, scalable, and secure web applications.",
    "body": (
        page_hero("Web Development", "Code That Powers\nYour Business", "From simple landing pages to complex web applications, we build high-performance, secure, and scalable websites that are built to last.", "Website Development", "img-web-design.webp")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="eyebrow red">What We Build</div>
    <h2 class="sh">Full-Stack Web Solutions</h2>
    <div class="features-grid">"""
        + feature_card('<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>', "Custom Development", "Bespoke solutions built with React, Next.js, Node.js or any stack you need.")
        + feature_card('<path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/>', "CMS Development", "WordPress, Strapi, or headless CMS builds for effortless content management.")
        + feature_card('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>', "Secure & Scalable", "Industry-standard security practices, HTTPS, and cloud-ready architecture.")
        + feature_card('<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>', "API Integration", "REST & GraphQL APIs, payment gateways, CRMs, and third-party services.")
        + feature_card('<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>', "Speed Optimised", "Lazy loading, image optimisation, CDN — your site loads in under 2 seconds.")
        + feature_card('<path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/>', "DevOps Ready", "CI/CD pipelines, Docker containers, and automated deployments on AWS or GCP.")
        + """
    </div>
    <div class="eyebrow red" style="margin-top:4rem">Tech Stack</div>
    <h2 class="sh">Technologies We Love</h2>
    <div class="features-grid">"""
        + feature_card('<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>', "Frontend", "React · Next.js · Vue · TypeScript · Tailwind CSS")
        + feature_card('<path d="M5 12h14M12 5l7 7-7 7"/>', "Backend", "Node.js · Express · Python · Django · FastAPI · PHP")
        + feature_card('<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/>', "Database", "MongoDB · PostgreSQL · MySQL · Firebase · Redis")
        + feature_card('<rect x="2" y="2" width="20" height="8" rx="2" ry="2"/><rect x="2" y="14" width="20" height="8" rx="2" ry="2"/><line x1="6" y1="6" x2="6.01" y2="6"/><line x1="6" y1="18" x2="6.01" y2="18"/>', "Cloud", "AWS · GCP · Vercel · Netlify · DigitalOcean · Cloudflare")
        + """
    </div>
    <div class="process-steps" style="margin-top:3rem">"""
        + step(1, "Requirements Analysis", "We map out every feature, API, and user flow before a single line is written.")
        + step(2, "Architecture Design", "System design, database schema, and tech stack selection.")
        + step(3, "Agile Development", "2-week sprints with regular demos so you're always in the loop.")
        + step(4, "Testing & QA", "Unit tests, integration tests, load testing, and security audits.")
        + step(5, "Deployment & Monitoring", "Zero-downtime deployments with real-time error monitoring.")
        + """
    </div>
    <div class="pricing-cards" style="margin-top:3rem">"""
        + pricing("Landing Page", "₹14,999", "/one-time", ["Single page", "React or HTML/CSS", "Animations", "Form integration", "Deployed & live"])
        + pricing("Web App", "₹49,999", "/project", ["Full-stack application", "Auth & user accounts", "Database design", "REST API", "Admin panel", "2 months support"], popular=True)
        + pricing("Enterprise", "₹1,20,000+", "/project", ["Microservices architecture", "Multi-tenant support", "DevOps & CI/CD", "99.9% SLA", "Dedicated support"])
        + """
    </div>"""
        + cta_strip("Let's Build Something Remarkable", "Tell us your vision — we'll turn it into a world-class digital product.")
        + """
  </div>
</section>"""
    )
}

# ── Software Development ─────────────────────────────
PAGES["software-development.html"] = {
    "title": "Software Development",
    "meta_desc": "Custom software development services by Webvorn — desktop, web, and SaaS applications.",
    "body": (
        page_hero("Software Dev", "Custom Software,\nBuilt to Scale", "We design and build bespoke software solutions — from SaaS platforms to internal tools — tailored precisely to your business processes and growth goals.", "Software Development", "img-software-dev.webp")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="features-grid">"""
        + feature_card('<rect x="2" y="3" width="20" height="14" rx="2"/><line x1="2" y1="10" x2="22" y2="10"/>', "SaaS Applications", "Multi-tenant platforms with subscription billing, analytics, and onboarding flows.")
        + feature_card('<path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/>', "Internal Tools", "CRMs, ERPs, inventory systems, and dashboards for your team's workflows.")
        + feature_card('<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><line x1="12" y1="17" x2="12.01" y2="17"/>', "AI Integration", "Embed machine learning, NLP, and automation into your existing software.")
        + feature_card('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>', "Security Focused", "OWASP compliance, data encryption, and penetration testing included.")
        + feature_card('<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>', "Multi-User Systems", "Role-based access control, audit logs, and team collaboration features.")
        + feature_card('<line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/>', "Analytics & Reporting", "Real-time dashboards, automated reports, and data export capabilities.")
        + """
    </div>
    <div class="process-steps" style="margin-top:3rem">"""
        + step(1, "Discovery Workshop", "We map your business processes and identify the exact software requirements.")
        + step(2, "Prototype & Validate", "Click-through prototypes shared with stakeholders before development begins.")
        + step(3, "Iterative Build", "Agile sprints with weekly demos and continuous integration.")
        + step(4, "UAT & Launch", "User acceptance testing with your team, followed by a phased rollout.")
        + step(5, "Ongoing Support", "Dedicated support, feature updates, and performance monitoring post-launch.")
        + """
    </div>"""
        + cta_strip("Got a Software Idea?", "Book a free discovery call and let's scope out your custom solution.")
        + """
  </div>
</section>"""
    )
}

# ── E-commerce Development ─────────────────────────────
PAGES["ecommerce-development.html"] = {
    "title": "E-commerce Development",
    "meta_desc": "High-converting e-commerce stores built by Webvorn — Razorpay, Stripe, WooCommerce, Shopify.",
    "body": (
        page_hero("E-Commerce", "Online Stores That\nSell Round the Clock", "We build blazing-fast e-commerce platforms with beautiful product pages, seamless checkout, and powerful back-office tools to grow your revenue.", "E-commerce Development", "img-ecommerce.webp")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="features-grid">"""
        + feature_card('<path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/>', "Custom Storefronts", "Pixel-perfect product pages, collections, and search — fully custom.")
        + feature_card('<rect x="1" y="4" width="22" height="16" rx="2" ry="2"/><line x1="1" y1="10" x2="23" y2="10"/>', "Payment Integration", "Razorpay, Stripe, PayPal, UPI, and Net Banking — all payment methods covered.")
        + feature_card('<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>', "Inventory Management", "Real-time stock tracking, low-stock alerts, and multi-warehouse support.")
        + feature_card('<polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/>', "Conversion Optimised", "A/B tested checkout flows, cart recovery, and upsell modules.")
        + feature_card('<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>', "Analytics Dashboard", "Sales reports, customer insights, and marketing attribution in one place.")
        + feature_card('<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>', "Multi-currency & GST", "Automatic tax calculation, GST invoices, and multi-currency support.")
        + """
    </div>
    <div class="pricing-cards" style="margin-top:3rem">"""
        + pricing("Starter Store", "₹34,999", "/one-time", ["Up to 100 products", "Razorpay / Stripe", "Order management", "Mobile optimised", "3 months support"])
        + pricing("Growth Store", "₹74,999", "/one-time", ["Unlimited products", "Multi-payment gateway", "Inventory system", "Discount & coupons", "Reviews & ratings", "SEO optimised"], popular=True)
        + pricing("Enterprise", "₹1,50,000+", "/project", ["Custom ERP integration", "Multi-vendor support", "Loyalty programme", "Advanced analytics", "Dedicated account manager"])
        + """
    </div>"""
        + cta_strip("Ready to Open Your Online Store?", "Let's build an e-commerce experience your customers will love.")
        + """
  </div>
</section>"""
    )
}

# ── Healthcare Portal ─────────────────────────────
PAGES["healthcare-portal.html"] = {
    "title": "Health Care Portal",
    "meta_desc": "Secure healthcare portal development by Webvorn — patient management, telemedicine, and EHR systems.",
    "body": (
        page_hero("Healthcare IT", "Digital Health Solutions\nThat Save Lives", "We build HIPAA-aware patient portals, appointment systems, telemedicine platforms, and health record management systems for clinics, hospitals, and health-tech startups.", "Health Care Portal", "img-healthcare.webp")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="features-grid">"""
        + feature_card('<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>', "Patient Portals", "Secure login, health history, lab results, prescriptions, and appointment booking.")
        + feature_card('<path d="M15 10l-4 4l6 6l4-16l-18 7l4 2l2 6"/>', "Telemedicine", "Video consultations, e-prescriptions, and secure doctor-patient messaging.")
        + feature_card('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/>', "EHR / EMR System", "Electronic health records with FHIR-compatible data exchange.")
        + feature_card('<rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>', "Appointment Scheduling", "Smart calendar, automated reminders, and waitlist management.")
        + feature_card('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>', "HIPAA-Aware Security", "End-to-end encryption, audit trails, and role-based access control.")
        + feature_card('<line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/>', "Billing & Insurance", "Insurance verification, digital billing, and GST-compliant invoicing.")
        + """
    </div>"""
        + cta_strip("Transform Your Healthcare Practice", "Let's build a digital health solution that improves patient outcomes and reduces admin overhead.")
        + """
  </div>
</section>"""
    )
}

# ── Travel Portal ─────────────────────────────
PAGES["travel-portal.html"] = {
    "title": "Travel Portal",
    "meta_desc": "Custom travel portal development by Webvorn — flight, hotel, package booking systems.",
    "body": (
        page_hero("Travel Tech", "Travel Portals That\nInspire Bookings", "We build full-featured travel booking portals with flight search, hotel aggregation, tour packages, and real-time availability — powering your travel business 24/7.", "Travel Portal", "img-travel.webp")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="features-grid">"""
        + feature_card('<path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/>', "Flight Booking", "GDS / API integration for real-time flight search, booking, and PNR management.")
        + feature_card('<path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>', "Hotel & Resort", "Aggregated hotel inventory with dynamic pricing, room photos, and reviews.")
        + feature_card('<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>', "Tour Packages", "Custom itinerary builder with day-wise breakdowns and instant quotes.")
        + feature_card('<rect x="1" y="4" width="22" height="16" rx="2" ry="2"/><line x1="1" y1="10" x2="23" y2="10"/>', "Payment & Wallet", "Multi-currency payments, promo codes, loyalty points, and partial payments.")
        + feature_card('<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/>', "Agent & B2B Panel", "White-label agent portals with commission tracking and bulk booking.")
        + feature_card('<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.15 13a19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 3 2.18h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L7.09 9a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 21 16z"/>', "24/7 Support Chat", "Embedded live chat and chatbot for booking assistance and itinerary queries.")
        + """
    </div>"""
        + cta_strip("Ready to Launch Your Travel Business?", "Get a custom travel portal that drives bookings and builds brand loyalty.")
        + """
  </div>
</section>"""
    )
}

# ── UI/UX Design ─────────────────────────────
PAGES["uiux-design.html"] = {
    "title": "UI/UX Design",
    "meta_desc": "User-centred UI/UX design services by Webvorn — research-driven, beautiful, and conversion-focused.",
    "body": (
        page_hero("UI/UX Design", "Interfaces People\nActually Love", "We research, prototype, and design digital experiences that are intuitive, beautiful, and proven to convert — from mobile apps to complex enterprise dashboards.", "UI/UX Design", "img-uiux.webp")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="features-grid">"""
        + feature_card('<circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>', "User Research", "Interviews, surveys, and usability tests to understand your users deeply.")
        + feature_card('<rect x="3" y="3" width="18" height="18" rx="2" ry="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="9" y1="21" x2="9" y2="9"/>', "Wireframing", "Low-fidelity wireframes that map out user flows and information architecture.")
        + feature_card('<path d="M12 22C17.5228 22 22 17.5228 22 12C22 6.47715 17.5228 2 12 2"/>', "Interactive Prototypes", "Figma prototypes that let you feel the product before a line of code is written.")
        + feature_card('<path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/>', "Visual Design", "High-fidelity UI with custom components, micro-animations, and brand alignment.")
        + feature_card('<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/>', "Design Systems", "Scalable component libraries in Figma and code for consistent experiences.")
        + feature_card('<polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/>', "Usability Testing", "Validated with real users — so you launch with confidence, not guesswork.")
        + """
    </div>
    <div class="pricing-cards" style="margin-top:3rem">"""
        + pricing("App Audit", "₹7,999", "/one-time", ["Heuristic evaluation", "Accessibility review", "3 page UX report", "Actionable recommendations"])
        + pricing("Design Sprint", "₹24,999", "/project", ["User research", "Information architecture", "Wireframes + prototypes", "Visual design (5 screens)", "Figma handoff"], popular=True)
        + pricing("Full Product Design", "₹64,999+", "/project", ["End-to-end UX process", "Design system", "Unlimited screens", "Dev handoff tokens", "3 months retainer option"])
        + """
    </div>"""
        + cta_strip("Great Products Start With Great Design", "Let's create an experience your users will love — and your competitors will envy.")
        + """
  </div>
</section>"""
    )
}

# ── Logo Design ─────────────────────────────
PAGES["logo-design.html"] = {
    "title": "Logo Design",
    "meta_desc": "Professional logo design by Webvorn — timeless, versatile, and uniquely yours.",
    "body": (
        page_hero("Logo Design", "Logos That Tell\nYour Story", "Your logo is the face of your brand. We craft distinctive, timeless marks that communicate your values instantly and look stunning on every medium.", "Logo Design", "img-graphic-design.webp")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="features-grid">"""
        + feature_card('<circle cx="12" cy="12" r="10"/>', "Wordmarks", "Clean, typographic logos where your brand name is the hero.")
        + feature_card('<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>', "Icon Marks", "Symbol-based logos that work at any size — from favicons to billboards.")
        + feature_card('<path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/>', "Combination Marks", "The best of both — icon and wordmark together for versatile use.")
        + feature_card('<path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/>', "Custom Typography", "Bespoke letterforms that make your name instantly recognisable.")
        + feature_card('<rect x="3" y="3" width="18" height="18" rx="2" ry="2"/>', "All File Formats", "SVG, PNG, PDF, AI — every format you need for print and digital use.")
        + feature_card('<path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>', "Brand Guidelines", "Mini style guide covering colours, typography, and logo usage rules.")
        + """
    </div>
    <div class="pricing-cards" style="margin-top:3rem">"""
        + pricing("Essential", "₹3,999", "/one-time", ["3 initial concepts", "2 revision rounds", "Final in SVG + PNG", "Colour & B&W versions"])
        + pricing("Professional", "₹8,999", "/one-time", ["5 initial concepts", "5 revision rounds", "All file formats", "1-page brand guide", "Social media kit"], popular=True)
        + pricing("Brand Package", "₹18,999", "/project", ["Logo + full identity", "Stationery design", "Social templates", "Unlimited revisions", "Trademark-ready files"])
        + """
    </div>"""
        + cta_strip("Your Brand Deserves an Iconic Logo", "Book a free brief call and let's start designing your visual identity.")
        + """
  </div>
</section>"""
    )
}

# ── Brochure Design ─────────────────────────────
PAGES["brochure-design.html"] = {
    "title": "Brochure Design",
    "meta_desc": "High-impact brochure design by Webvorn — tri-fold, bi-fold, digital, and print-ready.",
    "body": (
        page_hero("Brochure Design", "Brochures That Sell\nFor You", "From sleek tri-folds to immersive digital flipbooks, we design brochures that leave a lasting impression and communicate your value proposition with clarity and style.", "Brochure Design", "img-graphic-design.webp")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="features-grid">"""
        + feature_card('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>', "Print Brochures", "CMYK-ready tri-fold, bi-fold, z-fold — print-perfect with bleed and crop marks.")
        + feature_card('<rect x="2" y="3" width="20" height="14" rx="2"/>', "Digital Brochures", "Interactive PDF or HTML flipbooks for email campaigns and website embed.")
        + feature_card('<path d="M12 22C17.5228 22 22 17.5228 22 12C22 6.47715 17.5228 2 12 2"/>', "Product Catalogues", "Multi-page product catalogues with structured layouts and clear hierarchy.")
        + feature_card('<path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/>', "Brand Aligned", "Every element follows your brand guidelines — colours, fonts, and tone.")
        + feature_card('<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>', "Copywriting Support", "Optional professional copywriting to sharpen your messaging.")
        + feature_card('<circle cx="12" cy="12" r="10"/>', "Fast Turnaround", "Initial concepts in 48 hours. Finalised designs in 5–7 business days.")
        + """
    </div>"""
        + cta_strip("Make Your Brand Unmissable", "Get a brochure that opens doors and closes deals.")
        + """
  </div>
</section>"""
    )
}

# ── Business Card Design ─────────────────────────────
PAGES["business-card-design.html"] = {
    "title": "Business Card Design",
    "meta_desc": "Premium business card design by Webvorn — standard, luxury, NFC, and digital cards.",
    "body": (
        page_hero("Business Cards", "First Impressions\nThat Last", "A great business card is a mini billboard for your brand. We design stunning cards — from standard print to luxury finishes and modern digital/NFC cards.", "Business Card Design", "img-graphic-design.webp")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="features-grid">"""
        + feature_card('<rect x="2" y="7" width="20" height="14" rx="2" ry="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>', "Standard Cards", "Clean, professional designs — print-ready at 300 DPI with bleed marks.")
        + feature_card('<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>', "Luxury Finishes", "Spot UV, foil stamping, embossing, and die-cut designs for premium brands.")
        + feature_card('<circle cx="12" cy="12" r="10"/>', "Digital vCards", "QR-code linked digital cards with your contact info, social links, and portfolio.")
        + feature_card('<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/>', "Double-Sided Design", "Front and back layouts that maximise information and visual impact.")
        + feature_card('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>', "Brand Consistent", "Matched perfectly to your existing logo, colours, and brand guidelines.")
        + feature_card('<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/>', "Print Files Included", "PDF, AI, and PNG files ready to send to any printer worldwide.")
        + """
    </div>"""
        + cta_strip("Leave a Card They'll Keep", "Let's design a card that makes people say 'wow'.")
        + """
  </div>
</section>"""
    )
}

# ── Presentation Design ─────────────────────────────
PAGES["presentation-design.html"] = {
    "title": "Presentation Design",
    "meta_desc": "Stunning presentation design by Webvorn — PowerPoint, Google Slides, and pitch decks.",
    "body": (
        page_hero("Presentations", "Slides That Win\nRooms and Deals", "Investor pitch decks, sales presentations, or keynote talks — we design visually compelling, narrative-driven presentations that make your message impossible to ignore.", "Presentation Design", "img-graphic-design.webp")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="features-grid">"""
        + feature_card('<rect x="2" y="3" width="20" height="14" rx="2"/><line x1="2" y1="10" x2="22" y2="10"/>', "Pitch Decks", "Investor-ready decks that tell your story, showcase traction, and close rounds.")
        + feature_card('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>', "Sales Decks", "Persuasive sales presentations with clear value propositions and social proof.")
        + feature_card('<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/>', "Keynote / Conference", "Large-format slides with bold visuals, data charts, and speaker notes.")
        + feature_card('<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>', "PowerPoint & Google Slides", "Delivered in your preferred format — fully editable and branded.")
        + feature_card('<line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/>', "Infographics & Charts", "Complex data visualised into clear, beautiful charts and infographics.")
        + feature_card('<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>', "48-Hour Turnaround", "Rush delivery available for urgent pitches and conference deadlines.")
        + """
    </div>"""
        + cta_strip("Your Next Presentation Should Be Unforgettable", "Let's craft a deck that earns the deal, the investment, or the standing ovation.")
        + """
  </div>
</section>"""
    )
}

# ── Brand Identity ─────────────────────────────
PAGES["brand-identity.html"] = {
    "title": "Brand Identity",
    "meta_desc": "Complete brand identity design by Webvorn — logo, colours, typography, and brand guidelines.",
    "body": (
        page_hero("Brand Identity", "Brands That People\nRemember", "We build complete visual identities from scratch — logo, colour system, typography, voice, and guidelines — so every touchpoint of your brand feels cohesive and premium.", "Brand Identity", "img-brand-identity.webp")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="features-grid">"""
        + feature_card('<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>', "Logo System", "Primary logo, secondary marks, icons, and favicon — every variation covered.")
        + feature_card('<circle cx="12" cy="12" r="10"/>', "Colour Palette", "Primary, secondary, and neutral colours with hex, RGB, CMYK, and Pantone codes.")
        + feature_card('<path d="M4 7l12 0M4 12l8 0M4 17l12 0"/>', "Typography System", "Display, body, and UI typefaces with scale, weight, and usage guidelines.")
        + feature_card('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>', "Brand Guidelines", "A comprehensive brand bible covering every rule and every application.")
        + feature_card('<rect x="2" y="3" width="20" height="14" rx="2"/>', "Digital & Print Assets", "Social banners, email headers, letterheads, business cards, and more.")
        + feature_card('<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>', "Brand Strategy", "Positioning, tone of voice, and competitive differentiation frameworks.")
        + """
    </div>
    <div class="pricing-cards" style="margin-top:3rem">"""
        + pricing("Brand Starter", "₹14,999", "/project", ["Logo design", "Colour palette", "Font selection", "Basic brand guide PDF"])
        + pricing("Brand Standard", "₹32,999", "/project", ["Full logo system", "Colour + typography", "Comprehensive guidelines", "Stationery design", "Social kit"], popular=True)
        + pricing("Brand Premium", "₹65,000+", "/project", ["Everything in Standard", "Brand strategy workshop", "Motion identity", "Packaging design", "Quarterly brand audit"])
        + """
    </div>"""
        + cta_strip("Build a Brand That Commands Premium", "Great brands aren't born — they're built. Let's build yours.")
        + """
  </div>
</section>"""
    )
}

# ── LEGAL PAGES ─────────────────────────────

PAGES["privacy-policy.html"] = {
    "title": "Privacy Policy",
    "meta_desc": "Webvorn's Privacy Policy — how we collect, use, and protect your data.",
    "body": (
        page_hero("Legal", "Privacy Policy", "Last updated: July 2026. How Webvorn collects, uses, and protects your personal information.", "Privacy Policy")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="legal-content">
      <h2>1. Information We Collect</h2>
      <p>We collect information you provide directly — name, email address, phone number, and project details — when you fill out our contact form, subscribe to our newsletter, or request a quote.</p>
      <p>We also collect usage data automatically, including your IP address, browser type, pages visited, and time spent on site, to improve our website and services.</p>

      <h2>2. How We Use Your Information</h2>
      <ul>
        <li>To respond to enquiries and deliver project proposals</li>
        <li>To send newsletters and updates (with your consent)</li>
        <li>To improve our website through analytics</li>
        <li>To comply with legal obligations</li>
      </ul>

      <h2>3. Data Sharing</h2>
      <p>We do not sell, trade, or rent your personal information to third parties. We may share data with trusted service providers (e.g., email platforms, cloud hosting) who assist our operations under strict confidentiality agreements.</p>

      <h2>4. Cookies</h2>
      <p>Our website uses cookies to enhance your experience. Essential cookies are required for the site to function. Analytics cookies (e.g., Google Analytics) are used with your consent to understand traffic patterns.</p>

      <h2>5. Data Retention</h2>
      <p>We retain your personal data only as long as necessary for the purposes outlined in this policy, or as required by applicable law — typically 3 years for business enquiries.</p>

      <h2>6. Your Rights</h2>
      <ul>
        <li>Access a copy of your personal data</li>
        <li>Request correction of inaccurate data</li>
        <li>Request deletion ("right to be forgotten")</li>
        <li>Withdraw consent for marketing communications</li>
        <li>Lodge a complaint with a supervisory authority</li>
      </ul>

      <h2>7. Security</h2>
      <p>We implement industry-standard security measures — SSL encryption, access controls, and regular audits — to protect your data from unauthorised access, disclosure, or loss.</p>

      <h2>8. Third-Party Links</h2>
      <p>Our website may contain links to third-party sites. We are not responsible for the privacy practices of those sites and encourage you to review their policies.</p>

      <h2>9. Changes to This Policy</h2>
      <p>We may update this Privacy Policy from time to time. We will notify you of significant changes by posting a notice on our website or sending an email.</p>

      <h2>10. Contact Us</h2>
      <p>For any privacy-related questions, please contact us at <a href="mailto:privacy@webvorn.com" style="color:var(--gold2)">privacy@webvorn.com</a> or through our <a href="contact.html" style="color:var(--gold2)">contact form</a>.</p>
    </div>
  </div>
</section>"""
    )
}

PAGES["terms-of-service.html"] = {
    "title": "Terms of Service",
    "meta_desc": "Webvorn Terms of Service — the rules governing your use of our services.",
    "body": (
        page_hero("Legal", "Terms of Service", "Last updated: July 2026. By engaging Webvorn, you agree to these terms.", "Terms of Service")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="legal-content">
      <h2>1. Services</h2>
      <p>Webvorn provides web design, web development, mobile app development, graphic design, digital marketing, and related digital services as agreed in individual project proposals or service agreements.</p>

      <h2>2. Project Engagement</h2>
      <p>All projects begin with a signed proposal and an advance payment (typically 50% of the quoted price). Work commences only after receipt of the advance. The remaining balance is due prior to final delivery.</p>

      <h2>3. Client Responsibilities</h2>
      <ul>
        <li>Provide timely feedback within the agreed revision schedule</li>
        <li>Supply all required content (text, images, credentials) as per the project timeline</li>
        <li>Ensure you have rights to all materials provided to Webvorn</li>
        <li>Designate a single point of contact for the project</li>
      </ul>

      <h2>4. Revisions</h2>
      <p>Each package includes a defined number of revision rounds. Additional revisions beyond the agreed scope will be quoted and billed separately at ₹999 per hour.</p>

      <h2>5. Intellectual Property</h2>
      <p>Upon full payment, the client receives full ownership of all final deliverables. Webvorn retains the right to display the work in its portfolio unless a non-disclosure agreement is signed.</p>

      <h2>6. Confidentiality</h2>
      <p>Both parties agree to keep confidential any proprietary information shared during the project. This obligation survives the termination of any agreement.</p>

      <h2>7. Cancellation &amp; Refunds</h2>
      <p>If a client cancels a project after work has commenced, the advance payment is non-refundable. If Webvorn fails to deliver the agreed scope, a prorated refund will be issued for work not completed.</p>

      <h2>8. Limitation of Liability</h2>
      <p>Webvorn's total liability for any claim arising from a project shall not exceed the total fees paid for that project. We are not liable for indirect, incidental, or consequential damages.</p>

      <h2>9. Governing Law</h2>
      <p>These terms are governed by the laws of India. Any disputes shall be resolved under the jurisdiction of courts in India.</p>

      <h2>10. Contact</h2>
      <p>For questions about these terms, contact us at <a href="mailto:legal@webvorn.com" style="color:var(--gold2)">legal@webvorn.com</a>.</p>
    </div>
  </div>
</section>"""
    )
}

PAGES["faq.html"] = {
    "title": "Frequently Asked Questions",
    "meta_desc": "Frequently Asked Questions (FAQ) about Webvorn's services, pricing, timelines, and design process.",
    "body": """
<style>
/* ── FAQ PAGE CUSTOM STYLES ── */
@keyframes faqFloat { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-16px)} }
@keyframes faqPulse { 0%,100%{opacity:.45;transform:scale(1)} 50%{opacity:.8;transform:scale(1.08)} }
@keyframes faqOrbit { 0%{transform:rotate(0deg)} 100%{transform:rotate(360deg)} }
@keyframes particleDrift { 0%{transform:translateY(0) translateX(0);opacity:0} 10%{opacity:1} 90%{opacity:1} 100%{transform:translateY(-100vh) translateX(30px);opacity:0} }

.faq-page-bg {
    position: fixed; inset:0; z-index:0; overflow:hidden; pointer-events:none;
}
.faq-particle {
    position:absolute; width:3px; height:3px; border-radius:50%;
    background:var(--teal); opacity:0;
    animation: particleDrift linear infinite;
}
.faq-particle:nth-child(odd) { background:var(--gold2); width:2px; height:2px; }
.faq-particle:nth-child(1){left:8%;bottom:-10px;animation-duration:12s;animation-delay:0s}
.faq-particle:nth-child(2){left:22%;bottom:-10px;animation-duration:16s;animation-delay:2s}
.faq-particle:nth-child(3){left:38%;bottom:-10px;animation-duration:10s;animation-delay:4s}
.faq-particle:nth-child(4){left:55%;bottom:-10px;animation-duration:14s;animation-delay:1s}
.faq-particle:nth-child(5){left:70%;bottom:-10px;animation-duration:11s;animation-delay:3s}
.faq-particle:nth-child(6){left:85%;bottom:-10px;animation-duration:15s;animation-delay:5s}
.faq-particle:nth-child(7){left:15%;bottom:-10px;animation-duration:18s;animation-delay:6s}
.faq-particle:nth-child(8){left:92%;bottom:-10px;animation-duration:13s;animation-delay:0.5s}

.faq-hero {
    padding: 120px 0 80px; position:relative; z-index:1; overflow:hidden;
}
.faq-hero::before {
    content:''; position:absolute; top:-120px; right:-120px; width:500px; height:500px;
    background:radial-gradient(circle,rgba(0,201,167,.12) 0%,transparent 70%);
    border-radius:50%; pointer-events:none; animation:faqPulse 6s ease-in-out infinite;
}
.faq-hero::after {
    content:''; position:absolute; bottom:-80px; left:-80px; width:400px; height:400px;
    background:radial-gradient(circle,rgba(248, 103, 7,.1) 0%,transparent 70%);
    border-radius:50%; pointer-events:none; animation:faqPulse 8s ease-in-out infinite 2s;
}
.faq-hero-grid {
    max-width:1200px; margin:0 auto; padding:0 24px;
    display:grid; grid-template-columns:1fr 1fr; gap:60px; align-items:center;
}
.faq-hero-text { position:relative; z-index:2; }
.faq-hero-tag {
    display:inline-flex; align-items:center; gap:8px;
    padding:6px 16px; border-radius:999px;
    background:rgba(0,201,167,.1); border:1px solid rgba(0,201,167,.25);
    font-size:12px; font-weight:700; text-transform:uppercase; letter-spacing:2px;
    color:var(--teal); margin-bottom:20px;
}
.faq-hero-tag::before {
    content:''; width:7px; height:7px; border-radius:50%;
    background:var(--teal); animation:faqPulse 2s infinite;
}
.faq-hero-text h1 {
    font-size:clamp(2.2rem,5vw,3.6rem); font-weight:900; line-height:1.1;
    margin-bottom:20px; color:var(--white);
}
.faq-hero-text h1 span { color:var(--teal); }
.faq-hero-text p {
    font-size:16px; line-height:1.8; color:var(--gray-light); max-width:480px; margin-bottom:28px;
}
.faq-hero-stats {
    display:flex; gap:32px; margin-top:12px;
}
.faq-stat {
    text-align:center; padding:16px 20px; border-radius:14px;
    background:var(--bg-glass); border:1px solid var(--border-glass);
    backdrop-filter:blur(10px); min-width:100px;
    transition: transform .3s, box-shadow .3s;
}
.faq-stat:hover { transform:translateY(-5px); box-shadow:0 12px 30px rgba(0,201,167,.15); }
.faq-stat-num {
    font-size:28px; font-weight:900; color:var(--teal); display:block; line-height:1.2;
}
.faq-stat-label {
    font-size:11px; text-transform:uppercase; letter-spacing:1.5px; color:var(--gray-light);
    margin-top:4px; display:block;
}

.faq-img-frame {
    position:relative; display:flex; justify-content:center; align-items:center; z-index:2;
}
.faq-img-card {
    position:relative; width:420px; height:480px; border-radius:24px; overflow:hidden;
    border:2px solid rgba(0,201,167,.25);
    box-shadow: 0 25px 60px rgba(0,0,0,.5), 0 0 40px rgba(0,201,167,.12);
    transition: transform .5s cubic-bezier(.4,0,.2,1), box-shadow .5s;
    animation: faqFloat 6s ease-in-out infinite;
}
.faq-img-card:hover {
    transform:translateY(-10px) scale(1.02);
    box-shadow: 0 35px 70px rgba(0,0,0,.6), 0 0 60px rgba(0,201,167,.2);
}
.faq-img-card img {
    width:100%; height:100%; object-fit:cover; display:block;
    transition: transform .6s;
}
.faq-img-card:hover img { transform:scale(1.06); }
.faq-img-card::after {
    content:''; position:absolute; inset:0;
    background:linear-gradient(180deg, transparent 50%, rgba(10,10,22,.7) 100%);
    pointer-events:none;
}
.faq-img-badge {
    position:absolute; bottom:20px; left:20px; z-index:3;
    padding:10px 18px; border-radius:12px;
    background:rgba(10,10,22,.75); border:1px solid var(--border-glass);
    backdrop-filter:blur(14px); -webkit-backdrop-filter:blur(14px);
    display:flex; align-items:center; gap:10px;
}
.faq-img-badge-dot {
    width:9px; height:9px; border-radius:50%; background:var(--teal);
    animation:faqPulse 2s infinite;
}
.faq-img-badge span {
    font-size:12px; font-weight:700; color:var(--white); letter-spacing:1px; text-transform:uppercase;
}

.faq-orbit {
    position:absolute; border-radius:50%; border:1px dashed rgba(0,201,167,.15);
    pointer-events:none; animation:faqOrbit 30s linear infinite;
}
.faq-orbit-1 { width:520px; height:520px; top:50%; left:50%; transform:translate(-50%,-50%); }
.faq-orbit-2 { width:580px; height:580px; top:50%; left:50%; transform:translate(-50%,-50%); animation-duration:45s; animation-direction:reverse; border-color:rgba(248, 103, 7,.1); }
.faq-orbit-dot {
    position:absolute; width:8px; height:8px; border-radius:50%;
    background:var(--teal); box-shadow:0 0 12px var(--teal);
}
.faq-orbit-1 .faq-orbit-dot { top:0; left:50%; transform:translate(-50%,-50%); }
.faq-orbit-2 .faq-orbit-dot { bottom:0; right:10%; background:var(--gold2); box-shadow:0 0 12px var(--gold2); }

.faq-section-head {
    text-align:center; padding:80px 24px 40px; position:relative; z-index:1;
}
.faq-section-head .eyebrow {
    display:inline-block; padding:6px 18px; border-radius:999px;
    background:rgba(248, 103, 7,.1); border:1px solid rgba(248, 103, 7,.2);
    font-size:12px; font-weight:700; text-transform:uppercase; letter-spacing:2px;
    color:var(--gold2); margin-bottom:16px;
}
.faq-section-head h2 {
    font-size:clamp(1.8rem,4vw,2.8rem); font-weight:900; color:var(--white); line-height:1.15;
}
.faq-section-head h2 span { color:var(--teal); }
.faq-section-head p {
    max-width:560px; margin:16px auto 0; font-size:15px; color:var(--gray-light); line-height:1.8;
}

.faq-page-grid {
    max-width:900px; margin:0 auto; padding:0 24px 100px; position:relative; z-index:1;
}

.faq-reveal { opacity:0; transform:translateY(40px); transition: opacity .7s cubic-bezier(.4,0,.2,1), transform .7s cubic-bezier(.4,0,.2,1); }
.faq-reveal.active { opacity:1; transform:translateY(0); }
.faq-reveal-left { opacity:0; transform:translateX(-50px); transition: opacity .7s ease, transform .7s ease; }
.faq-reveal-left.active { opacity:1; transform:translateX(0); }
.faq-reveal-right { opacity:0; transform:translateX(50px); transition: opacity .7s ease, transform .7s ease; }
.faq-reveal-right.active { opacity:1; transform:translateX(0); }

.faq-page-grid .faq-item {
    transition: all .35s cubic-bezier(.4,0,.2,1), transform .35s;
}
.faq-page-grid .faq-item:hover {
    transform:translateX(6px);
    border-color:rgba(0,201,167,.4);
    box-shadow:0 8px 25px rgba(0,201,167,.08);
}
.faq-page-grid .faq-q { font-size:15.5px; padding:1.2rem 1.5rem; }
.faq-page-grid .faq-a p { padding:0 1.5rem 1.3rem; font-size:14px; }

.faq-cta {
    max-width:900px; margin:0 auto 100px; padding:50px 40px;
    border-radius:24px; text-align:center; position:relative; z-index:1;
    background:linear-gradient(135deg, rgba(248, 103, 7,.1) 0%, rgba(20, 24, 33,.9) 100%);
    border:1px solid rgba(0,201,167,.2);
    overflow:hidden;
}
.faq-cta::before {
    content:''; position:absolute; top:-60px; right:-60px; width:200px; height:200px;
    background:radial-gradient(circle,rgba(0,201,167,.15),transparent 70%);
    border-radius:50%; pointer-events:none;
}
.faq-cta h3 {
    font-size:clamp(1.4rem,3vw,2rem); font-weight:800; color:var(--white); margin-bottom:12px;
}
.faq-cta p { font-size:15px; color:var(--gray-light); margin-bottom:28px; line-height:1.7; }
.faq-cta .btn {
    display:inline-flex; align-items:center; gap:8px;
    padding:14px 32px; border-radius:12px; font-weight:700; font-size:14px;
    color:var(--dark); background:linear-gradient(135deg,var(--teal),#2dd4a8);
    text-decoration:none; transition:all .35s; border:none; cursor:pointer;
}
.faq-cta .btn:hover { transform:translateY(-3px); box-shadow:0 12px 30px rgba(0,201,167,.3); }

@media(max-width:768px){
    .faq-hero-grid { grid-template-columns:1fr; gap:40px; text-align:center; }
    .faq-hero-text p { margin-left:auto; margin-right:auto; }
    .faq-hero-stats { justify-content:center; }
    .faq-img-card { width:320px; height:380px; margin:0 auto; }
    .faq-orbit { display:none; }
    .faq-cta { margin:0 16px 80px; padding:36px 24px; }
}
</style>

<!-- Floating Particles Background -->
<div class="faq-page-bg">
    <div class="faq-particle"></div><div class="faq-particle"></div><div class="faq-particle"></div>
    <div class="faq-particle"></div><div class="faq-particle"></div><div class="faq-particle"></div>
    <div class="faq-particle"></div><div class="faq-particle"></div>
</div>

<!-- ══ HERO ══ -->
<section class="faq-hero">
    <div class="faq-hero-grid">
        <div class="faq-hero-text faq-reveal-left">
            <div class="faq-hero-tag">FAQ &bull; Support Center</div>
            <h1>Got <span>Questions?</span><br>We've Got Answers.</h1>
            <p>Everything you need to know about Webvorn's premium digital services — from project timelines and pricing to ongoing support and technology integrations.</p>
            <div class="faq-hero-stats">
                <div class="faq-stat faq-reveal" style="transition-delay:.2s">
                    <span class="faq-stat-num" data-count="50">0</span>
                    <span class="faq-stat-label">Projects</span>
                </div>
                <div class="faq-stat faq-reveal" style="transition-delay:.35s">
                    <span class="faq-stat-num" data-count="98">0</span>
                    <span class="faq-stat-label">Satisfaction %</span>
                </div>
                <div class="faq-stat faq-reveal" style="transition-delay:.5s">
                    <span class="faq-stat-num" data-count="24">0</span>
                    <span class="faq-stat-label">7 Support</span>
                </div>
            </div>
        </div>
        <div class="faq-img-frame faq-reveal-right">
            <div class="faq-img-card">
                <img src="img-faq.webp" alt="Webvorn developer thinking through FAQ solutions">
                <div class="faq-img-badge">
                    <div class="faq-img-badge-dot"></div>
                    <span>Ask Us Anything</span>
                </div>
            </div>
            <div class="faq-orbit faq-orbit-1"><div class="faq-orbit-dot"></div></div>
            <div class="faq-orbit faq-orbit-2"><div class="faq-orbit-dot"></div></div>
        </div>
    </div>
</section>

<!-- ══ FAQ SECTION ══ -->
<div class="faq-section-head faq-reveal">
    <div class="eyebrow">Frequently Asked Questions</div>
    <h2>Quick Answers to<br><span>Common Questions</span></h2>
    <p>From our design and development process to pricing, timelines, and post-launch support — find everything below.</p>
</div>

<div class="faq-page-grid">
    <div class="faq-list">
      <div class="faq-item open faq-reveal" style="transition-delay:.05s">
        <div class="faq-q" onclick="toggleFaq(this)">What services does Webvorn offer?<span class="faq-toggle">+</span></div>
        <div class="faq-a"><p>We provide full-service digital design and development, including custom website design, web applications, full-stack software development, e-commerce stores, telemedicine portals, travel platforms, UI/UX prototyping, brand identity design, logo design, brochure and presentation design, and technical SEO/growth marketing.</p></div>
      </div>
      <div class="faq-item faq-reveal" style="transition-delay:.1s">
        <div class="faq-q" onclick="toggleFaq(this)">How long does a typical project take?<span class="faq-toggle">+</span></div>
        <div class="faq-a"><p>Project timelines depend on complexity. A premium landing page or brand identity system typically takes 1–2 weeks. A custom web application, software system, or e-commerce portal takes 4–8 weeks. We provide detailed milestones and weekly progress updates for every engagement.</p></div>
      </div>
      <div class="faq-item faq-reveal" style="transition-delay:.15s">
        <div class="faq-q" onclick="toggleFaq(this)">What is your pricing model?<span class="faq-toggle">+</span></div>
        <div class="faq-a"><p>We operate on custom project-based pricing or standard retainer models. Before kicking off, we outline a transparent proposal defining scope and cost. Typically, projects require a 50% advance and 50% upon successful delivery and deployment.</p></div>
      </div>
      <div class="faq-item faq-reveal" style="transition-delay:.2s">
        <div class="faq-q" onclick="toggleFaq(this)">Do you build mobile-responsive and SEO-friendly sites?<span class="faq-toggle">+</span></div>
        <div class="faq-a"><p>Yes. Every website and application we design is mobile-first and fully responsive across all viewports. We build technical SEO best practices into the core code — ensuring high-speed page loads, semantic markup, and optimal structure for search engine indexing.</p></div>
      </div>
      <div class="faq-item faq-reveal" style="transition-delay:.25s">
        <div class="faq-q" onclick="toggleFaq(this)">Do you offer ongoing support and updates?<span class="faq-toggle">+</span></div>
        <div class="faq-a"><p>Absolutely. We offer tailored monthly maintenance and support retainers to handle software updates, security audits, content additions, and feature expansions, keeping your platform secure, fast, and up-to-date.</p></div>
      </div>
      <div class="faq-item faq-reveal" style="transition-delay:.3s">
        <div class="faq-q" onclick="toggleFaq(this)">Can we integrate third-party APIs and payment processors?<span class="faq-toggle">+</span></div>
        <div class="faq-a"><p>Yes, we have deep experience integrating global payment gateways (like Razorpay, Stripe, and PayPal), CRM systems, telemedicine EHRs, hotel/flight booking APIs, email marketing, and custom AI/LLM integrations into user workflows.</p></div>
      </div>
      <div class="faq-item faq-reveal" style="transition-delay:.35s">
        <div class="faq-q" onclick="toggleFaq(this)">What technologies do you work with?<span class="faq-toggle">+</span></div>
        <div class="faq-a"><p>Our core stack includes HTML5, CSS3, JavaScript, React, Next.js, Node.js, Python, and PHP. For databases, we use MongoDB, PostgreSQL, and Firebase. We also work with WordPress, Shopify, and custom CMS solutions depending on project needs.</p></div>
      </div>
      <div class="faq-item faq-reveal" style="transition-delay:.4s">
        <div class="faq-q" onclick="toggleFaq(this)">Where is Webvorn based and when did it start?<span class="faq-toggle">+</span></div>
        <div class="faq-a"><p>Webvorn is a premium digital agency founded in 2025 by Abhishek Kumar. We are based in India and serve clients locally and globally, delivering high-fidelity designs and robust engineering for businesses of all scales.</p></div>
      </div>
    </div>
</div>

<!-- ══ CTA BANNER ══ -->
<div class="faq-cta faq-reveal">
    <h3>Still Have Questions?</h3>
    <p>Our team is ready to help. Reach out for a free consultation and let us guide you through every step of your digital journey.</p>
    <a href="contact.html" class="btn">Let's Talk <span class="arr">→</span></a>
</div>

<script>
function toggleFaq(el) {
    const item = el.parentElement;
    const isOpen = item.classList.contains('open');
    document.querySelectorAll('.faq-item').forEach(i => i.classList.remove('open'));
    if (!isOpen) item.classList.add('open');
}

const faqObserver = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('active'); faqObserver.unobserve(e.target); } });
}, { threshold: 0.15 });
document.querySelectorAll('.faq-reveal, .faq-reveal-left, .faq-reveal-right').forEach(el => faqObserver.observe(el));

function animateCounters() {
    document.querySelectorAll('.faq-stat-num[data-count]').forEach(el => {
        const target = +el.dataset.count;
        let current = 0;
        const step = Math.max(1, Math.ceil(target / 50));
        const interval = setInterval(() => {
            current += step;
            if (current >= target) { current = target; clearInterval(interval); }
            el.textContent = current;
        }, 30);
    });
}
const statsObs = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) { animateCounters(); statsObs.unobserve(e.target); } });
}, { threshold: 0.5 });
document.querySelectorAll('.faq-hero-stats').forEach(el => statsObs.observe(el));

const faqCard = document.querySelector('.faq-img-card');
if (faqCard) {
    faqCard.addEventListener('mousemove', (e) => {
        const rect = faqCard.getBoundingClientRect();
        const x = (e.clientX - rect.left) / rect.width - 0.5;
        const y = (e.clientY - rect.top) / rect.height - 0.5;
        faqCard.style.transform = 'perspective(800px) rotateY(' + (x * 12) + 'deg) rotateX(' + (-y * 12) + 'deg) translateY(-10px)';
    });
    faqCard.addEventListener('mouseleave', () => {
        faqCard.style.transform = '';
    });
}
</script>
"""
}

PAGES["sitemap.html"] = {
    "title": "Sitemap",
    "meta_desc": "Sitemap for Webvorn Digital Agency — all pages and sections.",
    "body": (
        page_hero("Navigation", "Site Map", "A complete directory of every page on the Webvorn website.", "Sitemap")
        + """
<section class="page-content">
  <div class="content-section container">
    <div class="sitemap-grid">
      <div class="sm-section">
        <h3>Main Pages</h3>
        <ul>
          <li><a href="LANDING.HTML">Home</a></li>
          <li><a href="LANDING.HTML#about">About Us</a></li>
          <li><a href="LANDING.HTML#services">Services</a></li>
          <li><a href="LANDING.HTML#whychoose">Why Choose Us</a></li>
          <li><a href="LANDING.HTML#projects">Projects</a></li>
          <li><a href="LANDING.HTML#testimonials">Testimonials</a></li>
          <li><a href="faq.html">FAQ</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div class="sm-section">
        <h3>Web Design &amp; Dev</h3>
        <ul>
          <li><a href="website-design.html">Website Design</a></li>
          <li><a href="website-development.html">Website Development</a></li>
          <li><a href="software-development.html">Software Development</a></li>
          <li><a href="ecommerce-development.html">E-commerce Development</a></li>
          <li><a href="healthcare-portal.html">Healthcare Portal</a></li>
          <li><a href="travel-portal.html">Travel Portal</a></li>
        </ul>
      </div>
      <div class="sm-section">
        <h3>Graphic Design</h3>
        <ul>
          <li><a href="uiux-design.html">UI/UX Design</a></li>
          <li><a href="logo-design.html">Logo Design</a></li>
          <li><a href="brochure-design.html">Brochure Design</a></li>
          <li><a href="business-card-design.html">Business Card Design</a></li>
          <li><a href="presentation-design.html">Presentation Design</a></li>
          <li><a href="brand-identity.html">Brand Identity</a></li>
        </ul>
      </div>
      <div class="sm-section">
        <h3>Case Studies</h3>
        <ul>
          <li><a href="shreeshyam-living.html">Shree Shyam Living</a></li>
          <li><a href="music-streaming-app.html">Music Streaming App</a></li>
          <li><a href="analytics-dashboard.html">Analytics Dashboard</a></li>
          <li><a href="ai-chat-interface.html">AI Chat Interface</a></li>
        </ul>
      </div>
      <div class="sm-section">
        <h3>Legal &amp; More</h3>
        <ul>
          <li><a href="privacy-policy.html">Privacy Policy</a></li>
          <li><a href="terms-of-service.html">Terms of Service</a></li>
          <li><a href="sitemap.html">Sitemap</a></li>
          <li><a href="faq.html">FAQ</a></li>
        </ul>
      </div>
    </div>
  </div>
</section>"""
    )
}


# ─────────────────────────────────────────────
# GENERATOR
# ─────────────────────────────────────────────
def build_page(filename, config):
    head = SHARED_HEAD.format(title=config["title"], meta_desc=config["meta_desc"])
    content = config["body"]
    html = head + "\n" + content + "\n" + SHARED_FOOT
    path = os.path.join(BASE_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  ✓ {filename}")


if __name__ == "__main__":
    print("Generating Webvorn pages...")
    for fname, cfg in PAGES.items():
        build_page(fname, cfg)
    print(f"\nDone — {len(PAGES)} pages generated.")
