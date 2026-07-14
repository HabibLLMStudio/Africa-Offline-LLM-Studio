/*
========================================================

Project     : Local LLM Studio
Version     : 6.0.0 (Production Clean)
Author      : Habib Aliyu Yunus
Competition : Africa Deep Tech Laptop LLM Challenge 2026

Professional Chat Controller (Production Ready - Fixed UI Sync Bug)

========================================================
*/

"use strict";

const ChatController = {
    isSending: false,

    init() {
        console.log("✅ Chat Controller Initialized and Listening.");
    },

    /**
     * Sends the user's question to the Local LLM API backend.
     * @param {string|null} question - Optional hardcoded question string.
     */
    async send(question = null) {
        // 1. Prevent concurrent rapid clicks / double submission
        if (this.isSending) {
            console.warn("[ChatController] Blocked duplicate message transmission request.");
            return;
        }

        // 2. Resolve target question from input if not passed explicitly
        const uiMap = window.UI || {};
        if (!question && uiMap.questionInput) {
            question = uiMap.questionInput.value.trim();
        }

        // 3. Fail silently if message space is completely empty
        if (!question) return;

        try {
            // Set sending guard lock state
            this.isSending = true;

            // 4. Update UI dynamically for the User Message
            if (typeof uiMap.showChat === "function") uiMap.showChat();
            if (typeof uiMap.addUserMessage === "function") uiMap.addUserMessage(question);
            
            // 5. Append interaction state to Local Storage History safely
            if (window.HistoryManager && typeof HistoryManager.addMessage === "function") {
                try {
                    HistoryManager.addMessage("user", question);
                } catch (histError) {
                    console.error("[ChatController] HistoryManager user log error:", histError);
                }
            }

            // 6. Reset Input textarea & activate processing animations
            if (uiMap.questionInput) uiMap.questionInput.value = "";
            if (typeof uiMap.showTyping === "function") uiMap.showTyping();

            console.log(`[ChatController] Dispatching prompt payload to Local API Backend...`);

            // 7. Request execution handoff to Backend
            let response = null;
            const apiEngine = window.API || {};
            
            if (typeof apiEngine.ask === "function") {
                response = await apiEngine.ask(question);
            } else {
                throw new Error("API module or API.ask handler is undefined on global scope.");
            }
            
            console.log("[ChatController] Received payload reply from API:", response);

            // 8. Demolish typing placeholder once response lands
            if (typeof uiMap.removeTyping === "function") uiMap.removeTyping();

            // 9. Safely extract AI content block mapping keys (Handles both object or string returns)
            let answer = "No response received from the model.";
            if (response) {
                if (typeof response === "string") {
                    answer = response;
                } else if (response.answer) {
                    answer = response.answer;
                } else if (response.message) {
                    answer = response.message;
                } else if (typeof response === "object") {
                    answer = JSON.stringify(response);
                }
            }

            // 10. Update UI text block container with model reply
            if (typeof uiMap.addAIMessage === "function") {
                uiMap.addAIMessage(answer);
            }

            // 11. Log systemic assistant state history
            if (window.HistoryManager && typeof HistoryManager.addMessage === "function") {
                try {
                    HistoryManager.addMessage("assistant", answer);
                } catch (histError) {
                    console.error("[ChatController] HistoryManager assistant log error:", histError);
                }
            }

        } catch (error) {
            console.error("[ChatController Critical Failure]:", error);
            
            // Clean up visual states gracefully on system exceptions
            if (typeof uiMap.removeTyping === "function") uiMap.removeTyping();
            if (typeof uiMap.addAIMessage === "function") {
                uiMap.addAIMessage("❌ Unable to connect to your Local AI Backend. Verify your Python engine server status.");
            }
            
        } finally {
            // Drop thread locks cleanly 
            this.isSending = false;
        }
    },

    clear() {
        console.log("🆕 Initializing New Conversation Workspace...");
        if (window.HistoryManager) {
            HistoryManager.newConversation();
        }
    },

    stop() {
        this.isSending = false;
        const uiMap = window.UI || {};
        if (typeof uiMap.removeTyping === "function") uiMap.removeTyping();
        console.log("🛑 Inference stream generation cycle stopped by user selection.");
    }
};

// Global scope attachment
window.ChatController = ChatController;
console.log("Chat Controller Ready");