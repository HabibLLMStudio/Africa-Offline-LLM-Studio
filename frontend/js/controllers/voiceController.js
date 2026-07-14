/*
========================================================

Project    : Local LLM Studio
Version    : 5.0.0
Author     : Habib Aliyu Yunus
Competition: Africa Deep Tech Laptop LLM Challenge 2026

Voice Controller

========================================================
*/

"use strict";

const VoiceController = {

    recognition: null,

    supported: false,

    listening: false,

    init() {

        console.log("✅ Voice Controller Loaded");

        this.initialize();

    },

    initialize() {

        const SpeechRecognition =

            window.SpeechRecognition ||

            window.webkitSpeechRecognition;

        if (!SpeechRecognition) {

            console.warn("Speech Recognition not supported.");

            const button = document.getElementById("voiceButton");

            if (button) {

                button.disabled = true;

                button.title = "Speech Recognition Not Supported";

            }

            return;

        }

        this.supported = true;

        this.recognition = new SpeechRecognition();

        this.recognition.lang = "en-US";

        this.recognition.interimResults = false;

        this.recognition.maxAlternatives = 1;

        this.registerEvents();

    },

    registerEvents() {

        const button = document.getElementById("voiceButton");

        if (!button) return;

        button.addEventListener("click", () => {

            this.toggle();

        });

        this.recognition.onstart = () => {

            this.listening = true;

            button.textContent = "🛑";

            UI.notify("🎤 Listening...");

        };

        this.recognition.onend = () => {

            this.listening = false;

            button.textContent = "🎤";

        };

        this.recognition.onresult = (event) => {

            const transcript =

                event.results[0][0].transcript;

            if (UI.questionInput) {

                UI.questionInput.value = transcript;

                UI.questionInput.focus();

            }

        };

        this.recognition.onerror = (event) => {

            console.error(event.error);

            UI.notify("Voice Error: " + event.error);

        };

    },

    toggle() {

        if (!this.supported) return;

        if (this.listening) {

            this.recognition.stop();

        } else {

            this.recognition.start();

        }

    }

};

console.log("Voice Controller Ready");

// Expose VoiceController globally
if (typeof window !== 'undefined') {
    window.VoiceController = VoiceController;
}