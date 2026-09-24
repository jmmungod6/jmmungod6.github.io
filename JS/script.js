// Portfolio · Juan Manuel Muñoz Godin
document.documentElement.classList.add('js');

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

    // ---------- Barra superior: fondo al hacer scroll + barra de progreso ----------
    const topbar = document.querySelector('.topbar');
    const onScroll = () => {
        const max = document.documentElement.scrollHeight - innerHeight;
        topbar.classList.toggle('is-scrolled', scrollY > 20);
        topbar.style.setProperty('--progress', (max > 0 ? (scrollY / max) * 100 : 0) + '%');
    };
    addEventListener('scroll', onScroll, { passive: true });
    onScroll();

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

    // ---------- Aparición suave de bloques ----------
    const revealObserver = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('is-visible');
                revealObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.12 });
    document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));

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
                if (show) card.classList.add('is-visible');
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

    flowBackground(document.getElementById('flow'));
});

// ----------------------------------------------------------------------
// Fondo: partículas advectadas por flujo potencial alrededor de un
// cilindro (flujo uniforme + doblete), coloreadas por |U| como en un
// post-proceso CFD. Ligera perturbación senoidal en la estela.
// ----------------------------------------------------------------------
function flowBackground(canvas) {
    if (!canvas || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const ctx = canvas.getContext('2d');
    const dpr = Math.min(devicePixelRatio || 1, 2);
    let w, h, cx, cy, R, particles = [];
    const U = 1.2;

    // Mapa de color tipo "turbo" simplificado: azul → cian → verde → ámbar → rojo
    const stops = [[59, 130, 246], [34, 211, 238], [163, 230, 53], [251, 191, 36], [251, 113, 133]];
    const color = t => {
        t = Math.max(0, Math.min(0.999, t)) * (stops.length - 1);
        const i = Math.floor(t), f = t - i, a = stops[i], b = stops[i + 1];
        return `rgb(${a.map((v, k) => Math.round(v + (b[k] - v) * f)).join(',')})`;
    };

    const velocity = (x, y, time) => {
        const dx = x - cx, dy = y - cy;
        const r2 = dx * dx + dy * dy, r4 = r2 * r2, R2 = R * R;
        let u = U * (1 - R2 * (dx * dx - dy * dy) / r4);
        let v = -U * (2 * R2 * dx * dy) / r4;
        if (dx > 0) v += 0.35 * Math.sin(dx / 60 - time * 0.002) * Math.exp(-Math.abs(dy) / (R * 1.5)) * Math.min(1, dx / (R * 2));
        return [u, v];
    };

    const spawn = p => {
        p.x = Math.random() * -w * 0.2;
        p.y = Math.random() * h;
        p.life = 200 + Math.random() * 400;
        return p;
    };

    const resize = () => {
        w = innerWidth; h = innerHeight;
        canvas.width = w * dpr; canvas.height = h * dpr;
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        cx = w * (w > 860 ? 0.72 : 0.5);
        cy = h * 0.42;
        R = Math.min(w, h) * 0.11;
        const n = Math.round(Math.min(900, (w * h) / 1800));
        particles = Array.from({ length: n }, () => {
            const p = spawn({});
            p.x = Math.random() * w;
            return p;
        });
        ctx.fillStyle = '#06131f';
        ctx.fillRect(0, 0, w, h);
    };

    let running = true;
    document.addEventListener('visibilitychange', () => {
        running = !document.hidden;
        if (running) requestAnimationFrame(step);
    });

    function step(time) {
        if (!running) return;
        ctx.fillStyle = 'rgba(6, 19, 31, 0.08)';
        ctx.fillRect(0, 0, w, h);
        ctx.lineWidth = 1.1;
        for (const p of particles) {
            const [u, v] = velocity(p.x, p.y, time);
            const nx = p.x + u * 1.6, ny = p.y + v * 1.6;
            const speed = Math.hypot(u, v) / (2 * U);
            ctx.strokeStyle = color(speed);
            ctx.beginPath();
            ctx.moveTo(p.x, p.y);
            ctx.lineTo(nx, ny);
            ctx.stroke();
            p.x = nx; p.y = ny; p.life--;
            const inside = (p.x - cx) ** 2 + (p.y - cy) ** 2 < R * R * 1.02;
            if (p.x > w + 10 || p.y < -10 || p.y > h + 10 || p.life < 0 || inside) spawn(p);
        }
        requestAnimationFrame(step);
    }

    addEventListener('resize', resize);
    resize();
    requestAnimationFrame(step);
}
