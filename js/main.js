/* Idioma, visor de capturas y detalles de la cabecera. Sin dependencias. */
(() => {
  const LANGS = ["es", "en", "pt"];
  const KEY = "portafolio-idioma";

  // Tema: claro / oscuro. Sin elección guardada sigue al sistema.
  const TEMA = "portafolio-tema";
  const raiz = document.documentElement;
  const botonTema = document.querySelector(".theme");
  const esOscuro = () => raiz.dataset.theme ? raiz.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  function etiquetaTema() {
    if (!botonTema) return;
    const lang = raiz.lang in (window.I18N || {}) ? raiz.lang : "es";
    const textos = { es: ["Cambiar a modo oscuro", "Cambiar a modo claro"], en: ["Switch to dark mode", "Switch to light mode"], pt: ["Mudar para o modo escuro", "Mudar para o modo claro"] };
    const t = textos[lang] || textos.es;
    botonTema.setAttribute("aria-label", esOscuro() ? t[1] : t[0]);
    botonTema.title = botonTema.getAttribute("aria-label");
  }
  botonTema?.addEventListener("click", () => {
    const nuevo = esOscuro() ? "light" : "dark";
    const cambiar = () => { raiz.dataset.theme = nuevo; etiquetaTema(); };
    if (document.startViewTransition && !matchMedia("(prefers-reduced-motion: reduce)").matches) document.startViewTransition(cambiar);
    else cambiar();
    try { localStorage.setItem(TEMA, nuevo); } catch { /* modo privado */ }
  });

  // El español sale del propio HTML.
  const es = {};
  document.querySelectorAll("[data-i18n]").forEach((el) => { es[el.dataset.i18n] = el.textContent; });
  document.querySelectorAll("[data-i18n-alt]").forEach((el) => { es[el.dataset.i18nAlt] = el.alt; });
  const dict = { es, ...(window.I18N || {}) };
  const meta = window.I18N_META || {};

  const guardar = (lang) => { try { localStorage.setItem(KEY, lang); } catch { /* modo privado */ } };
  const leer = () => { try { return localStorage.getItem(KEY); } catch { return null; } };

  function aplicar(lang) {
    if (!LANGS.includes(lang)) lang = "es";
    const t = dict[lang] || {};
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const v = t[el.dataset.i18n] ?? es[el.dataset.i18n];
      if (v != null) el.textContent = v;
    });
    document.querySelectorAll("[data-i18n-alt]").forEach((el) => {
      const v = t[el.dataset.i18nAlt] ?? es[el.dataset.i18nAlt];
      if (v != null) el.alt = v;
    });
    document.documentElement.lang = lang;
    if (meta[lang]) {
      document.title = meta[lang].title;
      document.querySelectorAll("[data-cv]").forEach((a) => { a.href = meta[lang].cv; });
    }
    document.querySelectorAll("[data-lang]").forEach((b) => {
      b.setAttribute("aria-pressed", String(b.dataset.lang === lang));
    });
    etiquetaTema();
  }

  function idiomaInicial() {
    const url = new URLSearchParams(location.search).get("lang");
    if (LANGS.includes(url)) return url;
    const guardado = leer();
    if (LANGS.includes(guardado)) return guardado;
    const nav = (navigator.language || "es").slice(0, 2).toLowerCase();
    return LANGS.includes(nav) ? nav : "es";
  }

  document.querySelectorAll("[data-lang]").forEach((b) => {
    b.addEventListener("click", () => {
      const lang = b.dataset.lang;
      const cambiar = () => aplicar(lang);
      if (document.startViewTransition && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
        document.startViewTransition(cambiar);
      } else {
        cambiar();
      }
      guardar(lang);
      const url = new URL(location.href);
      url.searchParams.set("lang", lang);
      history.replaceState(null, "", url);
    });
  });

  aplicar(idiomaInicial());

  // Visor: <dialog closedby="any"> + respaldo para navegadores sin closedby (Safari).
  const visor = document.getElementById("viewer");
  const visorImg = visor.querySelector("img");
  document.querySelectorAll(".shot").forEach((btn) => {
    btn.addEventListener("click", () => {
      const img = btn.querySelector("img");
      visorImg.src = btn.dataset.full;
      visorImg.alt = img.alt;
      visor.showModal();
    });
  });
  if (!("closedBy" in HTMLDialogElement.prototype)) {
    visor.addEventListener("click", (e) => {
      const r = visor.getBoundingClientRect();
      const fuera = e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
      if (fuera) visor.close();
    });
  }

  // Línea bajo la cabecera cuando se scrollea.
  const top = document.querySelector(".top");
  const marcar = () => top.classList.toggle("is-scrolled", scrollY > 8);
  addEventListener("scroll", marcar, { passive: true });
  marcar();

  // Copiar email.
  document.querySelectorAll("[data-copy]").forEach((b) => {
    b.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(b.dataset.copy);
        const antes = b.textContent;
        const lang = document.documentElement.lang;
        b.textContent = { es: "Copiado", en: "Copied", pt: "Copiado" }[lang] || "Copiado";
        b.classList.add("is-done");
        setTimeout(() => { b.textContent = antes; b.classList.remove("is-done"); }, 1800);
      } catch { location.href = "mailto:" + b.dataset.copy; }
    });
  });

  // Aparición al entrar en pantalla.
  const sinMovimiento = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!sinMovimiento && "IntersectionObserver" in window) {
    document.querySelectorAll(".stack").forEach((ul) => [...ul.children].forEach((li, i) => li.style.setProperty("--i", i)));
    document.documentElement.classList.add("js-reveal");
    const obs = new IntersectionObserver((entradas) => {
      entradas.forEach((e) => {
        if (e.isIntersecting) { e.target.classList.add("is-visible"); obs.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -12% 0px", threshold: 0.12 });
    document.querySelectorAll("[data-reveal]").forEach((el) => obs.observe(el));
  }

  document.getElementById("year").textContent = new Date().getFullYear();
})();
