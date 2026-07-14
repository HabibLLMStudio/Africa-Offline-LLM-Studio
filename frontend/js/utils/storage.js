/*
========================================================

Project    : Local LLM Studio
Version    : 6.0.0
Author     : Habib Aliyu Yunus

Enterprise Storage Manager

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

            console.error(

                "Storage Save Error:",

                error

            );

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

            console.error(

                "Storage Load Error:",

                error

            );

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

            CONFIG.STORAGE.HISTORY_KEY,

            history

        );

    },

    loadHistory() {

        return this.load(

            CONFIG.STORAGE.HISTORY_KEY,

            []

        );

    },

    /* ==========================================
       SETTINGS
    ========================================== */

    saveSettings(settings) {

        return this.save(

            CONFIG.STORAGE.SETTINGS_KEY,

            settings

        );

    },

    loadSettings() {

        return this.load(

            CONFIG.STORAGE.SETTINGS_KEY,

            {}

        );

    },

    /* ==========================================
       THEME
    ========================================== */

    saveTheme(theme) {

        return this.save(

            CONFIG.STORAGE.THEME_KEY,

            theme

        );

    },

    loadTheme() {

        return this.load(

            CONFIG.STORAGE.THEME_KEY,

            CONFIG.UI.DEFAULT_THEME

        );

    },

    /* ==========================================
       STORAGE SIZE
    ========================================== */

    storageSize() {

        let total = 0;

        for (let key in localStorage) {

            if (localStorage.hasOwnProperty(key)) {

                total +=

                    localStorage[key].length;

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
   GLOBAL
========================================== */

window.StorageManager = StorageManager;