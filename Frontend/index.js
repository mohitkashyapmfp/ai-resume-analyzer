document.addEventListener('DOMContentLoaded', () => {
    const downloadReportBtn = document.getElementById("downloadReportBtn");

    const uploadBtn = document.getElementById('uploadBtn');
    const pdfInput = document.getElementById('pdfInput');
    const fileName = document.getElementById('fileName');

    const atsScore = document.getElementById('atsScore');
    const skillsList = document.getElementById('skillsList');
    const missingKeywords = document.getElementById('missingKeywords');
    const strengths = document.getElementById('strengths');
    const weaknesses = document.getElementById('weaknesses');
    const suggestions = document.getElementById('suggestions');
    const resumeText = document.getElementById('resumeText');
    

    pdfInput.addEventListener('change', () => {

        const file = pdfInput.files[0];

        if (!file) return;

        if (file.type !== 'application/pdf') {
            alert('Please select a valid PDF file');
            pdfInput.value = '';
            return;
        }

        fileName.textContent = `Selected: ${file.name}`;
    });

    uploadBtn.addEventListener('click', async () => {

        const file = pdfInput.files[0];

        if (!file) {
            alert('Please select a PDF file first');
            return;
        }

        try {

            uploadBtn.disabled = true;
            uploadBtn.textContent = "Analyzing...";

            const formData = new FormData();
            formData.append('file', file);

            const response = await fetch(
                'http://127.0.0.1:8000/upload',
                {
                    method: 'POST',
                    body: formData
                }
            );

            if (!response.ok) {
                throw new Error(`HTTP Error: ${response.status}`);
            }

            const data = await response.json();

            console.log("API Response:", data);

            // ATS SCORE
            const score = Number(data.ats_score || 0);

            atsScore.textContent = `${score}/100`;

            if (score >= 80) {
                atsScore.style.background = "#22c55e";
            }
            else if (score >= 60) {
                atsScore.style.background = "#f59e0b";
            }
            else {
                atsScore.style.background = "#ef4444";
            }

            // RESUME TEXT
            resumeText.textContent =
                data.text || "No text extracted.";

            // CLEAR OLD DATA
            skillsList.innerHTML = "";
            missingKeywords.innerHTML = "";
            strengths.innerHTML = "";
            weaknesses.innerHTML = "";
            suggestions.innerHTML = "";

            // SKILLS FOUND
            (data.skills_found || []).forEach(skill => {

                const li = document.createElement("li");
                li.textContent = skill;

                skillsList.appendChild(li);

            });

            // MISSING KEYWORDS
            (data.missing_keywords || []).forEach(keyword => {

                const li = document.createElement("li");
                li.textContent = keyword;

                missingKeywords.appendChild(li);

            });

            // STRENGTHS
            (data.strengths || []).forEach(item => {

                const li = document.createElement("li");
                li.textContent = item;

                strengths.appendChild(li);

            });

            // WEAKNESSES
            (data.weaknesses || []).forEach(item => {

                const li = document.createElement("li");
                li.textContent = item;

                weaknesses.appendChild(li);

            });

            // SUGGESTIONS
            (data.suggestions || []).forEach(item => {

                const li = document.createElement("li");
                li.textContent = item;

                suggestions.appendChild(li);

            });

        }
        catch (error) {

            console.error("Error:", error);

            alert("Failed to analyze resume. Check FastAPI server.");

        }
        finally {

            uploadBtn.disabled = false;
            uploadBtn.textContent = "Analyze Resume";

        }

    });

    downloadReportBtn.addEventListener(
    "click",
    async () => {

        const file =
            pdfInput.files[0];

        if (!file) {

            alert(
                "Please select a PDF first"
            );

            return;
        }

        try {

            const formData =
                new FormData();

            formData.append(
                "file",
                file
            );

            const response =
                await fetch(
                    "http://127.0.0.1:8000/download-report",
                    {
                        method: "POST",
                        body: formData
                    }
                );

            const blob =
                await response.blob();

            const url =
                window.URL.createObjectURL(
                    blob
                );

            const a =
                document.createElement("a");

            a.href = url;

            a.download =
                "Resume_Analysis_Report.pdf";

            document.body.appendChild(a);

            a.click();

            a.remove();

            window.URL.revokeObjectURL(
                url
            );

        }
        catch (error) {

            console.error(error);

            alert(
                "Failed to download report"
            );
        }
    }
);

});