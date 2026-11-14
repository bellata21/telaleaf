/**
 * informasi.js — menapilkan modal detail saat tombol
 * "Selengkapnya" pada kartu penyakit diklik. hehe
 */

document.addEventListener("DOMContentLoaded", () => {
  const dataScript = document.getElementById("disease-data");
  const diseases = dataScript ? JSON.parse(dataScript.textContent) : {};

  const overlay = document.getElementById("info-modal-overlay");
  const modalBody = document.getElementById("info-modal-body");
  const closeBtn = document.getElementById("info-modal-close");

  function listToHtml(items) {
    return `<ul class="result-list">${(items || [])
      .map((i) => `<li>${i}</li>`)
      .join("")}</ul>`;
  }

  function openModal(key) {
    const d = diseases[key];
    if (!d) return;

    modalBody.innerHTML = `
      <h2>${d.display_name}</h2>
      <p>${d.description}</p>
      <h4>Gejala</h4>
      ${listToHtml(d.symptoms)}
      <h4>Cara Penanganan</h4>
      ${listToHtml(d.treatment)}
      ${
        d.prevention && d.prevention.length
          ? `<h4>Pencegahan</h4>${listToHtml(d.prevention)}`
          : ""
      }
    `;
    overlay.hidden = false;
    document.body.style.overflow = "hidden";
  }

  function closeModal() {
    overlay.hidden = true;
    document.body.style.overflow = "";
  }

  document.querySelectorAll("[data-open]").forEach((btn) => {
    btn.addEventListener("click", () => openModal(btn.dataset.open));
  });

  closeBtn.addEventListener("click", closeModal);
  overlay.addEventListener("click", (e) => {
    if (e.target === overlay) closeModal();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !overlay.hidden) closeModal();
  });
});
