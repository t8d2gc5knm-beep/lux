export const prefersReducedMotion =
  typeof window !== "undefined"
    ? window.matchMedia("(prefers-reduced-motion: reduce)").matches
    : false;

export function initReveal() {
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          e.target.classList.add("in");
          io.unobserve(e.target);
        }
      });
    },
    { threshold: 0.12, rootMargin: "0px 0px -8% 0px" }
  );
  document.querySelectorAll(".reveal").forEach((el, i) => {
    (el as HTMLElement).style.transitionDelay = `${Math.min(i % 4, 3) * 0.08}s`;
    io.observe(el);
  });
  document.querySelectorAll(".stats .stat").forEach((el, i) => {
    (el as HTMLElement).style.transitionDelay = `${i * 0.1}s`;
  });
}

export function initParallax() {
  const par = document.getElementById("par1");
  if (!par || prefersReducedMotion) return;
  let ticking = false;
  const upd = () => {
    const r = par.parentElement!.getBoundingClientRect();
    const off = (r.top / window.innerHeight) * -40;
    par.style.transform = `translateY(${off}px)`;
    ticking = false;
  };
  window.addEventListener("scroll", () => {
    if (!ticking) {
      requestAnimationFrame(upd);
      ticking = true;
    }
  }, { passive: true });
  upd();
}
