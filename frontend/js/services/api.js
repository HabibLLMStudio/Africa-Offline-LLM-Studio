/*
========================================================

Project     : Local LLM Studio
Version     : 6.0.0 (Production Clean)
Author      : Habib Aliyu Yunus
Competition : Africa Deep Tech Laptop LLM Challenge 2026

API Manager (Fixed Identifier Collision Error)

========================================================
*/

"use strict";

console.log("API FILE STARTED");

const API = {

    /* ==========================================
       GENERIC REQUEST HANDLER
    ========================================== */
    async request(endpoint, options = {}) {
        // Safely pull from the globally loaded CONFIG file
        const baseUrl = window.CONFIG?.API?.BASE_URL || "http://127.0.0.1:8000";
        const url = baseUrl + endpoint;
        
        const controller = new AbortController();
        const timeout = options.timeout || 60000; // 60s window for heavy offline LLM computation

        const timer = setTimeout(() => controller.abort(), timeout);

        try {
            console.log(`[API Request] Target: ${url}`);

            const response = await fetch(url, {
                method: options.method || "GET",
                headers: options.headers || {},
                signal: controller.signal
            });

            clearTimeout(timer);

            if (!response.ok) {
                throw new Error(`Server Error (${response.status}) - ${response.statusText}`);
            }

            return await response.json();

        } catch (error) {
            clearTimeout(timer);
            console.error(`[API Network Error on ${endpoint}]:`, error);
            throw error;
        }
    },

    /* ==========================================
       ASK AI (GET Parameter Alignment)
    ========================================== */
    async ask(question) {
        try {
            const cleanQuestion = encodeURIComponent(question);
            // Safely fall back to '/ask' if your config file uses a different string key
            const askEndpoint = window.CONFIG?.API?.ASK_ENDPOINT || "/ask";
            const endpoint = `${askEndpoint}?question=${cleanQuestion}`;
            
            console.log("[API.ask] Dispatched GET Request String Payload Parameters:", question);

            const result = await this.request(endpoint, {
                method: "GET"
            });

            console.log("[API.ask] Result Received Successfully:", result);
            return result;

        } catch (error) {
            console.error("[API.ask Pipeline Execution Crash]:", error);
            throw error;
        }
    },

    /* ==========================================
       CHECK BACKEND STATUS
    ========================================== */
    async checkBackend() {
        try {
            const baseUrl = window.CONFIG?.API?.BASE_URL || "http://127.0.0.1:8000";
            const response = await fetch(baseUrl + "/", { method: "GET" });
            return response.ok;
        } catch {
            return false;
        }
    },

    /* ==========================================
       MODEL SPECIFICATION PROFILE
    ========================================== */
    async getModelInfo() {
        return {
            name: window.CONFIG?.MODEL?.NAME || "TinyLlama (Offline)",
            version: window.CONFIG?.MODEL?.VERSION || "1.0.0"
        };
    }
};

/* ==========================================
   DOM UI BACKEND STATUS SYNC ENGINE
========================================== */
async function updateBackendStatus() {
    const indicator = document.getElementById("backendIndicator");
    const text = document.getElementById("backendText");

    if (!indicator || !text) return;

    const online = await API.checkBackend();

    if (online) {
        indicator.textContent = "🟢";
        text.textContent = "Backend Online";
    } else {
        indicator.textContent = "🔴";
        text.textContent = "Backend Offline";
    }
}

document.addEventListener("DOMContentLoaded", () => {
    updateBackendStatus();
});

console.log("API Manager Loaded.");
window.API = API;