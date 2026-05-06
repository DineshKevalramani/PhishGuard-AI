const analyzeBtn = document.getElementById("analyzeBtn");
const scoreBox = document.getElementById("scoreBox");
const scoreValue = document.getElementById("scoreValue");
const labelValue = document.getElementById("labelValue");
const explanationBox = document.getElementById("explanationBox");
const explanationText = document.getElementById("explanationText");
const tokensBox = document.getElementById("tokensBox");
const highlightedTextDiv = document.getElementById("highlightedText");

// Dashboard spans
const suspiciousCharsCountSpan = document.getElementById("suspiciousCharsCount");
const suspiciousCharsPercentSpan = document.getElementById("suspiciousCharsPercent");
const nonGenuinePercentSpan = document.getElementById("nonGenuinePercent");

analyzeBtn.addEventListener("click", async () => {
    const subject = document.getElementById("emailSubject").value || "";
    const body = document.getElementById("emailBody").value || "";
    const urls = document.getElementById("emailUrls").value || "";

    const fullText = `${subject}\n\n${body}\n\n${urls}`.trim();

    if (!fullText) {
        alert("Please paste an email subject/body or URL to analyze.");
        return;
    }

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Analyzing...";

    try {
        const response = await fetch('http://127.0.0.1:5000/analyze', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: fullText })
        });
        
        if (!response.ok) {
            const err = await response.json();
            alert("Analysis failed: " + (err.error || response.statusText));
            return;
        }

        const result = await response.json();
        renderResult(fullText, result);
    } catch (e) {
        alert("Could not connect to the backend. Is app.py running?");
    } finally {
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = "Analyze Email";
    }
});

function renderResult(fullText, result) {
    const score = Math.round(result.score * 100);
    const isPhishing = result.label === "phishing";

    // Show hidden boxes
    scoreBox.classList.remove("hidden");
    explanationBox.classList.remove("hidden");
    tokensBox.classList.remove("hidden");

    // Set text values
    scoreValue.textContent = score;
    labelValue.textContent = isPhishing ? "Phishing" : "Legitimate";

    // Apply colors
    scoreValue.className = isPhishing ? "score-risky" : "score-safe";
    labelValue.className = isPhishing ? "score-risky" : "score-safe";

    explanationText.textContent = result.explanation;

    // Process Tokens and Calculate Stats
    const tokens = fullText.split(/\s+/);
    const suspiciousSet = new Set(result.suspiciousTokens.map(t => t.toLowerCase()));

    let suspiciousCharCount = 0;
    let totalChars = 0;

    highlightedTextDiv.innerHTML = tokens
        .map(token => {
            totalChars += token.length;
            const clean = token.replace(/[^\w]/g, "");
            const isSuspicious = suspiciousSet.has(clean.toLowerCase());

            if (isSuspicious) suspiciousCharCount += token.length;

            const cls = isSuspicious ? "token-suspicious" : "token-safe";
            return `<span class="${cls}">${escapeHtml(token)}</span>`;
        })
        .join(" ");

    // Update Dashboard Pills
    totalChars = Math.max(totalChars, 1);
    suspiciousCharsCountSpan.textContent = suspiciousCharCount;
    suspiciousCharsPercentSpan.textContent = Math.round((suspiciousCharCount / totalChars) * 100);
    nonGenuinePercentSpan.textContent = score;
}

// Removed mockAnalyze, now uses real API

function escapeHtml(str) {
    return str.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}