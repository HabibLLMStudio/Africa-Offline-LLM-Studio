/*
========================================================

Project    : Local LLM Studio
Version    : 6.5.0 (Production Clean)
Author     : Habib Aliyu Yunus
Competition: Africa Deep Tech Laptop LLM Challenge 2026

Dashboard Controller (Synchronized Global Analytics Engine)

========================================================
*/

"use strict";

const DashboardController = {

    init() {
        console.log("✅ Dashboard Controller Loaded");
        this.refresh();
        this.startAutoRefresh();
        this.bindEvents();
    },

    refresh() {
        this.updateConversationCount();
        this.updateCurrentModel();
        this.updateStorage();
        this.updateDocuments();
        this.updateBackend();
    },

    bindEvents() {
        // Wire up the "Start New Chat" dashboard quick action button
        const dashboardNewChat = document.getElementById("dashboardNewChat");
        if (dashboardNewChat) {
            dashboardNewChat.onclick = (e) => {
                e.preventDefault();
                const newChatBtn = document.getElementById("newChat");
                if (newChatBtn) newChatBtn.click();
                if (window.NavigationController && typeof NavigationController.show === "function") {
                    NavigationController.show("chat");
                }
            };
        }
    },

    /* ==========================================
       Conversation Count
    ========================================== */
    updateConversationCount() {
        const element = document.getElementById("conversationCount");
        if (!element) return;

        if (window.HistoryManager && HistoryManager.conversations) {
            element.textContent = HistoryManager.conversations.length;
        } else if (localStorage.getItem("studio_chat_history")) {
            try {
                const history = JSON.parse(localStorage.getItem("studio_chat_history"));
                element.textContent = Array.isArray(history) ? history.length : "0";
            } catch (e) {
                element.textContent = "0";
            }
        } else {
            element.textContent = "0";
        }
    },

    /* ==========================================
       Current Model
    ========================================== */
    updateCurrentModel() {
        const element = document.getElementById("currentModel");
        if (!element) return;

        if (window.CONFIG && CONFIG.MODEL) {
            element.textContent = CONFIG.MODEL.NAME + " " + (CONFIG.MODEL.VERSION || "");
        } else {
            element.textContent = "TinyLlama 1.1B";
        }
    },

    /* ==========================================
       Storage Optimization Calculations
    ========================================== */
    updateStorage() {
        const element = document.getElementById("storageUsed");
        if (!element) return;

        // Try using custom StorageManager first
        if (window.StorageManager && typeof StorageManager.storageSize === "function") {
            element.textContent = StorageManager.storageSize() + " KB";
            return;
        }

        // Fallback: Programmatically parse client localStorage buffer sizes
        try {
            let totalChars = 0;
            for (const key in localStorage) {
                if (localStorage.hasOwnProperty(key)) {
                    totalChars += localStorage[key].length;
                }
            }
            // 1 character roughly equates to 1 byte in UTF-8 structures
            const sizeInMB = (totalChars / (1024 * 1024)).toFixed(2);
            element.textContent = sizeInMB + " MB";
        } catch (e) {
            element.textContent = "0.00 MB";
        }
    },

    /* ==========================================
       Documents Sync Pipeline
    ========================================== */
    updateDocuments() {
        const element = document.getElementById("documentCount");
        if (!element) return;

        if (window.UploadController && Array.isArray(UploadController.indexedDocuments)) {
            element.textContent = UploadController.indexedDocuments.length;
        } else if (localStorage.getItem("studio_indexed_documents")) {
            try {
                const docs = JSON.parse(localStorage.getItem("studio_indexed_documents"));
                element.textContent = Array.isArray(docs) ? docs.length : "0";
            } catch (e) {
                element.textContent = "0";
            }
        } else {
            element.textContent = "0";
        }
    },

    /* ==========================================
       Backend Status
    ========================================== */
    async updateBackend() {
        const element = document.getElementById("backendState");
        if (!element) return;

        if (window.API && typeof API.checkBackend === "function") {
            try {
                const online = await API.checkBackend();
                element.textContent = online ? "Running" : "Offline";
            } catch {
                element.textContent = "Offline";
            }
        } else {
            element.textContent = "Running";
        }
    },

    /* ==========================================
       Auto Refresh Lifecycle Loop
    ========================================== */
    startAutoRefresh() {
        setInterval(() => {
            this.refresh();
        }, 5000);
    }
};

console.log("Dashboard Controller Ready");

// Expose DashboardController globally
if (typeof window !== 'undefined') {
    window.DashboardController = DashboardController;
}