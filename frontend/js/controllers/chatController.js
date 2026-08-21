/*
========================================================
Project     : Local LLM Studio
Author      : Habib Aliyu Yunus
Competition : Africa Deep Tech Laptop LLM Challenge 2026

Chat Controller (Unified Interface Entry Point Pipeline)
========================================================
*/

"use strict";

const ChatController = {
    /**
     * Core Controller Initialization
     */
    init() {
        console.log("chatController.js: Chat Controller Ready");
        this.initToolbarControls();
    },

    /* ==========================================
        TOOLBAR & STATE PERSISTENCE CONTROLS
    ========================================== */
    initToolbarControls() {
        const modelSelect = document.getElementById("modelSelect");
        const languageSelect = document.getElementById("languageSelect");
        const modeSelect = document.getElementById("modeSelect");
        const questionInput = document.getElementById("question") || document.getElementById("chatInput");

        const controls = [
            { el: modelSelect, key: "studio_selected_model" },
            { el: languageSelect, key: "studio_selected_language" },
            { el: modeSelect, key: "studio_selected_mode" }
        ];

        // Restore saved user selections from LocalStorage
        controls.forEach(({ el, key }) => {
            if (!el) return;
            const savedValue = localStorage.getItem(key);
            if (savedValue) {
                el.value = savedValue;
            }

            // Persist selection changes and trigger placeholder updates
            el.addEventListener("change", (e) => {
                localStorage.setItem(key, e.target.value);
                if (el === modeSelect) {
                    this.updateInputPlaceholder(e.target.value, questionInput);
                }
            });
        });

        // Set initial placeholder based on restored mode selection
        if (modeSelect && questionInput) {
            this.updateInputPlaceholder(modeSelect.value, questionInput);
        }
    },

    /**
     * Dynamically update input placeholder depending on operation mode
     */
    updateInputPlaceholder(mode, inputElement) {
        if (!inputElement) return;

        switch (mode) {
            case "code_breakdown":
                inputElement.placeholder = "Paste code snippet, function, or error log to analyze...";
                break;
            case "math":
                inputElement.placeholder = "Enter equation, calculus problem, or proof...";
                break;
            case "general":
            default:
                inputElement.placeholder = "Ask anything in your selected language...";
                break;
        }
    },

    /**
     * Helper to extract active toolbar configurations
     */
    getActiveChatConfig() {
        return {
            model: document.getElementById("modelSelect")?.value || "qwen2-math:1.5b",
            language: document.getElementById("languageSelect")?.value || "English",
            mode: document.getElementById("modeSelect")?.value || "general"
        };
    },

    /* ==========================================
        INTERFACE HOOK ALIASES FOR UI.JS
    ========================================== */
    send() {
        this.handleUserMessage();
    },

    sendMessage() {
        this.handleUserMessage();
    },

    /* ==========================================
        CORE DATA INGESTION & DISPATCH PIPELINE
    ========================================== */
    async handleUserMessage() {
        // Match the exact ID getter from UI.js ("question")
        const chatInput = document.getElementById("question") || document.getElementById("chatInput");
        if (!chatInput) return;

        const messageText = chatInput.value.trim();
        if (!messageText) return;

        // Retrieve current active configuration state
        const config = this.getActiveChatConfig();

        // 1. Render user message in UI layout via unified UI framework
        if (window.UI && typeof UI.addUserMessage === "function") {
            UI.addUserMessage(messageText);
        }
        
        // Clear input frame viewport
        chatInput.value = ""; 

        // 2. Render loading status via unified UI framework
        if (window.UI && typeof UI.showTyping === "function") {
            UI.showTyping();
        }

        try {
            // Resolve base URL safely from Config Engine or fallback to relative route
            const baseUrl = (window.CONFIG && window.CONFIG.API_BASE_URL) ? window.CONFIG.API_BASE_URL : "";
            const endpoint = `${baseUrl}/api/chat`;

            const response = await fetch(endpoint, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                },
                body: JSON.stringify({
                    message: messageText,
                    prompt: messageText,
                    model: config.model,
                    language: config.language,
                    mode: config.mode
                })
            });

            // Remove loading indicator placeholder
            if (window.UI && typeof UI.removeTyping === "function") {
                UI.removeTyping();
            }

            if (!response.ok) {
                const errorData = await response.json().catch(() => ({}));
                throw new Error(errorData.detail || `Server exception (Status code: ${response.status})`);
            }

            const data = await response.json();
            
            // 3. Render the valid LLM response back to user viewport
            const modelResponse = data.response || data.reply || data.message || data.answer;
            
            if (window.UI && typeof UI.addAIMessage === "function") {
                UI.addAIMessage(modelResponse);
            }

        } catch (error) {
            console.error("❌ [Chat Pipeline Exception Details]:", error);
            
            if (window.UI && typeof UI.removeTyping === "function") {
                UI.removeTyping();
            }
            
            if (window.UI && typeof UI.addAIMessage === "function") {
                UI.addAIMessage("❌ Unable to connect to your Local AI Backend. Verify your Python engine server status.");
            }
        }
    }
};

// Safe DOM initialization listener
document.addEventListener("DOMContentLoaded", () => {
    ChatController.init();
});

window.ChatController = ChatController;