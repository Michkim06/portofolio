document.addEventListener("DOMContentLoaded", function () {
    console.log("Portfolio website loaded.");

    const cards = document.querySelectorAll(".card, .project-card, .timeline-item");

    cards.forEach(function (card) {
        card.addEventListener("mouseenter", function () {
            card.style.opacity = "0.95";
        });

        card.addEventListener("mouseleave", function () {
            card.style.opacity = "1";
        });
    });

    const contactForm = document.querySelector(".contact-form");

    if (contactForm) {
        contactForm.addEventListener("submit", function () {
            alert("Terima Kasih! Pesan Anda Berhasil Terkirim.");
        });
    }
});