/*
========================================================
Project     : Local LLM Studio
Version     : 6.0.0
Author      : Habib Aliyu Yunus
Competition : Africa Deep Tech Laptop LLM Challenge 2026

Enterprise Storage Manager (Safe Configuration Matrix Fallback Layout)
========================================================
*/

"use strict";

const StorageManager = {

    /* ==========================================
       INITIALIZE
    ========================================== */
    init() {
        console.log("✅ Storage Manager Loaded");
    },

    /* ==========================================
       SAFE CONFIG GETTERS
       🎯 Prevents ReferenceErrors if CONFIG isn't ready
    ========================================== */
    getHistoryKey() {
        return window.CONFIG?.STORAGE?.HISTORY_KEY || "llm_studio_history";
    },

    getSettingsKey() {
        return window.CONFIG?.STORAGE?.SETTINGS_KEY || "llm_studio_settings";
    },

    getThemeKey() {
        return window.CONFIG?.STORAGE?.THEME_KEY || "llm_studio_theme";
    },

    getDefaultTheme() {
        return window.CONFIG?.UI?.DEFAULT_THEME || "dark";
    },

    /* ==========================================
       SAVE
    ========================================== */
    save(key, value) {
        try {
            localStorage.setItem(
                key,
                JSON.stringify(value)
            );
            return true;
        }
        catch (error) {
            console.error("Storage Save Error:", error);
            return false;
        }
    },

    /* ==========================================
       LOAD
    ========================================== */
    load(key, defaultValue = null) {
        try {
            const data = localStorage.getItem(key);
            if (data === null) {
                return defaultValue;
            }
            return JSON.parse(data);
        }
        catch (error) {
            console.error("Storage Load Error:", error);
            return defaultValue;
        }
    },

    /* ==========================================
       REMOVE
    ========================================== */
    remove(key) {
        localStorage.removeItem(key);
    },

    /* ==========================================
       CLEAR
    ========================================== */
    clear() {
        localStorage.clear();
    },

    /* ==========================================
       HISTORY
    ========================================== */
    saveHistory(history) {
        return this.save(
            this.getHistoryKey(),
            history
        );
    },

    loadHistory() {
        return this.load(
            this.getHistoryKey(),
            []
        );
    },

    /* ==========================================
       SETTINGS
    ========================================== */
    saveSettings(settings) {
        return this.save(
            this.getSettingsKey(),
            settings
        );
    },

    loadSettings() {
        return this.load(
            this.getSettingsKey(),
            {}
        );
    },

    /* ==========================================
       THEME
    ========================================== */
    saveTheme(theme) {
        return this.save(
            this.getThemeKey(),
            theme
        );
    },

    loadTheme() {
        return this.load(
            this.getThemeKey(),
            this.getDefaultTheme()
        );
    },

    /* ==========================================
       STORAGE SIZE
    ========================================== */
    storageSize() {
        let total = 0;
        for (let key in localStorage) {
            if (localStorage.hasOwnProperty(key)) {
                if (localStorage[key] && typeof localStorage[key] === 'string') {
                    total += localStorage[key].length;
                }
            }
        }
        return (total / 1024).toFixed(2);
    }
};

/* ==========================================
   START
========================================== */
document.addEventListener(
    "DOMContentLoaded",
    () => {
        StorageManager.init();
    }
);

/* ==========================================
   GLOBAL ASSIGNMENT
========================================== */
window.StorageManager = StorageManager;