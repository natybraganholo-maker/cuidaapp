// app.js — CuidaApp
// Auto-fecha mensagens flash após 4 segundos
document.addEventListener("DOMContentLoaded", () => {
  const msgs = document.querySelectorAll(".msg");
  msgs.forEach(msg => {
    setTimeout(() => {
      msg.style.opacity = "0";
      msg.style.transition = "opacity 0.5s";
      setTimeout(() => msg.remove(), 500);
    }, 4000);
  });
});
