document.addEventListener("DOMContentLoaded", function () {
    const uploadForm = document.getElementById("uploadForm");
    const statusDiv = document.getElementById("status");
    const resultsDiv = document.getElementById("results");
    const transcriptBox = document.getElementById("transcriptBox");
    const summaryBox = document.getElementById("summaryBox");
    const actionsBox = document.getElementById("actionsBox");

    uploadForm.addEventListener("submit", async function (e) {
        e.preventDefault();

        // Reset previous results
        resultsDiv.style.display = "none";
        transcriptBox.textContent = "";
        summaryBox.textContent = "";
        actionsBox.textContent = "";

        // Show status
        statusDiv.className = "loading";
        statusDiv.textContent = "⏳ Processing... please wait. This may take up to a minute for long files.";

        const formData = new FormData(uploadForm);

        try {
            const response = await fetch("/", {
                method: "POST",
                body: formData
            });

            if (!response.ok) {
                // Show error message
                statusDiv.className = "status-error";
                statusDiv.textContent = "❌ Error: " + await response.text();
                return;
            }

            const data = await response.json();

            // Success message
            statusDiv.className = "status-success";
            statusDiv.textContent = "✅ Processing complete!";

            // Populate results
            transcriptBox.textContent = data.Transcript || "No transcript found.";
            summaryBox.textContent = data.Summary || "No summary found.";
            actionsBox.textContent = data.ActionPoints || "No action points found.";

            // Show results section
            resultsDiv.style.display = "block";

        } catch (error) {
            statusDiv.className = "status-error";
            statusDiv.textContent = "❌ Upload failed: " + error.message;
        }
    });
});
