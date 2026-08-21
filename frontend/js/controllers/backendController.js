/*
========================================================
Project     : Local LLM Studio
Author      : Habib Aliyu Yunus
Competition : Africa Deep Tech Laptop LLM Challenge 2026
========================================================
*/

"use strict";

const BackendController = {
    heartbeatInterval: null,

    init() {
        console.log("⚙️ [BackendController] Initializing Status Connection Loop...");
        this.verifySystemStatus();
        
        // Poll the server status every 10 seconds to detect server drops or reboots immediately
        this.heartbeatInterval = setInterval(() => this.verifySystemStatus(), 10000);
    },

    async verifySystemStatus() {
        try {
            // ❌ BEFORE (Old string-stitching template approach)
            // const baseHost = window.location.origin || "http://127.0.0.1:8000";
            // const response = await fetch(`${baseHost}/api/status`, { method: "GET" });
            
            // ✅ AFTER (Clean, Relative, Port-Agnostic Setup - No CORS Conflicts)
            const response = await fetch("/api/status", { method: "GET" });
            
            if (response.ok) {
                const healthData = await response.json();
                this.updateStatusIndicator(true, healthData.engine);
            } else {
                this.updateStatusIndicator(false);
            }
        } catch (error) {
            console.warn("📡 [Heartbeat Link Failure]: API Engine is currently unreachable.");
            this.updateStatusIndicator(false);
        }
    },

    updateStatusIndicator(isOnline, engineName = "Engine Offline") {
        const indicatorLight = document.getElementById("statusIndicatorLight") || document.querySelector(".status-light");
        const textLabel = document.getElementById("statusIndicatorText") || document.querySelector(".status-text");

        if (!indicatorLight) return;

        if (isOnline) {
            // Transition indicator smoothly to a vibrant workspace green
            indicatorLight.style.backgroundColor = "#10b981"; 
            indicatorLight.style.boxShadow = "0 0 8px #10b981";
            if (textLabel) textLabel.innerText = "System Live";
        } else {
            // Keep it safely flagged as amber/red if the port network isn't answering
            indicatorLight.style.backgroundColor = "#ef4444";
            indicatorLight.style.boxShadow = "0 0 8px #ef4444";
            if (textLabel) textLabel.innerText = "Connecting...";
        }
    }
};

window.BackendController = BackendController;