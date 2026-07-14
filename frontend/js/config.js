/*
========================================================

Project     : Local LLM Studio
Version     : 6.0.0
Author      : Habib Aliyu Yunus
Competition : Africa Deep Tech Laptop LLM Challenge 2026

Application Configuration (Fixed & Global Scope Connected)

========================================================
*/

"use strict";

const CONFIG = {

    APP: {
        NAME: "Local LLM Studio",
        VERSION: "6.0.0",
        AUTHOR: "Habib Aliyu Yunus"
    },

    API: {
        BASE_URL: "http://127.0.0.1:8000",
        ASK_ENDPOINT: "/chat/ask",
        HEALTH_ENDPOINT: "/"
    },

    MODEL: {
        NAME: "TinyLlama",
        VERSION: "1.1B"
    },

    STORAGE: {
        HISTORY_KEY: "llm_history",
        SETTINGS_KEY: "llm_settings",
        THEME_KEY: "llm_theme"
    },

    CHAT: {
        MAX_HISTORY: 100,
        AUTO_SCROLL: true,
        SHOW_TYPING: true
    },

    UI: {
        DEFAULT_THEME: "light"
    }

};

// Protect the configuration structure from unexpected alterations
Object.freeze(CONFIG);

// 🟢 FIX: Expose the config object to the global window scope so api.js can see it!
window.CONFIG = CONFIG;

console.log(
    `${CONFIG.APP.NAME} v${CONFIG.APP.VERSION}`
);

console.log("Configuration Loaded Successfully.");