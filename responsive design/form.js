const form = document.querySelector("[data-recipe-form]");
const status = document.getElementById("form-status");

if (form && status) {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    status.textContent = "";
    requestAnimationFrame(() => {
      status.textContent = "Thanks, your recipe has been received.";
    });
    form.reset();
  });
}
