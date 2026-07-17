// FreelanceIQ Pakistan — shared frontend behaviour.
// Page-specific scripts (e.g. live rate ticker) live in their template's
// {% block scripts %} for now; this file is for cross-page behaviour.

document.addEventListener("DOMContentLoaded", () => {
  // Auto-dismiss flash messages after a few seconds.
  document.querySelectorAll(".flash").forEach((el) => {
    setTimeout(() => {
      el.style.transition = "opacity 0.4s ease";
      el.style.opacity = "0";
    }, 4000);
  });
});
