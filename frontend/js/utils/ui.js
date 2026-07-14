/*
========================================================

Project    : Local LLM Studio
Version    : 6.0.0 (Production Clean - Optimized)
Author     : Habib Aliyu Yunus
Competition: Africa Deep Tech Laptop LLM Challenge 2026

Professional UI Manager (Optimized Element Lifecycle)

========================================================
*/

"use strict";

const UI = {
    // Dynamic structural getters to eliminate null-state races
    get chatBox() { return document.getElementById("chatBox"); },
    get questionInput() { return document.getElementById("question"); },
    get sendButton() { return document.getElementById("sendButton"); },
    get newChatButton() { return document.getElementById("newChat"); },
    get dashboard() { return document.getElementById("dashboard"); },
    get chatArea() { return document.getElementById("chatArea"); },
    get learningArea() { return document.getElementById("learningArea") || document.querySelector(".learning-panel-container"); },

    /* ==========================================
       INITIALIZE UI
    ========================================== */
    init() {
        console.log("[UI Manager] Interface DOM nodes successfully mapped.");
        this.loadTheme();
    },

    /* ==========================================
       VIEW NAVIGATION SYSTEM
    ========================================== */
    showDashboard() {
        this._switchView("dashboard");
    },

    showChat() {
        this._switchView("chat");
        if (this.questionInput) this.questionInput.focus();
    },

    showLearning() {
        this._switchView("learning");
        // Fire custom event to notify learningController that its DOM is visible and ready
        document.dispatchEvent(new CustomEvent("learningViewLoaded"));
    },

    /**
     * Internal utility to toggle display states safely
     * @param {'dashboard' | 'chat' | 'learning'} view 
     */
    _switchView(view) {
        if (this.dashboard) this.dashboard.style.display = view === "dashboard" ? "block" : "none";
        if (this.chatArea) this.chatArea.style.display = view === "chat" ? "flex" : "none";
        if (this.learningArea) this.learningArea.style.display = view === "learning" ? "block" : "none";
    },

    /* ==========================================
       USER MESSAGE
    ========================================== */
    addUserMessage(message) {
        if (!this.chatBox) return;

        const div = document.createElement("div");
        div.className = "user-message";
        div.textContent = message;

        this.chatBox.appendChild(div);
        this.scrollBottom();
    },

    /* ==========================================
       AI MESSAGE
    ========================================== */
    addAIMessage(message) {
        if (!this.chatBox) return;

        const div = document.createElement("div");
        div.className = "ai-message";
        div.textContent = message;

        this.chatBox.appendChild(div);
        this.scrollBottom();
    },

    /* ==========================================
       SHOW TYPING
    ========================================== */
    showTyping() {
        this.removeTyping();
        if (!this.chatBox) return;

        const div = document.createElement("div");
        div.className = "ai-message";
        div.id = "typing";
        div.innerHTML = "🤖 Thinking...";

        this.chatBox.appendChild(div);
        this.scrollBottom();
    },

    /* ==========================================
       REMOVE TYPING
    ========================================== */
    removeTyping() {
        const typing = document.getElementById("typing");
        if (typing) {
            typing.remove();
        }
    },

    /* ==========================================
       CLEAR CHAT
    ========================================== */
    clearChat() {
        if (!this.chatBox) return;

        this.chatBox.innerHTML = `
            <div class="welcome">
                <h1>
                    🤖 Local LLM Studio <br>
                    By Habib A Yunus
                </h1>
                <p>
                    Ask anything about programming, mathematics, science, engineering, or education.
                    Your AI runs completely offline.
                </p>
            </div>
        `;

        if (this.questionInput) {
            this.questionInput.value = "";
            this.questionInput.focus();
        }
    },

    /* ==========================================
       AUTO SCROLL
    ========================================== */
    scrollBottom() {
        if (!this.chatBox) return;
        this.chatBox.scrollTop = this.chatBox.scrollHeight;
    },

    /* ==========================================
       THEME MANAGEMENT
    ========================================== */
    toggleTheme() {
        document.body.classList.toggle("dark-mode");
        const theme = document.body.classList.contains("dark-mode") ? "dark" : "light";
        
        if (window.StorageManager && typeof StorageManager.saveTheme === "function") {
            StorageManager.saveTheme(theme);
        }
    },

    loadTheme() {
        if (window.StorageManager && typeof StorageManager.loadTheme === "function") {
            const theme = StorageManager.loadTheme();
            if (theme === "dark") {
                document.body.classList.add("dark-mode");
            }
        }
    },

    /* ==========================================
       NOTIFICATION
    ========================================== */
    notify(message) {
        console.log(`[UI Notification]: ${message}`);
    }
};

// Instantly expose UI to the global window scope execution pool
window.UI = UI;

document.addEventListener("DOMContentLoaded", () => {
    UI.init();
    console.log("✅ UI Manager Fully Initialized and Bound.");
});

/**
 * Formats mixed text payloads into rich HTML containing code syntax and formatted Math symbols
 * @param {string} rawText 
 * @returns {string} Safe HTML Output
 */
function formatAIResponse(rawText) {
    if (!rawText) return '';

    // 1. Parse LaTeX Blocks ($$...$$ for blocks, $...$ for inline formulas)
    let processedText = rawText
        .replace(/\$\$(.+?)\$\$/g, (match, equation) => {
            try { return `<div class="math-block">${katex.renderToString(equation, { displayMode: true })}</div>`; }
            catch (e) { return match; }
        })
        .replace(/\$(.+?)\$/g, (match, equation) => {
            try { return `<span class="math-inline">${katex.renderToString(equation, { displayMode: false })}</span>`; }
            catch (e) { return match; }
        });

    // 2. Parse Standard Markdown blocks safely via marked
    if (typeof marked !== 'undefined') {
        return marked.parse(processedText);
    }

    return processedText;
}