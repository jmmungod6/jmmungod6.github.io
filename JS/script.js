// Portfolio · Juan Manuel Muñoz Godin
document.addEventListener('DOMContentLoaded', () => {
    const root = document.documentElement;

    // ---------- Idioma (ES por defecto, se recuerda la elección) ----------
    const langButtons = document.querySelectorAll('[data-set-lang]');
    const setLang = (lang, scroll) => {
        root.lang = lang;
        langButtons.forEach(b => b.setAttribute('aria-pressed', b.dataset.setLang === lang));
        document.title = lang === 'es'
            ? 'Juan Manuel Muñoz Godin · Arquitecto Naval'
            : 'Juan Manuel Muñoz Godin · Naval Architect';
        try { localStorage.setItem('lang', lang); } catch (e) {}
        if (scroll) window.scrollTo({ top: 0 });
        observeSections();
    };
    langButtons.forEach(b => b.addEventListener('click', () => setLang(b.dataset.setLang, true)));

    // ---------- Enlace activo del menú ----------
    let sectionObserver;
    function observeSections() {
        if (sectionObserver) sectionObserver.disconnect();
        const links = document.querySelectorAll(`.nav-links[data-lang="${root.lang}"] a`);
        sectionObserver = new IntersectionObserver(entries => {
            entries.forEach(entry => {
                if (!entry.isIntersecting) return;
                links.forEach(a => a.classList.toggle('is-current', a.hash === '#' + entry.target.id));
            });
        }, { rootMargin: '-45% 0px -50% 0px' });
        links.forEach(a => {
            const section = document.querySelector(a.hash);
            if (section) sectionObserver.observe(section);
        });
    }

    // ---------- Filtro de proyectos (personales / grupales) ----------
    document.querySelectorAll('.filters').forEach(group => {
        const cards = group.parentElement.querySelectorAll('.project');
        group.addEventListener('click', ev => {
            const btn = ev.target.closest('button');
            if (!btn) return;
            group.querySelectorAll('button').forEach(b => b.classList.toggle('is-active', b === btn));
            cards.forEach(card => {
                const show = btn.dataset.filter === 'all' || card.dataset.kind === btn.dataset.filter;
                card.classList.toggle('is-hidden', !show);
            });
        });
    });

    // ---------- Copiar email ----------
    document.querySelectorAll('.copy-mail').forEach(btn => {
        btn.addEventListener('click', async () => {
            const span = btn.querySelector('span');
            const mail = span.textContent;
            try {
                await navigator.clipboard.writeText(mail);
                btn.classList.add('is-copied');
                span.textContent = btn.dataset.copied;
                setTimeout(() => { btn.classList.remove('is-copied'); span.textContent = mail; }, 1600);
            } catch (e) {
                location.href = 'mailto:' + mail;
            }
        });
    });

    let saved = null;
    try { saved = localStorage.getItem('lang'); } catch (e) {}
    setLang(saved === 'en' ? 'en' : 'es', false);

});
