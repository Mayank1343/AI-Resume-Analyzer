document.addEventListener("DOMContentLoaded", function () {
  const fileInput = document.querySelector('input[type="file"][name="resume_file"]');
  if (fileInput) {
    fileInput.addEventListener("change", function () {
      if (this.files && this.files[0]) {
        const file = this.files[0];
        if (file.size > 5 * 1024 * 1024) {
          alert("Resume file must be 5MB or smaller.");
          this.value = "";
        }
      }
    });
  }
});
