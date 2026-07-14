/*
========================================================
Project    : Local LLM Studio
Version    : 1.0.0
Author     : Habib Aliyu Yunus
Competition: Africa Deep Tech Laptop LLM Challenge 2026

Description:
Offline AI Workspace for Education, Coding and Productivity.
Runs locally without cloud APIs.
========================================================
*/

const chatBox = document.getElementById("chatBox");
const questionInput = document.getElementById("question");
const sendButton = document.getElementById("sendButton");

/* ==========================
   CHECK ELEMENTS EXIST
========================== */

if (!chatBox || !questionInput || !sendButton) {
    console.error("❌ HTML elements not found.");
}

/* ==========================
   EVENT LISTENERS
========================== */

sendButton.addEventListener("click", askAI);

questionInput.addEventListener("keydown", function (event) {
    if (event.key === "Enter") {
        askAI();
    }
});

/* ==========================
      NEW CHAT BUTTON
========================== */

const newChatButton = document.getElementById("newChat");

newChatButton.addEventListener("click", newChat);


/* ==========================
   MAIN FUNCTION
========================== */

async function askAI() {

    const question = questionInput.value.trim();

    if (question === "") {
        alert("Please enter a question.");
        return;
    }

    addUserMessage(question);

    questionInput.value = "";

    showTyping();

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/ask?question=" +
            encodeURIComponent(question)
        );

        if (!response.ok) {
            throw new Error("Server returned " + response.status);
        }

        const data = await response.json();

        removeTyping();

        if (data.answer) {
            addAIMessage(data.answer);
        } else {
            addAIMessage("⚠️ No answer returned from the AI.");
        }

    } catch (error) {

        removeTyping();

        addAIMessage(
            "❌ Unable to connect to the Local LLM Backend."
        );

        console.error(error);

    }

}

/* ==========================
   USER MESSAGE
========================== */

function addUserMessage(message) {

    const div = document.createElement("div");

    div.className = "user-message";

    div.textContent = message;

    chatBox.appendChild(div);

    scrollBottom();

}

/* ==========================
   AI MESSAGE
========================== */

function addAIMessage(message) {

    const div = document.createElement("div");

    div.className = "ai-message";

    div.textContent = message;

    chatBox.appendChild(div);

    scrollBottom();

}

/* ==========================
   THINKING MESSAGE
========================== */

function showTyping() {

    removeTyping();

    const div = document.createElement("div");

    div.className = "ai-message";

    div.id = "typing";

    div.textContent = "🤖 Thinking...";

    chatBox.appendChild(div);

    scrollBottom();

}

function removeTyping() {

    const typing = document.getElementById("typing");

    if (typing) {
        typing.remove();
    }

}

/* ==========================
   AUTO SCROLL
========================== */

function scrollBottom() {

    chatBox.scrollTop = chatBox.scrollHeight;

}


/* ==========================
      NEW CHAT
========================== */

function newChat() {

    if (chatBox.children.length === 0) {
        questionInput.focus();
        return;
    }

    const confirmed = confirm("Start a new conversation?");

    if (!confirmed) return;

    const history = document.getElementById("history");

    // Create history item
    const historyItem = document.createElement("div");

    historyItem.className = "history-item";

    // Conversation title
    const firstQuestion =
        document.querySelector(".user-message");

    historyItem.innerHTML =
        firstQuestion
            ? firstQuestion.textContent.substring(0,30) + "..."
            : "New Conversation";

    // Save the current chat
    const savedConversation = chatBox.innerHTML;

    historyItem.onclick = function () {

        chatBox.innerHTML = savedConversation;

        scrollBottom();

    };

    // Add to top of history
    history.prepend(historyItem);

    // Clear current chat
    chatBox.innerHTML = "";

    questionInput.value = "";

    questionInput.focus();

}