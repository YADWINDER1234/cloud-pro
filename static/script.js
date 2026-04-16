/**
 * Smart Portfolio Selector - Simplified JavaScript
 * Direct and robust implementation
 */

class PortfolioMatcher {
    constructor() {
        console.log('[INIT] Starting PortfolioMatcher');
        this.init();
    }

    init() {
        console.log('[INIT] init() called');
        
        // Cache DOM elements
        this.jobDescInput = document.getElementById('job-description');
        this.charCount = document.getElementById('char-count');
        this.charLimit = document.getElementById('char-limit');
        this.matchBtn = document.getElementById('match-btn');
        this.loadingContainer = document.getElementById('loading-container');
        this.resultsSection = document.getElementById('results-section');
        this.candidatesContainer = document.getElementById('candidates-container');
        this.analyzerSection = document.getElementById('analyzer-section');
        this.detectedSkills = document.getElementById('detected-skills');
        this.jdSkillCount = document.getElementById('jd-skill-count');
        this.noResults = document.getElementById('no-results');
        this.downloadPdfBtn = document.getElementById('download-pdf-btn');
        this.chartContainer = document.getElementById('chart-container');
        this.themeToggle = document.querySelector('.theme-toggle');

        console.log('[INIT] DOM elements:', {
            jobDescInput: !!this.jobDescInput,
            charCount: !!this.charCount,
            matchBtn: !!this.matchBtn,
            loadingContainer: !!this.loadingContainer,
            resultsSection: !!this.resultsSection,
            candidatesContainer: !!this.candidatesContainer
        });

        // Attach event listeners
        if (this.jobDescInput) {
            this.jobDescInput.addEventListener('input', (e) => this.updateCharCount(e));
            console.log('[INIT] Character counter listener attached');
        }

        if (this.matchBtn) {
            this.matchBtn.addEventListener('click', () => this.findMatch());
            console.log('[INIT] Match button listener attached');
        }

        if (this.downloadPdfBtn) {
            this.downloadPdfBtn.addEventListener('click', () => this.downloadPDF());
        }

        if (this.themeToggle) {
            this.themeToggle.addEventListener('click', () => this.toggleTheme());
        }

        console.log('[INIT] PortfolioMatcher initialized successfully');
    }

    updateCharCount(e) {
        const count = e.target.value.length;
        console.log('[CHAR] Character count:', count);
        
        if (this.charCount) {
            this.charCount.textContent = count;
        }
        if (this.charLimit) {
            this.charLimit.textContent = '2000';
        }
    }

    async findMatch() {
        console.log('[MATCH] findMatch() called');
        
        if (!this.jobDescInput) {
            alert('Job description input not found');
            return;
        }

        const jobDesc = this.jobDescInput.value.trim();
        console.log('[MATCH] Job description length:', jobDesc.length);

        if (!jobDesc) {
            alert('Please enter a job description');
            return;
        }

        // Show loading
        this.showLoading();

        try {
            console.log('[MATCH] Sending request to /match endpoint');
            
            const response = await fetch('/match', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    job_description: jobDesc,
                    min_10th: 0,
                    min_12th: 0
                })
            });

            console.log('[MATCH] Response status:', response.status);

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            console.log('[MATCH] Received data:', data);

            if (data.error) {
                alert('Error: ' + data.error);
                this.hideLoading();
                return;
            }

            const candidates = data.candidates || [];
            const jdSkills = data.jd_skills || [];

            console.log('[MATCH] Got', candidates.length, 'candidates');
            console.log('[MATCH] Got', jdSkills.length, 'JD skills');

            // Display only the best candidate
            this.displayResults(candidates, jdSkills);

        } catch (error) {
            console.error('[MATCH] Error:', error);
            alert('Error: ' + error.message);
            this.hideLoading();
        }
    }

    showLoading() {
        console.log('[LOADING] Showing loading animation');
        if (this.loadingContainer) {
            this.loadingContainer.style.display = 'flex';
        }
        if (this.resultsSection) {
            this.resultsSection.style.display = 'none';
        }
        if (this.analyzerSection) {
            this.analyzerSection.style.display = 'none';
        }
        
        // Animate loading steps
        setTimeout(() => this.animateSteps(), 500);
    }

    hideLoading() {
        console.log('[LOADING] Hiding loading animation');
        if (this.loadingContainer) {
            this.loadingContainer.style.display = 'none';
        }
    }

    animateSteps() {
        const steps = document.querySelectorAll('.step');
        if (steps.length === 0) return;

        steps.forEach(s => s.classList.remove('active'));
        
        let currentStep = 0;
        const interval = setInterval(() => {
            if (currentStep < steps.length) {
                steps[currentStep].classList.add('active');
                currentStep++;
            } else {
                clearInterval(interval);
            }
        }, 600);
    }

    displayResults(candidates, jdSkills) {
        console.log('[DISPLAY] displayResults called');
        
        this.hideLoading();

        // Show sections
        if (this.resultsSection) {
            this.resultsSection.style.display = 'block';
        }
        if (this.analyzerSection) {
            this.analyzerSection.style.display = 'block';
        }

        // Show download button
        if (this.downloadPdfBtn && candidates.length > 0) {
            this.downloadPdfBtn.style.display = 'inline-flex';
        }

        // Display JD Skills
        this.displayJDSkills(jdSkills);

        // Clear previous results
        if (this.candidatesContainer) {
            this.candidatesContainer.innerHTML = '';
        }

        if (candidates.length === 0) {
            if (this.noResults) {
                this.noResults.style.display = 'block';
            }
            return;
        }

        // Display only the top 1 candidate
        const topCandidate = candidates[0];
        console.log('[DISPLAY] Showing top candidate:', topCandidate.name);
        
        const card = this.createCandidateCard(topCandidate);
        if (this.candidatesContainer) {
            this.candidatesContainer.appendChild(card);
        }

        // Scroll to results
        setTimeout(() => {
            if (this.resultsSection) {
                this.resultsSection.scrollIntoView({ behavior: 'smooth' });
            }
        }, 300);
    }

    displayJDSkills(skills) {
        console.log('[DISPLAY] Displaying', skills.length, 'JD skills');
        
        if (this.jdSkillCount) {
            this.jdSkillCount.textContent = skills.length;
        }

        if (this.detectedSkills) {
            this.detectedSkills.innerHTML = '';
            skills.forEach((skill, index) => {
                const tag = document.createElement('span');
                tag.className = 'skill-tag';
                tag.textContent = skill;
                tag.style.setProperty('--index', index);
                this.detectedSkills.appendChild(tag);
            });
        }
    }

    createCandidateCard(candidate) {
        const card = document.createElement('div');
        card.className = 'candidate-card';

        const matchedCount = candidate.matched_skills.length;
        const totalSkills = candidate.all_skills.length;

        const skillsTags = candidate.matched_skills
            .map(skill => `<span class="skill-tag matched">${skill}</span>`)
            .join('');

        const allSkillsTags = candidate.all_skills
            .map(skill => `<span class="skill-tag">${skill}</span>`)
            .join('');

        const certifications = candidate.certifications
            .map(cert => `<div class="certification-item">✓ ${cert}</div>`)
            .join('');

        const experience = Array.isArray(candidate.experience) 
            ? candidate.experience.join(', ') 
            : (candidate.experience || 'Not specified');

        const badgeEmoji = '🏆';

        card.innerHTML = `
            <div class="card-wrapper">
                <div class="card-top">
                    <div class="card-info">
                        <div class="candidate-badge">${badgeEmoji}</div>
                        <div class="candidate-details">
                            <h3 class="candidate-name">${candidate.name}</h3>
                            <p class="candidate-match">Perfect Match: <span class="match-percentage">${candidate.score}%</span></p>
                        </div>
                    </div>
                    <div class="score-circle">
                        <svg viewBox="0 0 100 100" style="width: 120px; height: 120px;">
                            <circle cx="50" cy="50" r="45" fill="none" stroke="rgba(99, 102, 241, 0.1)" stroke-width="8"></circle>
                            <circle cx="50" cy="50" r="45" fill="none" stroke="#6366f1" stroke-width="8" 
                                stroke-dasharray="${283.27}" 
                                stroke-dashoffset="${283.27 - (candidate.score / 100) * 283.27}"
                                style="transition: stroke-dashoffset 1s ease;"></circle>
                        </svg>
                        <div class="score-text">
                            <span class="score-number">${candidate.score}%</span>
                        </div>
                    </div>
                </div>

                <div class="card-middle">
                    <div class="progress-section">
                        <label>Overall Compatibility</label>
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: ${candidate.score}%;"></div>
                        </div>
                    </div>

                    <div class="skills-grid">
                        <div class="skill-section">
                            <h4>Matched Skills (${matchedCount}/${totalSkills})</h4>
                            <div class="matched-skills">${skillsTags || '<p>No skills matched</p>'}</div>
                        </div>

                        <div class="skill-section">
                            <h4>All Skills</h4>
                            <div class="all-skills">${allSkillsTags || '<p>No skills listed</p>'}</div>
                        </div>
                    </div>
                </div>

                <div class="card-bottom">
                    ${certifications ? `
                    <div class="info-section">
                        <h4>Certifications</h4>
                        <div class="certifications-list">${certifications}</div>
                    </div>
                    ` : ''}

                    <div class="info-section">
                        <h4>Experience</h4>
                        <p class="experience-text">${experience}</p>
                    </div>
                </div>
            </div>
        `;

        return card;
    }

    downloadPDF() {
        console.log('[PDF] Generating PDF report');
        
        if (!this.downloadPdfBtn) {
            alert('Download button not found');
            return;
        }

        // Get candidate data
        const candidates = this.state.candidates || [];
        const jdSkills = this.state.jdSkills || [];

        if (candidates.length === 0) {
            alert('No candidates to download');
            return;
        }

        const candidate = candidates[0];

        // Create HTML content for PDF
        const htmlContent = `
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <title>Portfolio Match Report</title>
                <style>
                    body { font-family: Arial, sans-serif; color: #333; }
                    .header { background: linear-gradient(135deg, #6366f1, #06b6d4); color: white; padding: 30px; border-radius: 8px; margin-bottom: 30px; }
                    .header h1 { margin: 0; font-size: 28px; }
                    .header p { margin: 5px 0 0 0; font-size: 14px; opacity: 0.9; }
                    .section { margin-bottom: 30px; }
                    .section h2 { color: #6366f1; border-bottom: 2px solid #6366f1; padding-bottom: 10px; font-size: 18px; }
                    .candidate-info { background: #f8f9fa; padding: 20px; border-radius: 8px; margin-bottom: 20px; }
                    .info-row { display: flex; justify-content: space-between; margin: 10px 0; }
                    .info-label { font-weight: bold; color: #6366f1; min-width: 150px; }
                    .score { font-size: 24px; font-weight: bold; color: #6366f1; }
                    .skills-row { display: flex; gap: 20px; margin-bottom: 20px; }
                    .skill-column { flex: 1; }
                    .skill-list { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
                    .skill-tag { background: #6366f1; color: white; padding: 6px 12px; border-radius: 20px; font-size: 12px; }
                    .skill-tag.matched { background: #10b981; }
                    .cert-list { list-style: none; padding: 0; margin-top: 10px; }
                    .cert-list li { padding: 8px; background: #f0f9ff; margin: 5px 0; border-left: 4px solid #6366f1; }
                    .footer { margin-top: 40px; padding-top: 20px; border-top: 1px solid #ddd; text-align: center; color: #666; font-size: 12px; }
                </style>
            </head>
            <body>
                <div class="header">
                    <h1>Portfolio Match Report</h1>
                    <p>Generated on ${new Date().toLocaleDateString()}</p>
                </div>

                <div class="section">
                    <h2>🏆 Best Candidate Match</h2>
                    <div class="candidate-info">
                        <div class="info-row">
                            <span class="info-label">Name:</span>
                            <span><strong>${candidate.name}</strong></span>
                        </div>
                        <div class="info-row">
                            <span class="info-label">Match Score:</span>
                            <span class="score">${candidate.score}%</span>
                        </div>
                        <div class="info-row">
                            <span class="info-label">Matched Skills:</span>
                            <span>${candidate.matched_skills.length} / ${candidate.all_skills.length}</span>
                        </div>
                    </div>
                </div>

                <div class="section">
                    <h2>📋 Job Description Keywords</h2>
                    <div class="skill-list">
                        ${jdSkills.map(skill => `<div class="skill-tag">${skill}</div>`).join('')}
                    </div>
                </div>

                <div class="section">
                    <h2>🎯 Skills Analysis</h2>
                    <div class="skills-row">
                        <div class="skill-column">
                            <h3>Matched Skills</h3>
                            <div class="skill-list">
                                ${candidate.matched_skills.map(skill => `<div class="skill-tag matched">${skill}</div>`).join('')}
                            </div>
                        </div>
                        <div class="skill-column">
                            <h3>All Skills</h3>
                            <div class="skill-list">
                                ${candidate.all_skills.map(skill => `<div class="skill-tag">${skill}</div>`).join('')}
                            </div>
                        </div>
                    </div>
                </div>

                ${candidate.certifications && candidate.certifications.length > 0 ? `
                <div class="section">
                    <h2>🎓 Certifications</h2>
                    <ul class="cert-list">
                        ${candidate.certifications.map(cert => `<li>✓ ${cert}</li>`).join('')}
                    </ul>
                </div>
                ` : ''}

                <div class="section">
                    <h2>💼 Experience</h2>
                    <p>${Array.isArray(candidate.experience) ? candidate.experience.join(', ') : candidate.experience}</p>
                </div>

                <div class="footer">
                    <p>Smart Portfolio Selector - Intelligent Candidate Matching System</p>
                </div>
            </body>
            </html>
        `;

        // Create blob and download
        try {
            const blob = new Blob([htmlContent], { type: 'text/html' });
            const url = window.URL.createObjectURL(blob);
            const link = document.createElement('a');
            link.href = url;
            link.download = `portfolio-match-${candidate.name.replace(/\s+/g, '-')}-${new Date().getTime()}.html`;
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
            window.URL.revokeObjectURL(url);
            
            console.log('[PDF] Report downloaded successfully');
            alert('Report downloaded successfully!');
        } catch (error) {
            console.error('[PDF] Error downloading:', error);
            alert('Error downloading report: ' + error.message);
        }
    }

    toggleTheme() {
        console.log('[THEME] Toggling theme');
        document.body.classList.toggle('light-theme');
    }
}

// Initialize when DOM is ready
console.log('[MAIN] Script loaded');

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => {
        console.log('[MAIN] DOMContentLoaded fired');
        new PortfolioMatcher();
    });
} else {
    console.log('[MAIN] DOM already loaded');
    new PortfolioMatcher();
}
