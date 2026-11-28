async function updateVisitorCount() {
    const counter = document.getElementById("visitor-count");

    try {
        const response = await fetch(
            "https://shloka-resume-api-csg3ejb3c0aaaycw.koreacentral-01.azurewebsites.net/api/visitorcounter"
        );

        if (!response.ok) {
            throw new Error("Failed to fetch visitor count");
        }

        const data = await response.json();
        counter.textContent = data.count;

    } catch (error) {
        console.error("Error:", error);
        counter.textContent = "Unavailable";
    }
}

document.addEventListener("DOMContentLoaded", updateVisitorCount);