/* _nav-footer.js — inject shared nav & footer into every inner page */

const NAV_HTML = `
<nav>
  <div class="nav-pill">
    <a href="LANDING.HTML" class="nav-logo">
      <img src="webvorn-circle.png" alt="Webvorn" class="nav-logo-icon">
      <img src="webvorn-wordmark.png" alt="Webvorn — Building Digital Impact" class="nav-wordmark-img">
    </a>
    <ul class="nav-links">
      <li><a href="LANDING.HTML#about" data-nav="about">About</a></li>
      <li><a href="LANDING.HTML#services" data-nav="services">Services</a></li>
      <li><a href="LANDING.HTML#projects" data-nav="projects">Projects</a></li>
      <li><a href="founder.html" data-nav="founder">Founder</a></li>
      <li><a href="faq.html" data-nav="faq">FAQ</a></li>
      <li><a href="contact.html" data-nav="contact">Contact</a></li>
    </ul>
    <div class="nav-icons">
      <button type="button" class="nav-k-btn" id="openCmdBtn" aria-label="Quick navigation">⌘K</button>
      <a href="https://www.instagram.com/webvorn_solutions/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="currentColor" width="14" height="14" style="vertical-align: middle;"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg></a>
      <a href="https://wa.me/918409898626" target="_blank" rel="noopener" aria-label="WhatsApp"><svg viewBox="0 0 24 24" fill="currentColor" width="14" height="14" style="vertical-align: middle;"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413z"/></svg></a>
      <a href="index.html#estimator" class="nav-cta">Get Quote ↗</a>
    </div>
    <div class="nav-ham"><span></span><span></span><span></span></div>
  </div>
</nav>`;

const FOOTER_HTML = `
<footer id="contact">
  <div class="container">
    <div class="footer-cta-band">
      <div>
        <div class="footer-cta-eyebrow"><span class="footer-cta-dot"></span> Ready to launch?</div>
        <h3 class="footer-cta-title">Let's build something <em>extraordinary</em> together.</h3>
      </div>
      <div class="footer-cta-actions">
        <a href="contact.html" class="footer-cta-primary">Start a Project ↗</a>
        <a href="https://wa.me/918409898626?text=Hi%20Abhishek%2C%20I%20would%20like%20to%20discuss%20a%20project%20with%20Webvorn." target="_blank" rel="noopener" class="footer-cta-secondary">WhatsApp Us</a>
      </div>
    </div>
    <div class="footer-top">
      <div class="footer-brand-card">
        <div>
          <a href="index.html" class="footer-logo-row" aria-label="Webvorn Home">
            <img src="webvorn-circle.png" alt="Webvorn" class="footer-logo-icon">
            <img src="webvorn-wordmark.png" alt="Webvorn — Building Digital Impact" class="footer-wordmark-img">
          </a>
          <p class="footer-desc">We build premium digital products — websites, mobile apps and AI solutions that help your business grow from idea to launch.</p>
          <div class="footer-contact-chips">
            <a href="mailto:hello@webvorn.com" class="footer-contact-chip">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="14" height="14"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
              <span>hello@webvorn.com</span>
            </a>
            <a href="tel:+918409898626" class="footer-contact-chip">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="14" height="14"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
              <span>+91 84098 98626</span>
            </a>
          </div>
          <div class="footer-msme-badge">
            <svg viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2.2" width="16" height="16" style="flex-shrink:0"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><polyline points="9 12 11 14 15 10"/></svg>
            <div>
              <strong>Govt. of India MSME Registered</strong>
              <span>UDYAM-BR-08-0047488 · Ara, Bihar</span>
            </div>
          </div>
        </div>
        <div class="footer-socials">
          <a href="https://www.instagram.com/webvorn_solutions/" target="_blank" rel="noopener" class="fsoc fsoc-ig" aria-label="Instagram">
            <svg viewBox="0 0 24 24" fill="currentColor" width="16" height="16"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg>
          </a>
          <a href="https://linkedin.com" target="_blank" rel="noopener" class="fsoc fsoc-li" aria-label="LinkedIn">
            <svg viewBox="0 0 24 24" fill="currentColor" width="16" height="16"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>
          </a>
          <a href="https://facebook.com" target="_blank" rel="noopener" class="fsoc fsoc-fb" aria-label="Facebook">
            <svg viewBox="0 0 24 24" fill="currentColor" width="16" height="16"><path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>
          </a>
          <a href="https://youtube.com" target="_blank" rel="noopener" class="fsoc fsoc-yt" aria-label="YouTube">
            <svg viewBox="0 0 24 24" fill="currentColor" width="16" height="16"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>
          </a>
        </div>
      </div>
      <div class="footer-nav-card">
        <div class="footer-nav-cols">
          <div>
            <div class="fh">Engineering</div>
            <ul class="fl">
              <li><a href="website-design.html">Website Design</a></li>
              <li><a href="website-development.html">Website Development</a></li>
              <li><a href="software-development.html">Software &amp; AI</a></li>
              <li><a href="ecommerce-development.html">E-commerce</a></li>
              <li><a href="healthcare-portal.html">Health Care Portal</a></li>
              <li><a href="travel-portal.html">Travel Portal</a></li>
            </ul>
          </div>
          <div>
            <div class="fh">Design &amp; Brand</div>
            <ul class="fl">
              <li><a href="uiux-design.html">UI/UX Design</a></li>
              <li><a href="logo-design.html">Logo Design</a></li>
              <li><a href="brochure-design.html">Brochure Design</a></li>
              <li><a href="business-card-design.html">Business Cards</a></li>
              <li><a href="presentation-design.html">Presentations</a></li>
              <li><a href="brand-identity.html">Brand Identity</a></li>
            </ul>
          </div>
          <div>
            <div class="fh">Studio</div>
            <ul class="fl">
              <li><a href="founder.html">Meet the Founder</a></li>
              <li><a href="index.html#projects">Case Studies</a></li>
              <li><a href="index.html#estimator">Cost Estimator</a></li>
              <li><a href="faq.html">FAQ</a></li>
              <li><a href="contact.html">Contact Us</a></li>
              <li><a href="sitemap.html">Sitemap</a></li>
            </ul>
          </div>
        </div>
        <div class="footer-newsletter">
          <div class="footer-nl-copy">
            <div class="fh">Stay Updated</div>
            <span class="footer-newsletter-note">Monthly product, AI &amp; growth notes. No spam.</span>
          </div>
          <form class="newsletter-form" id="footerNewsletterForm">
            <input type="email" placeholder="Your email address" aria-label="Email address" required>
            <button type="submit">Join →</button>
          </form>
        </div>
      </div>
    </div>
    <div class="footer-watermark" aria-hidden="true">WEBVORN</div>
    <div class="footer-bottom">
      <span>© 2026 Webvorn Digital Solutions. All rights reserved. · <a href="founder.html" style="color:#FF8533;text-decoration:none;font-weight:600">Meet the Founder</a></span>
      <span>
        <a href="privacy-policy.html">Privacy Policy</a> ·
        <a href="terms-of-service.html">Terms of Service</a> ·
        <a href="sitemap.html">Sitemap</a>
        <a href="#" class="footer-top-btn" aria-label="Back to top">Top ↑</a>
      </span>
    </div>
  </div>
</footer>`;

const SERVICE_TABS = [
  ['website-design.html', 'Website Design'],
  ['website-development.html', 'Website Dev'],
  ['software-development.html', 'Software & AI'],
  ['ecommerce-development.html', 'E-Commerce'],
  ['uiux-design.html', 'UI/UX Design'],
  ['brand-identity.html', 'Brand Identity'],
  ['logo-design.html', 'Logo Design'],
  ['healthcare-portal.html', 'Healthcare'],
  ['travel-portal.html', 'Travel Portal']
];

const CMD_HTML = `
<div class="cmd-overlay" id="cmdPalette" role="dialog" aria-modal="true" aria-label="Quick navigation">
  <div class="cmd-box">
    <div class="cmd-input-row">
      <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="#F86707" stroke-width="2.2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
      <input type="text" id="cmdSearch" placeholder="Jump to any page, service, or contact..." autocomplete="off">
      <span class="cmd-esc" id="closeCmdBtn">ESC</span>
    </div>
    <div class="cmd-list" id="cmdList">
      <a href="index.html" class="cmd-item" data-cmd="home landing main"><span>Home</span><span class="cmd-hint">Page ↗</span></a>
      <a href="index.html#services" class="cmd-item" data-cmd="services web design app ai"><span>Explore Services</span><span class="cmd-hint">Section</span></a>
      <a href="index.html#projects" class="cmd-item" data-cmd="projects portfolio shree shyam living"><span>Completed Projects</span><span class="cmd-hint">Section</span></a>
      <a href="index.html#estimator" class="cmd-item" data-cmd="estimator pricing quote cost budget"><span>Project Cost Estimator</span><span class="cmd-hint">Tool</span></a>
      <a href="founder.html" class="cmd-item" data-cmd="founder abhishek about team"><span>Meet the Founder</span><span class="cmd-hint">Page ↗</span></a>
      <a href="faq.html" class="cmd-item" data-cmd="faq questions help"><span>FAQ</span><span class="cmd-hint">Page ↗</span></a>
      <a href="contact.html" class="cmd-item" data-cmd="contact hire inquiry email"><span>Start a Project</span><span class="cmd-hint">Page ↗</span></a>
      <a href="https://wa.me/918409898626" target="_blank" rel="noopener" class="cmd-item" data-cmd="whatsapp chat message call"><span>Chat on WhatsApp</span><span class="cmd-hint">Direct ↗</span></a>
    </div>
  </div>
</div>`;

document.addEventListener('DOMContentLoaded', () => {
  // Inject scroll progress bar & nav before first child of body
  document.body.insertAdjacentHTML('afterbegin', '<div id="scrollProgress"></div>' + NAV_HTML);
  // Inject command palette at end of body (footer omitted on sub-pages)
  document.body.insertAdjacentHTML('beforeend', CMD_HTML);

  const page = (window.location.pathname.split('/').pop() || 'index.html').toLowerCase();

  // Highlight active nav tab
  document.querySelectorAll('.nav-links a[data-nav]').forEach(a => {
    const k = a.dataset.nav;
    if ((k === 'founder' && page === 'founder.html') ||
        (k === 'faq' && page === 'faq.html') ||
        (k === 'contact' && page === 'contact.html') ||
        (k === 'services' && SERVICE_TABS.some(([href]) => href === page))) {
      a.classList.add('nav-active');
    }
  });

  // Inject Back navigation on inner pages
  const navEl = document.querySelector('nav');
  if (navEl) {
    navEl.insertAdjacentHTML(
      'afterend',
      `<div class="inner-tab-bar" role="navigation" aria-label="Back navigation">
        <button type="button" class="inner-back-btn" id="innerBackBtn" aria-label="Go back">← Back</button>
      </div>`
    );
    document.getElementById('innerBackBtn')?.addEventListener('click', () => {
      if (window.history.length > 1 && document.referrer && new URL(document.referrer).origin === window.location.origin) {
        window.history.back();
      } else {
        window.location.href = 'index.html';
      }
    });
  }

  // Inject Live Device-Switch Previewer on Case Study pages (.cs-hero .page-hero-image)
  const csImgWrap = document.querySelector('.cs-hero .page-hero-image');
  const csImg = csImgWrap?.querySelector('.hero-showcase-img');
  if (csImgWrap && csImg) {
    csImgWrap.classList.add('cs-device-wrap');
    csImgWrap.insertAdjacentHTML(
      'afterbegin',
      `<div class="cs-device-bar" role="group" aria-label="Device preview size">
        <button type="button" class="cs-device-btn active" data-width="480px">Desktop</button>
        <button type="button" class="cs-device-btn" data-width="340px">Tablet</button>
        <button type="button" class="cs-device-btn" data-width="230px">Mobile</button>
      </div>`
    );
    csImgWrap.querySelectorAll('.cs-device-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        csImgWrap.querySelectorAll('.cs-device-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        csImg.style.maxWidth = btn.dataset.width || '480px';
      });
    });
  }

  // Scroll progress bar
  const scrollBar = document.getElementById('scrollProgress');
  if (scrollBar) {
    window.addEventListener('scroll', () => {
      const h = document.documentElement.scrollHeight - window.innerHeight;
      scrollBar.style.width = h > 0 ? ((window.scrollY / h) * 100) + '%' : '0%';
    }, { passive: true });
  }

  // Hamburger mobile menu toggle & scroll-shrink glass state
  const ham = document.querySelector('.nav-ham');
  const pill = document.querySelector('.nav-pill');
  if (pill) {
    window.addEventListener('scroll', () => {
      pill.classList.toggle('is-scrolled', window.scrollY > 36);
    }, { passive: true });
  }
  if (ham && pill) {
    ham.addEventListener('click', () => {
      pill.classList.toggle('active');
    });
    document.querySelectorAll('.nav-links a').forEach(a => {
      a.addEventListener('click', () => pill.classList.remove('active'));
    });
  }

  // Command palette (⌘K)
  const overlay = document.getElementById('cmdPalette');
  const input = document.getElementById('cmdSearch');
  const openBtn = document.getElementById('openCmdBtn');
  const closeBtn = document.getElementById('closeCmdBtn');
  if (overlay && input) {
    const openCmd = () => {
      overlay.classList.add('open');
      input.value = '';
      document.querySelectorAll('.cmd-item').forEach(i => i.style.display = 'flex');
      setTimeout(() => input.focus(), 40);
    };
    const closeCmd = () => overlay.classList.remove('open');
    openBtn?.addEventListener('click', openCmd);
    closeBtn?.addEventListener('click', closeCmd);
    overlay.addEventListener('click', e => { if (e.target === overlay) closeCmd(); });
    document.addEventListener('keydown', e => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        overlay.classList.contains('open') ? closeCmd() : openCmd();
      } else if (e.key === 'Escape') {
        closeCmd();
      }
    });
    input.addEventListener('input', () => {
      const q = input.value.toLowerCase().trim();
      document.querySelectorAll('.cmd-item').forEach(item => {
        const hay = (item.textContent + ' ' + (item.dataset.cmd || '')).toLowerCase();
        item.style.display = hay.includes(q) ? 'flex' : 'none';
      });
    });
    document.querySelectorAll('.cmd-item').forEach(item => item.addEventListener('click', closeCmd));
  }

  // Newsletter form handler (API + persistent joined state)
  const nlForm = document.getElementById('footerNewsletterForm');
  if (nlForm) {
    const inp = nlForm.querySelector('input');
    const btn = nlForm.querySelector('button');
    const note = nlForm.closest('.footer-newsletter')?.querySelector('.footer-newsletter-note');
    const setSubscribedUI = (email) => {
      if (inp) {
        inp.value = '';
        inp.placeholder = email + ' · Subscribed ✓';
        inp.disabled = true;
      }
      if (btn) {
        btn.disabled = true;
        btn.textContent = 'Joined ✓';
        btn.style.background = '#10B981';
      }
      if (note) {
        note.textContent = "You're in! Monthly notes will arrive at " + email + ".";
        note.style.color = '#34D399';
      }
    };
    const savedEmail = localStorage.getItem('wv_newsletter_email');
    if (savedEmail) setSubscribedUI(savedEmail);

    nlForm.addEventListener('submit', async e => {
      e.preventDefault();
      const email = inp?.value?.trim();
      if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
        if (note) {
          note.textContent = 'Please enter a valid email address.';
          note.style.color = '#FF8533';
        }
        inp?.focus();
        return;
      }
      btn.disabled = true;
      btn.textContent = 'Joining...';
      const apiUrl = (location.protocol === 'file:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1')
        ? 'https://webvorn.vercel.app/api/contact'
        : '/api/contact';
      try {
        const res = await fetch(apiUrl, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ type: 'newsletter', email })
        });
        if (!res.ok) throw new Error('Request failed');
      } catch (_) {
        // Fallback: persist locally when offline/local preview
      }
      localStorage.setItem('wv_newsletter_email', email);
      setSubscribedUI(email);
    });
  }
});
