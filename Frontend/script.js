document.addEventListener('DOMContentLoaded', () => {
    // Page elements
    const homePage = document.getElementById('home-page');
    const cipPage = document.getElementById('cip-page');
    const ptetPage = document.getElementById('ptet-page');

    // Navigation buttons
    const goToCipButton = document.getElementById('goToCip');
    const goToPtetButton = document.getElementById('goToPtet');
    const backButtons = document.querySelectorAll('.back-button');

    // Form elements
    const cipForm = document.getElementById('cip-form');
    const ptetForm = document.getElementById('ptet-form');

    // API URL
    const API_BASE_URL = 'http://127.0.0.1:5000/api';

    // --- Page Navigation Logic ---
    function showPage(pageToShow) {
        document.querySelectorAll('.page').forEach(page => {
            page.classList.remove('active');
        });
        pageToShow.classList.add('active');
    }

    goToCipButton.addEventListener('click', () => showPage(cipPage));
    goToPtetButton.addEventListener('click', () => showPage(ptetPage));
    backButtons.forEach(button => {
        button.addEventListener('click', () => showPage(homePage));
    });

    // --- Dynamic Colors ---
    const colors = ['#00aaff', '#ff00ff', '#00ffaa', '#ffaa00', '#aa00ff'];
    let colorIndex = 0;
    setInterval(() => {
        colorIndex = (colorIndex + 1) % colors.length;
        document.documentElement.style.setProperty('--primary-color', colors[colorIndex]);
    }, 3000);

    // --- API Call Logic (Existing) ---
    cipForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const resourceName = document.getElementById('resource-name').value;
        const provider = document.getElementById('provider-select').value;
        const responseDiv = document.getElementById('cip-response');
        responseDiv.innerText = 'Processing...';

        try {
            const response = await fetch(`${API_BASE_URL}/cip/deploy`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ resource_name: resourceName, provider: provider })
            });
            const result = await response.json();
            responseDiv.innerText = `Status: ${result.status}\nMessage: ${result.message}`;
        } catch (error) {
            responseDiv.innerText = `Error: Could not connect to the API. Make sure the backend is running.`;
        }
    });

    ptetForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const email = document.getElementById('target-email').value;
        const role = document.getElementById('role-select').value;
        const responseDiv = document.getElementById('ptet-response');
        responseDiv.innerText = 'Processing...';

        try {
            const response = await fetch(`${API_BASE_URL}/ptet/launch`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email: email, role: role })
            });
            const result = await response.json();
            responseDiv.innerText = `Status: ${result.status}\nMessage: ${result.message}`;
        } catch (error) {
            responseDiv.innerText = `Error: Could not connect to the API. Make sure the backend is running.`;
        }
    });

});
