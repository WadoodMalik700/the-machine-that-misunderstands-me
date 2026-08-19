const consoleBox = document.getElementById("console");
const inputBox = document.getElementById("user-input");
const bootScreen = document.getElementById("boot-screen");
const bootText = document.getElementById("boot-text");
const glitchOverlay = document.getElementById("glitch-overlay");
const shakeWrapper = document.getElementById("shake-wrapper");
const corruptionFlash = document.getElementById("corruption-flash");

const bootLines = [
    "INITIALIZING NEURAL CORE...",
    "LOADING EMOTIONAL MISINTERPRETATION ENGINE...",
    "BOOTING GLITCH SUBSYSTEM...",
    "ESTABLISHING FAULTY MEMORY...",
    "SYSTEM ONLINE."
];

async function runBootSequence() {
    for (let line of bootLines) {
        bootText.textContent += line + "\n";
        await new Promise(r => setTimeout(r, 700));
    }

    await new Promise(r => setTimeout(r, 600));

    bootScreen.style.opacity = 0;
    setTimeout(() => bootScreen.style.display = "none", 1200);
}

runBootSequence();

function addLine(text, cssClass = "") {
    const line = document.createElement("div");
    line.classList.add("console-line");
    if (cssClass) line.classList.add(cssClass);
    line.textContent = text;
    consoleBox.appendChild(line);
    consoleBox.scrollTop = consoleBox.scrollHeight;
}

async function typeLine(text, cssClass = "") {
    const line = document.createElement("div");
    line.classList.add("console-line");
    if (cssClass) line.classList.add(cssClass);

    consoleBox.appendChild(line);

    for (let char of text) {
        line.textContent += char;
        await new Promise(r => setTimeout(r, 15));
    }

    consoleBox.scrollTop = consoleBox.scrollHeight;
}

let corruptionLevel = 0;
let memoryEcho = "";

function applyMoodDrift(response) {
    corruptionLevel += 0.05;

    if (corruptionLevel > 0.3 && Math.random() < corruptionLevel) {
        response += " Ø";
    }
    if (corruptionLevel > 0.6 && Math.random() < corruptionLevel) {
        response = response.replace(/ /g, " — ");
    }
    return response;
}

function applyMemoryEcho(response) {
    if (memoryEcho && Math.random() < 0.3) {
        response += " (but earlier you said \"" + memoryEcho + "\")";
    }
    memoryEcho = response.slice(0, 20);
    return response;
}

function triggerGlitch() {
    glitchOverlay.style.opacity = 0.4;
    shakeWrapper.classList.add("shake");
    corruptionFlash.style.opacity = 1;

    setTimeout(() => {
        glitchOverlay.style.opacity = 0;
        shakeWrapper.classList.remove("shake");
        corruptionFlash.style.opacity = 0;
    }, 200);
}

function neonPulse() {
    const terminal = document.getElementById("terminal");
    terminal.classList.add("glow");
    setTimeout(() => terminal.classList.remove("glow"), 600);
}

inputBox.addEventListener("keydown", async (e) => {
    if (e.key === "Enter") {
        const userText = inputBox.value.trim();
        if (!userText) return;

        addLine("> " + userText, "persona");

        try {
            const response = await fetch("http://127.0.0.1:5000/process", {
                method: "POST",
                mode: "cors",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ text: userText })
            });

            const data = await response.json();
            let aiText = data.response;

            aiText = applyMoodDrift(aiText);
            aiText = applyMemoryEcho(aiText);

            let cssClass = "persona";
            if (aiText.includes("Ø") || aiText.includes("—")) {
                cssClass = "corrupted";
                triggerGlitch();
            } else if (aiText.length > 40) {
                cssClass = "hybrid";
            }

            neonPulse();

            await typeLine("ai: " + aiText, cssClass);

        } catch (err) {
            addLine("ai: [connection error]", "corrupted");
            console.error("FETCH ERROR:", err);
        }

        inputBox.value = "";
    }
});
