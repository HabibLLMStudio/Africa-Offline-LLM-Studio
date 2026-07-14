/*
========================================================

Project    : Local LLM Studio
Version    : 5.0.0
Author     : Habib Aliyu Yunus
Competition: Africa Deep Tech Laptop LLM Challenge 2026

Professional Conversation History Manager

========================================================
*/

"use strict";

const HistoryManager = {

    conversations: [],

    currentConversation: null,

    init() {

        this.conversations = StorageManager.loadHistory() || [];

        if (this.conversations.length > 0) {

            this.currentConversation = this.conversations[0].id;

        }

        this.render();

        this.updateCounter();

    },

    create(title = "New Conversation") {

        const conversation = {

            id: Date.now(),

            title,

            createdAt: new Date().toLocaleString(),

            messages: []

        };

        this.conversations.unshift(conversation);

        this.currentConversation = conversation.id;

        this.save();

        this.render();

        this.updateCounter();

        return conversation;

    },

    getCurrent() {

        return this.conversations.find(

            c => c.id === this.currentConversation

        );

    },

    addMessage(role, content) {

        let conversation = this.getCurrent();

        if (!conversation) {

            conversation = this.create();

        }

        conversation.messages.push({

            role,

            content,

            time: new Date().toLocaleTimeString()

        });

        if (

            role === "user" &&

            conversation.messages.length === 1

        ) {

            conversation.title =

                content.substring(0,35);

        }

        this.save();

        this.render();

    },

    open(id) {

        this.currentConversation = id;

        const conversation = this.getCurrent();

        if (!conversation) return;

        UI.clearChat();

        conversation.messages.forEach(msg => {

            if (msg.role === "user") {

                UI.addUserMessage(msg.content);

            } else {

                UI.addAIMessage(msg.content);

            }

        });

    },

    delete(id) {

        this.conversations =

            this.conversations.filter(c => c.id !== id);

        if (this.currentConversation === id) {

            this.currentConversation = null;

        }

        this.save();

        this.render();

        this.updateCounter();

    },

    /* NEW CHAT */

  

    /* ==========================================
   NEW CONVERSATION
========================================== */

newConversation() {

    // Clear current chat UI
    if (UI && typeof UI.clearChat === "function") {
        UI.clearChat();
    }

    // Reset current conversation
    this.currentConversation = null;

    // Create a fresh conversation
    this.create("New Conversation");

    // Update sidebar
    this.render();

    // Update dashboard counter
    this.updateCounter();

    console.log("✅ New conversation created.");

},

    save() {

        StorageManager.saveHistory(this.conversations);

    },

    render() {

        const history = document.getElementById("history");

        if (!history) return;

        history.innerHTML = "";

        this.conversations.forEach(conversation => {

            const item = document.createElement("div");

            item.className = "history-item";

            item.innerHTML = `

                <strong>${conversation.title}</strong><br>

                <small>${conversation.createdAt}</small>

            `;

            item.onclick = () => this.open(conversation.id);

            history.appendChild(item);

        });

    },

    updateCounter() {

        const counter =

            document.getElementById("conversationCount");

        if (counter) {

            counter.textContent =

                this.conversations.length;

        }

    }

};

window.HistoryManager = HistoryManager;

console.log("History Manager Loaded.");