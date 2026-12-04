/* =====================================================================
   Academia — UI "JUICY"  (GSAP + Vanilla JS ES6+, cero recargas)
   Requiere GSAP vía CDN antes de este archivo.
   ===================================================================== */
(function () {
  "use strict";

  const hasGsap = () => typeof window.gsap !== "undefined";
  const REDUCED = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ------------------------------------------------------------------
     animateValueChange(elementId)
     Pop 1 -> 1.2 -> 1 + color temporal a verde. Reutilizable en XP/Racha/Vidas.
     ------------------------------------------------------------------ */
  function animateValueChange(elementId, opts) {
    const el = typeof elementId === "string" ? document.getElementById(elementId) : elementId;
    if (!el) return;
    opts = opts || {};
    const scaleTo = opts.scale || 1.2;
    const flashColor = opts.color || "#22c55e";        // verde
    const restoreColor = opts.restoreColor || null;    // si null, restaura color previo
    const duration = opts.duration || 0.42;

    if (hasGsap() && !REDUCED) {
      const prevColor = restoreColor || getComputedStyle(el).color;
      window.gsap.killTweensOf(el);
      window.gsap
        .timeline()
        .to(el, { scale: scaleTo, color: flashColor, duration: duration * 0.45, ease: "back.out(2.2)" })
        .to(el, { scale: 1, color: prevColor, duration: duration * 0.55, ease: "elastic.out(1,0.5)" });
    } else {
      // Fallback CSS
      el.style.transition = "transform .2s, color .2s";
      el.style.transform = "scale(" + scaleTo + ")";
      el.style.color = flashColor;
      window.setTimeout(() => { el.style.transform = "scale(1)"; if (restoreColor) el.style.color = restoreColor; }, 200);
    }
  }

  /* ------------------------------------------------------------------
     Shake error (temblor) sobre un elemento
     ------------------------------------------------------------------ */
  function shake(target) {
    const el = typeof target === "string" ? document.getElementById(target) : target;
    if (!el) return;
    if (hasGsap() && !REDUCED) {
      window.gsap.killTweensOf(el);
      window.gsap.fromTo(el,
        { x: 0 },
        { x: 10, duration: 0.06, ease: "power1.inOut", repeat: 5, yoyo: true, onComplete: () => window.gsap.set(el, { x: 0 }) });
    } else {
      el.classList.remove("shake-anim"); void el.offsetWidth; el.classList.add("shake-anim");
      window.setTimeout(() => el.classList.remove("shake-anim"), 500);
    }
  }

  /* ------------------------------------------------------------------
     Barra de progreso: llenado fluido con GSAP
     ------------------------------------------------------------------ */
  function setProgress(fillId, pct, trackId) {
    const fill = typeof fillId === "string" ? document.getElementById(fillId) : fillId;
    if (!fill) return;
    pct = Math.max(0, Math.min(100, Number(pct) || 0));
    if (hasGsap() && !REDUCED) {
      window.gsap.to(fill, { width: pct + "%", duration: 0.55, ease: "power2.out" });
    } else {
      fill.style.transition = "width .5s ease";
      fill.style.width = pct + "%";
    }
    const track = trackId ? document.getElementById(trackId) : fill.parentElement;
    if (track && track.setAttribute) track.setAttribute("aria-valuenow", String(Math.round(pct)));
  }

  /* ------------------------------------------------------------------
     Bottom Sheet: expansión verde/roja al validar (GSAP)
     ------------------------------------------------------------------ */
  function sheetShow(state) {
    const sheet = document.getElementById("bottom-sheet");
    if (!sheet) return;
    const ok = state === "correct";
    sheet.dataset.state = ok ? "correct" : "incorrect";
    sheet.classList.remove("bg-white", "bg-green-100", "bg-red-100", "border-green-200", "border-red-200");
    sheet.classList.add(ok ? "bg-green-100" : "bg-red-100", ok ? "border-green-200" : "border-red-200");

    if (hasGsap() && !REDUCED) {
      window.gsap.killTweensOf(sheet);
      window.gsap.fromTo(sheet, { yPercent: 100 }, { yPercent: -4, duration: 0.45, ease: "back.out(1.4)" });
      const icon = document.getElementById(ok ? "sheet-check" : "sheet-cross");
      if (icon) {
        window.gsap.fromTo(icon, { scale: 0, rotation: -25 }, { scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2.5)" });
      }
    }
  }

  function sheetReset() {
    const sheet = document.getElementById("bottom-sheet");
    if (!sheet) return;
    sheet.dataset.state = "idle";
    sheet.classList.remove("bg-green-100", "bg-red-100", "border-green-200", "border-red-200");
    sheet.classList.add("bg-white");
  }

  /* ------------------------------------------------------------------
     Mentor: reacción + idle. `kind` = 'correct' | 'incorrect' | 'idle'
     ------------------------------------------------------------------ */
  function mentorReact(mentorElId, kind) {
    const el = typeof mentorElId === "string" ? document.getElementById(mentorElId) : mentorElId;
    if (!el) return;
    if (REDUCED) return;
    if (!hasGsap()) return;
    const g = window.gsap;
    g.killTweensOf(el);
    if (kind === "correct") {
      g.timeline()
        .to(el, { y: -16, scale: 1.12, rotation: 6, duration: 0.18, ease: "power2.out" })
        .to(el, { y: 0, scale: 1, rotation: 0, duration: 0.5, ease: "elastic.out(1,0.4)" });
    } else if (kind === "incorrect") {
      g.timeline()
        .to(el, { x: -8, rotation: -8, duration: 0.08, yoyo: true, repeat: 3, ease: "power1.inOut" })
        .to(el, { x: 0, rotation: 0, duration: 0.2 });
    }
    // re-encadenar idle
    mentorIdle(el);
  }

  /* Idle loop: respiración + flotación suave */
  function mentorIdle(el) {
    const node = typeof el === "string" ? document.getElementById(el) : el;
    if (!node || !hasGsap() || REDUCED) return;
    const g = window.gsap;
    g.to(node, { scale: 1.04, duration: 1.6, ease: "sine.inOut", yoyo: true, repeat: -1, overwrite: "auto", transformOrigin: "50% 85%" });
  }

  /* ------------------------------------------------------------------
     Exponer API global
     ------------------------------------------------------------------ */
  window.animateValueChange = animateValueChange;
  window.Juice = { animateValueChange, shake, setProgress, sheetShow, sheetReset, mentorReact, mentorIdle, hasGsap, REDUCED };

  document.addEventListener("DOMContentLoaded", () => {
    // Idle de mentores marcados
    document.querySelectorAll("[data-mentor-idle]").forEach(mentorIdle);
    // alias globales cómodos
    window.shake = shake;
    window.fillProgress = setProgress;
  });
})();
