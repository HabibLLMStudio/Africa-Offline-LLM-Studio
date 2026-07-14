/*
========================================================

Project    : Local LLM Studio
Version    : 5.0.0
Author     : Habib Aliyu Yunus

Theme Controller

========================================================
*/

"use strict";

const ThemeController = {

    currentTheme: "light",

    init() {

        const savedTheme = localStorage.getItem("theme");

        if (savedTheme) {

            this.currentTheme = savedTheme;

        }

        this.applyTheme();

        this.bindEvents();

    },

    bindEvents() {

        const button = document.getElementById("themeButton");

        if (!button) return;

        button.addEventListener("click", () => {

            this.toggleTheme();

        });

    },

    toggleTheme() {

        this.currentTheme =

            this.currentTheme === "light"

                ? "dark"

                : "light";

        localStorage.setItem(

            "theme",

            this.currentTheme

        );

        this.applyTheme();

    },

    applyTheme() {

        document.body.classList.remove(

            "light-theme",

            "dark-theme"

        );

        document.body.classList.add(

            this.currentTheme + "-theme"

        );

        const button = document.getElementById("themeButton");

        if (button) {

            button.textContent =

                this.currentTheme === "dark"

                    ? "☀"

                    : "🌙";

        }

    }

};

document.addEventListener(

    "DOMContentLoaded",

    () => {

        ThemeController.init();

    }

);
// Expose ThemeController globally
if (typeof window !== 'undefined') {
    window.ThemeController = ThemeController;
}