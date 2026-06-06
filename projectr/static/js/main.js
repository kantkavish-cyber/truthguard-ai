document.addEventListener('DOMContentLoaded', () => {
    const themeToggleBtn = document.getElementById('theme-toggle');
    const htmlElement = document.documentElement;
    const themeIcon = themeToggleBtn.querySelector('i');

    // Check for saved theme preference or system preference
    const savedTheme = localStorage.getItem('theme');
    const systemPrefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;

    if (savedTheme) {
        htmlElement.setAttribute('data-theme', savedTheme);
        updateIcon(savedTheme);
    } else if (systemPrefersDark) {
        htmlElement.setAttribute('data-theme', 'dark');
        updateIcon('dark');
    }

    themeToggleBtn.addEventListener('click', () => {
        const currentTheme = htmlElement.getAttribute('data-theme');
        const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
        
        htmlElement.setAttribute('data-theme', newTheme);
        localStorage.setItem('theme', newTheme);
        updateIcon(newTheme);
    });

    function updateIcon(theme) {
        if (theme === 'dark') {
            themeIcon.classList.remove('fa-moon');
            themeIcon.classList.add('fa-sun');
        } else {
            themeIcon.classList.remove('fa-sun');
            themeIcon.classList.add('fa-moon');
        }
    }

    // Meter animation if it exists on the page
    const meterFill = document.querySelector('.meter-fill');
    if (meterFill) {
        const score = parseFloat(meterFill.getAttribute('data-score'));
        // Initial width 0, then animate to score
        meterFill.style.width = '0%';
        setTimeout(() => {
            meterFill.style.width = `${score}%`;
            
            // Adjust gradient colors based on fake/real
            const label = meterFill.getAttribute('data-label');
            if(label === 'Fake News') {
                meterFill.style.background = `linear-gradient(90deg, #ef4444 0%, #ef4444 ${score}%, transparent ${score}%)`;
            } else {
                meterFill.style.background = `linear-gradient(90deg, #22c55e 0%, #22c55e ${score}%, transparent ${score}%)`;
            }
        }, 300);
    }
});
