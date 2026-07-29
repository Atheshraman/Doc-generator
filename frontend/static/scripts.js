const generateBtn = document.getElementById("generate");
const copyBtn = document.getElementById("copy");
const downloadBtn = document.getElementById("download");
const preview = document.getElementById("preview");
const loading = document.getElementById("loading");
const fileInput = document.getElementById("codeFile");

if (copyBtn) copyBtn.disabled = true;
if (downloadBtn) downloadBtn.disabled = true;

let markdown = "";
let errorTimer = null;

const errorToast = document.createElement("div");
errorToast.hidden = true;
errorToast.style.cssText = `
    margin: 0 0 12px;
    padding: 10px 12px;
    border: 1px solid #fecaca;
    background: #fef2f2;
    color: #b91c1c;
    border-radius: 10px;
    font-size: 14px;
`;

if (preview?.parentElement) {
    preview.parentElement.insertBefore(errorToast, preview);
} else {
    document.body.appendChild(errorToast);
}

function showError(message) {
    errorToast.textContent = message;
    errorToast.hidden = false;

    clearTimeout(errorTimer);
    errorTimer = setTimeout(() => {
        errorToast.hidden = true;
    }, 2500);
}

function renderPreview(content, isError = false) {
    if (!preview) return;

    preview.style.color = isError ? "#b91c1c" : "";
    preview.textContent = content;

    if (!isError && window.marked && preview.tagName !== "TEXTAREA" && preview.tagName !== "INPUT") {
        preview.innerHTML = marked.parse(content);
    }
}

fileInput?.addEventListener("change", () => {
    if (fileInput.files.length > 0) {
        renderPreview(`Selected file: ${fileInput.files[0].name}`, false);
    } else {
        renderPreview("No file selected.", true);
    }
});


generateBtn?.addEventListener("click", async () => {
    const fileInput = document.getElementById("codeFile");
    const file = fileInput?.files[0];

    if (!file) {
        showError("Please select a Python (.py) file.");
        renderPreview("Please select a Python (.py) file.", true);
        return;
    }

    if (!file.name.endsWith(".py")) {
        showError("Only Python (.py) files are supported.");
        renderPreview("Only Python (.py) files are supported.", true);
        return;
    }

    const formData = new FormData();
    formData.append("file", file);
    if (loading) loading.hidden = false;
    if (preview) preview.style.display = "block";

    generateBtn.disabled = true;
    copyBtn.disabled = true;
    downloadBtn.disabled = true;

    try {
        const API =
                "https://doc-generator-gbvq.onrender.com";

        const response = await fetch(`${API}/generate`, {
                method: "POST",
                body: formData
            });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Failed to generate documentation.");
        }

        markdown = data.markdown;
        renderPreview(markdown);

    } catch (error) {
        markdown = "";
        showError(error.message);
        renderPreview("Error: " + error.message, true);
    } finally {
        if (loading) loading.hidden = true;

        generateBtn.disabled = false;
        copyBtn.disabled = !markdown;
        downloadBtn.disabled = !markdown;
    }
});

copyBtn?.addEventListener("click", async () => {
    if (!markdown) return;

    try {
        await navigator.clipboard.writeText(markdown);
        copyBtn.innerText = "✅ Copied";
        setTimeout(() => {
            copyBtn.innerText = "📋 Copy";
        }, 1500);
    } catch {
        showError("Unable to copy to clipboard.");
    }
});

downloadBtn?.addEventListener("click", () => {
    if (!markdown) return;

    const blob = new Blob([markdown], { type: "text/markdown" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");

    a.href = url;
    a.download = "README.md";

    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);

    URL.revokeObjectURL(url);
});
