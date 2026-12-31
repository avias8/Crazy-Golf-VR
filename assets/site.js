// Mobile menu, solid navigation after the hero, and a still hero for reduced motion.
(() => {
    const nav = document.querySelector('[data-nav]');
    const toggle = document.querySelector('[data-nav-toggle]');

    if (nav && toggle) {
        const setOpen = (open) => {
            toggle.setAttribute('aria-expanded', String(open));
            nav.toggleAttribute('data-open', open);
        };
        toggle.addEventListener('click', () => setOpen(toggle.getAttribute('aria-expanded') !== 'true'));
        nav.querySelectorAll('.nav__menu a').forEach((link) => link.addEventListener('click', () => setOpen(false)));
        document.addEventListener('keydown', (event) => { if (event.key === 'Escape') setOpen(false); });

        const onScroll = () => nav.classList.toggle('is-solid', window.scrollY > 40);
        onScroll();
        window.addEventListener('scroll', onScroll, { passive: true });
    }

    // Store offers: each pill shows only between its dates (visitor's local day, inclusive;
    // an end with a time and zone is that exact moment). The first live one wins.
    const today = new Date();
    const day = (iso) => { const [y, m, d] = iso.split('-').map(Number); return new Date(y, m - 1, d); };
    const offer = [...document.querySelectorAll('[data-offer]')].find((pill) => {
        const from = pill.dataset.from ? day(pill.dataset.from) : null;
        const exact = pill.dataset.until?.includes('T');
        const until = exact ? new Date(pill.dataset.until) : pill.dataset.until ? day(pill.dataset.until) : null;
        if (until && !exact) until.setDate(until.getDate() + 1);
        return (!from || today >= from) && (!until || today < until);
    });
    if (offer) {
        offer.removeAttribute('hidden');
        document.querySelector('.news-pill[data-course-link]')?.setAttribute('hidden', ''); // one pill at a time
    }

    const video = document.querySelector('[data-hero-video]');
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
    const applyMotion = () => {
        if (!video) return;
        if (reduce.matches) { video.pause(); video.removeAttribute('autoplay'); }
        else { video.play().catch(() => {}); }
    };
    applyMotion();
    reduce.addEventListener?.('change', applyMotion);

    // Course showcase: one stage and a tab per course. It advances on its own while on screen (the active tab's
    // progress bar is the timer, so hovering or focusing pauses it) until the visitor picks a course.
    // Only the shown course's clip loads and plays; reduced motion keeps the posters and never advances.
    const showcase = document.querySelector('[data-showcase]');
    if (showcase) {
        const tabs = [...showcase.querySelectorAll('[role="tab"]')];
        const panels = tabs.map((tab) => document.getElementById(tab.getAttribute('aria-controls')));
        let current = 0;
        let onScreen = !('IntersectionObserver' in window);
        let auto = !reduce.matches;

        const sync = () => panels.forEach((panel, i) => {
            const clip = panel.querySelector('video');
            if (i === current && onScreen && !reduce.matches) clip.play().catch(() => {});
            else clip.pause();
        });
        const select = (index, focus) => {
            current = (index + tabs.length) % tabs.length;
            tabs.forEach((tab, i) => {
                const on = i === current;
                tab.setAttribute('aria-selected', String(on));
                tab.tabIndex = on ? 0 : -1;
                panels[i].classList.toggle('is-active', on);
            });
            if (focus) tabs[current].focus();
            showcase.classList.remove('is-auto');
            if (auto) { void showcase.offsetWidth; showcase.classList.add('is-auto'); }
            sync();
        };
        const stopAuto = () => { auto = false; showcase.classList.remove('is-auto'); };

        tabs.forEach((tab, i) => {
            tab.addEventListener('click', () => { stopAuto(); select(i); });
            tab.addEventListener('keydown', (event) => {
                const target = { ArrowRight: current + 1, ArrowLeft: current - 1, Home: 0, End: tabs.length - 1 }[event.key];
                if (target === undefined) return;
                event.preventDefault();
                stopAuto();
                select(target, true);
            });
        });
        showcase.addEventListener('animationend', (event) => {
            if (auto && event.target.classList.contains('showcase__progress')) select(current + 1);
        });
        const pause = (paused) => showcase.classList.toggle('is-paused', paused);
        showcase.addEventListener('pointerenter', () => pause(true));
        showcase.addEventListener('pointerleave', () => pause(false));
        showcase.addEventListener('focusin', () => pause(true));
        showcase.addEventListener('focusout', () => pause(false));
        reduce.addEventListener?.('change', () => { if (reduce.matches) stopAuto(); sync(); });

        if (!onScreen) {
            new IntersectionObserver(([entry]) => {
                onScreen = entry.isIntersecting;
                showcase.classList.toggle('is-offscreen', !onScreen);
                sync();
            }, { threshold: 0.3 }).observe(showcase);
        }
        // Links to a course (#course-moon, the hero's news pill) open that course and stop the rotation.
        const indexOf = (hash) => panels.findIndex((panel) => '#' + panel.id === hash);
        const openCourse = (hash, scroll) => {
            const index = indexOf(hash);
            if (index < 0) return false;
            stopAuto();
            select(index);
            if (scroll) showcase.scrollIntoView({ behavior: reduce.matches ? 'auto' : 'smooth', block: 'center' });
            return true;
        };
        document.querySelectorAll('a[href^="#course-"]').forEach((link) => link.addEventListener('click', (event) => {
            if (openCourse(link.getAttribute('href'), true)) {
                event.preventDefault();
                history.replaceState(null, '', link.getAttribute('href'));
            }
        }));
        window.addEventListener('hashchange', () => openCourse(location.hash, true));

        showcase.classList.add('is-live');
        if (!openCourse(location.hash, false)) select(0);
        else requestAnimationFrame(() => showcase.scrollIntoView({ block: 'center' }));
        requestAnimationFrame(() => requestAnimationFrame(() => showcase.classList.add('is-ready')));
    }

    // Screenshot gallery: thumbnails open full-size shots in a dialog; arrow keys and the side buttons step through.
    const lightbox = document.querySelector('[data-lightbox]');
    const shots = [...document.querySelectorAll('[data-gallery]')];
    if (lightbox && shots.length && typeof lightbox.showModal === 'function') {
        const img = lightbox.querySelector('[data-lightbox-img]');
        const caption = lightbox.querySelector('[data-lightbox-caption]');
        let shown = 0;
        const show = (index) => {
            shown = (index + shots.length) % shots.length;
            const shot = shots[shown];
            img.src = shot.getAttribute('href');
            img.alt = shot.querySelector('img').alt;
            caption.textContent = shot.dataset.caption + ' · ' + (shown + 1) + ' / ' + shots.length;
        };
        shots.forEach((shot, i) => shot.addEventListener('click', (event) => {
            event.preventDefault();
            show(i);
            lightbox.showModal();
        }));
        lightbox.querySelector('[data-lightbox-close]').addEventListener('click', () => lightbox.close());
        lightbox.querySelector('[data-lightbox-prev]').addEventListener('click', () => show(shown - 1));
        lightbox.querySelector('[data-lightbox-next]').addEventListener('click', () => show(shown + 1));
        lightbox.addEventListener('click', (event) => { if (event.target === lightbox) lightbox.close(); });
        lightbox.addEventListener('keydown', (event) => {
            if (event.key === 'ArrowLeft') show(shown - 1);
            if (event.key === 'ArrowRight') show(shown + 1);
        });
    }

    // Scroll reveals: content rises in once as it enters the viewport. Skipped for reduced motion and old browsers.
    if (!reduce.matches && 'IntersectionObserver' in window) {
        const targets = document.querySelectorAll('.section__head, .update__inner, .trailer__frame, .steps > *, .how__hud, .showcase, .gallery__grid > li, .mode, .split__media, .split__copy, .how__copy, .extra, .comfort, .proof__grid > div, .final__inner');
        const seen = new IntersectionObserver((entries) => entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            entry.target.classList.add('is-revealed');
            seen.unobserve(entry.target);
        }), { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
        targets.forEach((target, i) => {
            if (target.getBoundingClientRect().top < window.innerHeight) return; // already on screen: leave it alone
            target.classList.add('will-reveal');
            target.style.transitionDelay = (i % 4) * 70 + 'ms';
            seen.observe(target);
        });
    }
})();
