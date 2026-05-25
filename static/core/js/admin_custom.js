// ============================================================
// EASY_DRIVE — CUSTOM ADMIN JAVASCRIPT
// ============================================================

document.addEventListener('DOMContentLoaded', function () {

    // -------------------------------------------------------
    // 1. Add Easy_Drive badge to admin header
    // -------------------------------------------------------
    const navbar = document.querySelector('.main-header.navbar');
    if (navbar) {
        const badge = document.createElement('span');
        badge.innerHTML = '🚗 Easy_Drive Admin Panel';
        badge.style.cssText = `
            color: rgba(255,255,255,0.6);
            font-size: 0.78rem;
            font-weight: 600;
            margin-left: 15px;
            letter-spacing: 0.5px;
        `;
        const navbarNav = navbar.querySelector('.navbar-nav');
        if (navbarNav) {
            navbarNav.insertAdjacentElement('afterend', badge);
        }
    }

    // -------------------------------------------------------
    // 2. Highlight unread messages in ContactMessage list
    // -------------------------------------------------------
    const rows = document.querySelectorAll('#result_list tbody tr');
    rows.forEach(function (row) {
        const cells = row.querySelectorAll('td');
        cells.forEach(function (cell) {
            if (cell.textContent.trim() === 'No' ||
                cell.textContent.trim() === 'False') {
                row.style.background = '#fff8e1';
                row.style.borderLeft = '4px solid #ffc107';
            }
        });
    });

    // -------------------------------------------------------
    // 3. Add tooltips to action buttons
    // -------------------------------------------------------
    const actionBtns = document.querySelectorAll('.submit-row input, .submit-row button');
    actionBtns.forEach(function (btn) {
        btn.style.borderRadius = '8px';
        btn.style.fontFamily = 'Poppins, sans-serif';
        btn.style.fontWeight = '600';
    });

    // -------------------------------------------------------
    // 4. Auto-refresh message count every 60 seconds
    // -------------------------------------------------------
    function updatePageTitle() {
        const originalTitle = document.title;
        document.title = '🚗 ' + originalTitle.replace('🚗 ', '');
    }
    updatePageTitle();

    // -------------------------------------------------------
    // 5. Add WhatsApp quick reply button in ContactMessage detail
    // -------------------------------------------------------
    const phoneField = document.querySelector('.field-phone .readonly');
    if (phoneField) {
        const phone = phoneField.textContent.trim();
        if (phone && phone !== '-') {
            const waBtn = document.createElement('a');
            waBtn.href = 'https://wa.me/' + phone.replace(/[^0-9]/g, '');
            waBtn.target = '_blank';
            waBtn.innerHTML = '💬 Reply on WhatsApp';
            waBtn.style.cssText = `
                display: inline-flex;
                align-items: center;
                background: linear-gradient(135deg, #25d366, #128c7e);
                color: white;
                padding: 8px 18px;
                border-radius: 50px;
                text-decoration: none;
                font-size: 0.82rem;
                font-weight: 700;
                margin-left: 10px;
                font-family: Poppins, sans-serif;
                transition: all 0.3s;
            `;
            phoneField.parentNode.appendChild(waBtn);
        }
    }

    // -------------------------------------------------------
    // 6. Smooth transitions for sidebar links
    // -------------------------------------------------------
    const sidebarLinks = document.querySelectorAll('.nav-sidebar .nav-link');
    sidebarLinks.forEach(function (link) {
        link.addEventListener('mouseenter', function () {
            this.style.transition = 'all 0.3s ease';
        });
    });

    // -------------------------------------------------------
    // 7. Add current time to footer
    // -------------------------------------------------------
    const footer = document.querySelector('.main-footer');
    if (footer) {
        const timeSpan = document.createElement('span');
        timeSpan.style.cssText = 'float: right; color: rgba(255,255,255,0.5); font-size: 0.78rem;';

        function updateTime() {
            const now = new Date();
            timeSpan.textContent = '🕐 ' + now.toLocaleTimeString();
        }
        updateTime();
        setInterval(updateTime, 1000);
        footer.appendChild(timeSpan);
    }
});