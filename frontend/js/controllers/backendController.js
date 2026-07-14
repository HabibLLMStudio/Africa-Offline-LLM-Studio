/*
========================================================

Project    : Local LLM Studio
Version    : 5.0.0 (Production Clean)
Author     : Habib Aliyu Yunus
Competition: Africa Deep Tech Laptop LLM Challenge 2026

Backend Controller

========================================================
*/

"use strict";

const BackendController = {

    status: false,
    interval: null,

    init() {
        console.log("✅ Backend Controller Loaded");
        this.check();
        this.startMonitoring();
    },

    /* ==========================================
       CHECK BACKEND STATUS
    ========================================== */
    async check() {
        try {
            // Safety check: verify API manager object exists before making a call
            if (typeof API !== "undefined" && typeof API.checkBackend === "function") {
                const online = await API.checkBackend();
                this.status = !!online; // Force a strict boolean status definition
            } else {
                console.warn("[Backend Controller] The 'API' core service utility is missing or uninitialized.");
                this.status = false;
            }
            this.updateUI();
        }
        catch (error) {
            console.error("[Backend Controller Execution Error]:", error.message || error);
            this.status = false;
            this.updateUI();
        }
    },

    /* ==========================================
       UPDATE STATUS UI
    ========================================== */
    updateUI() {
        const indicator = document.getElementById("backendIndicator");
        const text = document.getElementById("backendText");
        const dashboard = document.getElementById("backendState");

        if (this.status) {
            if (indicator) indicator.textContent = "🟢";
            if (text) text.textContent = "Backend Online";
            if (dashboard) dashboard.textContent = "Running";
        }
        else {
            if (indicator) indicator.textContent = "🔴";
            if (text) text.textContent = "Backend Offline";
            if (dashboard) dashboard.textContent = "Offline";
        }
    },

    /* ==========================================
       AUTO MONITOR
    ========================================== */
    startMonitoring() {
        if (this.interval) {
            clearInterval(this.interval);
        }
        
        // Polls the Python Uvicorn engine status every 5000ms (5 seconds)
        this.interval = setInterval(() => {
            this.check();
        }, 5000);
    },

    /* ==========================================
       STOP MONITOR
    ========================================== */
    stopMonitoring() {
        if (this.interval) {
            clearInterval(this.interval);
            this.interval = null;
        }
    }
};

console.log("Backend Controller Ready");

// Expose BackendController globally to window execution space
if (typeof window !== 'undefined') {
    window.BackendController = BackendController;
}