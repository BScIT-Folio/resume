// Menu
// Get elements
const menuToggle = document.getElementById("menu-toggle");
const sidebar = document.getElementById("sidebar");

// Add event listener to toggle button
menuToggle.addEventListener("click", () => {
  sidebar.classList.toggle("-translate-x-full"); // Toggle the sidebar visibility
});

// Secondary Menu
const careerBtn = document.getElementById("careerBtn");
const freelanceBtn = document.getElementById("freelanceBtn");
const contactBtn = document.getElementById("contactBtn");

const careerSection = document.getElementById("career");
const freelanceSection = document.getElementById("freelance");
const contactSection = document.getElementById("contact");

careerBtn.addEventListener("click", () => {
  careerSection.classList.remove("hidden");
  freelanceSection.classList.add("hidden");
  contactSection.classList.add("hidden");
});

freelanceBtn.addEventListener("click", () => {
  careerSection.classList.add("hidden");
  freelanceSection.classList.remove("hidden");
  contactSection.classList.add("hidden");
});

contactBtn.addEventListener("click", () => {
  careerSection.classList.add("hidden");
  freelanceSection.classList.add("hidden");
  contactSection.classList.remove("hidden");
});

// Email
document
  .getElementById("contactForm")
  .addEventListener("submit", function (event) {
    event.preventDefault();

    const form = event.target;
    const formData = new FormData(form);

    // Send the form data using AJAX
    fetch(form.action, {
      method: form.method,
      body: formData,
    })
      .then((response) => response.json())
      .then((data) => {
        if (data.status === "success") {
          // Show success message
          document.getElementById("successMessage").classList.remove("hidden");
          form.reset(); // Reset the form
        } else {
          alert(data.message || "An error occurred.");
        }
      })
      .catch((error) => {
        console.error("Error:", error);
        alert("An unexpected error occurred.");
      });
  });
