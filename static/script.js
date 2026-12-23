
const summarizeButton = document.getElementById("summarize-button");
const dialogueInput = document.getElementById("dialogue-input");
const summaryText = document.getElementById("summary-text");
const emptyState = document.getElementById("empty-state");

const documentInput = document.getElementById("document-input");
const selectedFile = document.getElementById("selected-file");
const fileName = document.getElementById("file-name");
const removeFile = document.getElementById("remove-file");
const uploadError = document.getElementById("upload-error");

// File selection
documentInput.addEventListener("change", () => {
    const file = documentInput.files[0];

    if (file) {
        fileName.textContent = file.name;
        selectedFile.hidden = false;
        uploadError.textContent = "";
    }
});

// Remove selected file
removeFile.addEventListener("click", () => {
    documentInput.value = "";
    selectedFile.hidden = true;
    fileName.textContent = "";
});

// Summarization
summarizeButton.addEventListener("click", async (event) => {

    event.preventDefault();

    const dialogue = dialogueInput.value.trim();
    const file = documentInput.files[0];

    uploadError.textContent = "";

    if (!dialogue && !file) {
        uploadError.textContent = "Please enter text or select a document.";
        return;
    }

    summarizeButton.disabled = true;
    summarizeButton.querySelector(".button-text").textContent = "Processing...";

    try {

        let response;

        if (file) {

            // Document summarization
            const formData = new FormData();
            formData.append("file", file);

            response = await fetch(
                "http://127.0.0.1:8000/summarize-file/",
                {
                    method: "POST",
                    body: formData
                }
            );

        } else {

            // Text summarization
            response = await fetch(
                "http://127.0.0.1:8000/summarize/",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({ dialogue: dialogue })
                }
            );
        }

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Failed to generate summary.");
        }

        // API returns different response formats
        const summary = file ? data.summary : data;

        summaryText.textContent = summary;
        emptyState.style.display = "none";

    } catch (error) {

        console.error(error);
        uploadError.textContent = error.message;

    } finally {

        summarizeButton.disabled = false;
        summarizeButton.querySelector(".button-text").textContent = "Generate summary";
    }
});
