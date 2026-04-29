// ITEM 1: DOM Manipulation (Dynamically updates the copyright year)
document.addEventListener("DOMContentLoaded", () => {
    const footerText = document.getElementById("copyright-text");
    if (footerText) {
        const currentYear = new Date().getFullYear();
        footerText.innerHTML = `&copy; ${currentYear} Grailed & Found. All rights reserved.`;
    }
});

// ITEM 2: Form Validation and Alerts
const resaleForm = document.getElementById("resale-form");

if (resaleForm) {
    resaleForm.addEventListener("submit", function(event) {
        const priceInput = document.getElementById("price").value;
        const descriptionInput = document.getElementById("description").value;

        // Ensure price is valid
        if (priceInput <= 0 || isNaN(priceInput)) {
            alert("Error: Please enter a valid asking price greater than $0.");
            event.preventDefault(); // Stop the form from submitting
            return;
        }

        // Ensure description has enough detail
        if (descriptionInput.trim().length < 10) {
            alert("Error: Please provide a more detailed description of the item's condition (at least 10 characters).");
            event.preventDefault(); 
            return;
        }

        // Success Alert
        alert("Success! Your item has been submitted. Our authentication team will reach out shortly.");
    });
}