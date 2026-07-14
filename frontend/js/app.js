/**
 * Local LLM Studio - Core UI Rendering Interface
 * Africa Deep Tech Laptop LLM Challenge 2026
 * * Clean production build handling global rendering modules.
 * Assessment generation is completely offloaded to the dedicated LearningController.
 =====================================================================================
 */

"use strict";

// Expose rendering utility to the global window scope
window.AppRenderer = {
    /**
     * Renders structured quiz payload collections using explicit semantic classes.
     * Accessible by any sub-controller (e.g., LearningController).
     * @param {HTMLElement} container - DOM Target element
     * @param {Array} questionsArray - Collection of structured question objects
     */
    renderQuizCards(container, questionsArray) {
        if (!container) return;
        container.innerHTML = ""; // Clear loader/previous state safely

        if (!questionsArray || questionsArray.length === 0) {
            container.innerHTML = `
                <div class="p-8 text-center text-slate-400">
                    <p>⚠️ No structured questions could be resolved for this configuration.</p>
                </div>
            `;
            return;
        }

        const fragment = document.createDocumentFragment();

        questionsArray.forEach((quiz, index) => {
            const cardElement = document.createElement("div");
            // Match the slate background design language of your dashboard cards
            cardElement.className = "mb-6 p-5 rounded-lg border border-slate-800 bg-slate-900/40 text-left transition hover:border-slate-700";

            // Format question statement safely
            const formattedQuestion = typeof formatAIResponse === "function" 
                ? formatAIResponse(quiz.question) 
                : quiz.question;

            // Generate choices HTML
            const optionsHTML = quiz.options && Array.isArray(quiz.options)
                ? quiz.options.map((choice, i) => `
                    <label class="flex items-start p-3 my-2 rounded-md bg-slate-950/50 border border-slate-800/80 cursor-pointer hover:bg-slate-800/30 transition">
                        <input type="radio" name="question-${index}" value="${i}" class="mt-1 mr-3 accent-emerald-400">
                        <span class="text-slate-300 text-sm">${choice}</span>
                    </label>
                  `).join('')
                : '';

            cardElement.innerHTML = `
                <h5 class="text-base font-semibold text-slate-100 mb-3 flex items-start gap-2">
                    <span class="text-emerald-400 font-mono">Q${index + 1}.</span>
                    <span>${formattedQuestion}</span>
                </h5>
                <div class="quiz-options-container mb-4">
                    ${optionsHTML}
                </div>
                <div class="mt-4 pt-3 border-t border-slate-800/60 flex flex-col gap-2">
                    <button class="text-xs font-semibold text-emerald-400 hover:text-emerald-300 flex items-center gap-1 transition-all self-start" 
                            onclick="this.nextElementSibling.classList.toggle('hidden');">
                        👁 Verify Correct Answer & Explanation
                    </button>
                    <div class="hidden mt-2 p-3 rounded bg-emerald-950/10 border border-emerald-900/30 text-xs">
                        <p class="font-mono text-emerald-400 font-bold mb-1">🎯 Answer Choice: ${quiz.answer}</p>
                        <p class="text-slate-300 leading-relaxed"><strong class="text-slate-400">Explanation:</strong> ${quiz.explanation}</p>
                    </div>
                </div>
            `;
            fragment.appendChild(cardElement);
        });

        container.appendChild(fragment);
    }
};

// Orchestrate global layout behaviors
document.addEventListener("DOMContentLoaded", () => {
    console.log("⚙️ Core UI Renderer Module Loaded.");
    
    // Explicit initialization flow to prevent loader conflicts
    if (window.LearningController && typeof window.LearningController.init === "function") {
        window.LearningController.init();
    }
});