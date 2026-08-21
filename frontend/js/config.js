/*
========================================================
Project     : Local LLM Studio
Author      : Habib Aliyu Yunus
Competition : Africa Deep Tech Laptop LLM Challenge 2026

Unified Environment Configuration Matrix
========================================================
*/

"use strict";

(function (globalScope) {
    // Safely extract origin or fallback to local backend port
    const getBaseUrl = () => {
        if (typeof window !== "undefined" && window.location && window.location.origin) {
            if (window.location.origin.startsWith("http")) {
                return window.location.origin;
            }
        }
        return "http://127.0.0.1:8000";
    };

    const UnifiedConfig = Object.freeze({
        API_BASE_URL: getBaseUrl(),
        DEFAULT_THEME: "dark",
        SYSTEM_VERSION: "v6.0.0",
        
        // Model Mappings for Local Ollama Engine
        DEFAULT_MODEL: "llama3.2:1b",
        AVAILABLE_MODELS: Object.freeze({
            "stem": "qwen2-math:1.5b",
            "general": "llama3.2:1b",
            "coding": "qwen2.5-coder:1.5b",
            "mistral": "qwen2.5-coder:1.5b" // Fallback mapping for legacy references
        }),
        
        // API Route Matrix
        ENDPOINTS: Object.freeze({
            HEALTH: "/health",
            CHAT: "/chat",
            DOCUMENTS: "/documents"
        })
    });

    // Expose config namespaces globally
    globalScope.CONFIG = UnifiedConfig;
    globalScope.AppConfig = UnifiedConfig;

    // Node.js module export fallback
    if (typeof module !== "undefined" && module.exports) {
        module.exports = UnifiedConfig;
    }

    console.log(`[Config Engine] Dynamic origin anchored to: ${UnifiedConfig.API_BASE_URL}`);
})(typeof window !== "undefined" ? window : global);