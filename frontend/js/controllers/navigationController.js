/**
 * Local LLM Studio - Navigation Controller
 * Standardizes single-page view switching and state management
 * Author: Habib Aliyu Yunus
 */

class NavigationController {
    constructor() {
        // Nav Items Map (Sidebar ID -> Target Section ID)
        this.navMap = {
            'navDashboard': 'dashboard',
            'navChat': 'chatArea',
            'navDocuments': 'documents',
            'navModels': 'models',
            'navLearning': 'learning',
            'navSettings': 'settings'
        };

        this.init();
    }

    init() {
        Object.keys(this.navMap).forEach(navId => {
            const navElement = document.getElementById(navId);
            if (navElement) {
                navElement.addEventListener('click', () => this.switchView(navId));
            }
        });

        // Dashboard quick action shortcut
        const dashNewChat = document.getElementById('dashboardNewChat');
        if (dashNewChat) {
            dashNewChat.addEventListener('click', () => this.switchView('navChat'));
        }
    }

    switchView(activeNavId) {
        // 1. Toggle Active States in Sidebar
        Object.keys(this.navMap).forEach(navId => {
            const el = document.getElementById(navId);
            if (el) el.classList.remove('active');
        });
        document.getElementById(activeNavId).classList.add('active');

        // 2. Switch Section Visibility smoothly
        const targetSectionId = this.navMap[activeNavId];
        Object.values(this.navMap).forEach(sectionId => {
            const section = document.getElementById(sectionId);
            if (section) {
                section.style.display = 'none';
                section.classList.remove('fade-in-view');
            }
        });

        const activeSection = document.getElementById(targetSectionId);
        if (activeSection) {
            // Check if it's the chat interface to adjust structural display flex
            activeSection.style.display = (targetSectionId === 'chatArea') ? 'flex' : 'block';
            activeSection.classList.add('fade-in-view');
        }
    }
}

document.addEventListener('DOMContentLoaded', () => {
    window.navigationController = new NavigationController();
});