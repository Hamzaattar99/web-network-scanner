// script.js

const form = document.querySelector("form");
const box = document.getElementById("resultBox");
const progressBar = document.getElementById("progressBar");
const input = document.getElementById("targetInput");

form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const target = input.value.trim();
    if (!target) return;

    box.innerHTML = "<p>Scanning...</p>";
    progressBar.style.width = "0%";
    progressBar.innerText = "0%";

    try {
        const response = await fetch("/scan", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ target })
        });

        const data = await response.json();

        if (data.error) {
            box.innerHTML = `<p style="color:red">${data.error}</p>`;
            progressBar.style.width = "0%";
            progressBar.innerText = "0%";
            return;
        }

        box.innerHTML = "";
        const total = data.results.length;

        // عرض النتائج تدريجيًا لتأثير progress bar سلس
        data.results.forEach((line, index) => {
            setTimeout(() => {
                box.innerHTML += `<p>${line}</p>`;
                let percent = Math.round(((index + 1) / total) * 100);
                progressBar.style.width = percent + "%";
                progressBar.innerText = percent + "%";
            }, index * 50); // تأخير 50ms لكل نتيجة (يمكن تعديل السرعة)
        });

    } catch (err) {
        box.innerHTML = `<p style="color:red">Error: ${err}</p>`;
        progressBar.style.width = "0%";
        progressBar.innerText = "0%";
    }
});

// تأثير على الإدخال
input.addEventListener("focus", () => {
    input.style.boxShadow = "0 0 10px #00ff9c";
});

input.addEventListener("blur", () => {
    input.style.boxShadow = "none";
});