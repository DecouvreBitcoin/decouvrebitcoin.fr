/* ================================================================
   DÉCOUVRE BITCOIN V2 — JavaScript principal
   ================================================================ */

document.addEventListener('DOMContentLoaded', () => {
    initDarkMode();
    initMobileMenu();
    initScrollAnimations();

    if (document.querySelector('.tabs-bar')) initTabs();
    if (document.querySelector('.accordion')) initAccordion();
    if (document.getElementById('courseFilters')) initCourseFilters();
});

/* ================================================================
   1. DARK MODE
   ================================================================ */
function initDarkMode() {
    const toggle = document.getElementById('themeToggle');
    if (!toggle) return;

    toggle.addEventListener('click', () => {
        const current = document.documentElement.getAttribute('data-theme');
        const next = current === 'dark' ? 'light' : 'dark';
        document.documentElement.setAttribute('data-theme', next);
        localStorage.setItem('theme', next);
    });
}

/* ================================================================
   2. MOBILE MENU
   ================================================================ */
function initMobileMenu() {
    const hamburger = document.getElementById('hamburger');
    const mobileMenu = document.getElementById('mobileMenu');
    if (!hamburger || !mobileMenu) return;

    hamburger.addEventListener('click', () => {
        hamburger.classList.toggle('active');
        mobileMenu.classList.toggle('open');
        document.body.style.overflow = mobileMenu.classList.contains('open') ? 'hidden' : '';
    });

    // Close on link click
    mobileMenu.querySelectorAll('a').forEach(link => {
        link.addEventListener('click', () => {
            hamburger.classList.remove('active');
            mobileMenu.classList.remove('open');
            document.body.style.overflow = '';
        });
    });

    // Close on outside click
    document.addEventListener('click', (e) => {
        if (!hamburger.contains(e.target) && !mobileMenu.contains(e.target)) {
            hamburger.classList.remove('active');
            mobileMenu.classList.remove('open');
            document.body.style.overflow = '';
        }
    });
}

/* ================================================================
   3. TABS (Notre Histoire)
   ================================================================ */
function initTabs() {
    const buttons = document.querySelectorAll('.tab-btn');
    const contents = document.querySelectorAll('.tab-content');

    buttons.forEach(btn => {
        btn.addEventListener('click', () => {
            const target = btn.getAttribute('data-tab');

            buttons.forEach(b => {
                b.classList.remove('active');
                b.setAttribute('aria-selected', 'false');
            });
            contents.forEach(c => c.classList.remove('active'));

            btn.classList.add('active');
            btn.setAttribute('aria-selected', 'true');
            document.getElementById(target).classList.add('active');
        });
    });
}

/* ================================================================
   4. ACCORDION (Nos Projets)
   ================================================================ */
function initAccordion() {
    const items = document.querySelectorAll('.accordion-item');

    items.forEach(item => {
        const header = item.querySelector('.accordion-header');
        const body = item.querySelector('.accordion-body');

        header.addEventListener('click', () => {
            const isOpen = item.classList.contains('open');

            // Close all others
            items.forEach(other => {
                if (other !== item) {
                    other.classList.remove('open');
                    other.querySelector('.accordion-header').setAttribute('aria-expanded', 'false');
                    other.querySelector('.accordion-body').style.maxHeight = '0';
                }
            });

            // Toggle current
            if (isOpen) {
                item.classList.remove('open');
                header.setAttribute('aria-expanded', 'false');
                body.style.maxHeight = '0';
            } else {
                item.classList.add('open');
                header.setAttribute('aria-expanded', 'true');
                body.style.maxHeight = body.scrollHeight + 'px';
            }
        });
    });
}

/* ================================================================
   5. COURSE FILTERS (Cours page)
   ================================================================ */
function initCourseFilters() {
    const filters = document.getElementById('courseFilters');
    const list = document.getElementById('courseList');
    const emptyMsg = document.getElementById('courseListEmpty');
    const items = list.querySelectorAll('.course-list-item');

    let activeLevel = 'all';
    let activeTopic = 'all';

    filters.addEventListener('click', (e) => {
        const btn = e.target.closest('.filter-btn');
        if (!btn) return;

        const filterType = btn.dataset.filter;
        const value = btn.dataset.value;

        // Update active state within group
        btn.closest('.course-filter-group').querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');

        if (filterType === 'level') activeLevel = value;
        if (filterType === 'topic') activeTopic = value;

        let visible = 0;
        items.forEach(item => {
            const matchLevel = activeLevel === 'all' || item.dataset.level === activeLevel;
            const matchTopic = activeTopic === 'all' || item.dataset.topic === activeTopic;
            const show = matchLevel && matchTopic;
            item.classList.toggle('hidden', !show);
            if (show) visible++;
        });

        emptyMsg.style.display = visible === 0 ? 'block' : 'none';
    });
}

/* ================================================================
   6. SCROLL ANIMATIONS
   ================================================================ */
function initScrollAnimations() {
    const elements = document.querySelectorAll('.fade-up, .fade-in, .git-row');
    if (!elements.length) return;

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-in');
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.1,
        rootMargin: '0px 0px -40px 0px'
    });

    elements.forEach(el => observer.observe(el));
}
