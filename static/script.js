
const summarizeButton = document.getElementById("summarize-button");
const dialogueInput = document.getElementById("dialogue-input");
const summaryText = document.getElementById("summary-text");
const emptyState = document.getElementById("empty-state");

summarizeButton.addEventListener("click", async () => {
    const dialogue = dialogueInput.value.trim();

    if (!dialogue) {
        alert("Please enter some text first.");
        return;
    }

    summarizeButton.disabled = true;
    summarizeButton.textContent = "Summarizing...";

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/summarize/",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ dialogue: dialogue })
            }
        );

        if (!response.ok) {
            throw new Error("Failed to generate summary");
        }

        // Your current API returns a plain string
        const summary = await response.json();

        summaryText.textContent = summary;

        if (emptyState) {
            emptyState.style.display = "none";
        }

    } catch (error) {
        console.error(error);
        alert("Unable to generate summary. Check your backend.");
    } finally {
        summarizeButton.disabled = false;
        summarizeButton.textContent = "Summarize";
    }
});
