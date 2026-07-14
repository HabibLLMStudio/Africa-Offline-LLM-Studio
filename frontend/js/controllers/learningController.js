/**
 * Local LLM Studio
 * Learning Controller - Dynamic Scoped Event Binding Build
 * Author: Habib Aliyu Yunus
 * Competition: Africa Deep Tech Laptop LLM Challenge 2026
 ===========================================================
 */

"use strict";

const LearningController = {
    // Exact selectors mapping to the Offline AI Learning Center elements
    selectors: {
        get generateBtn() { 
            return document.getElementById("generate-btn") || 
                   document.getElementById("generate-practice-exam-btn") ||
                   Array.from(document.querySelectorAll("button")).find(el => el.textContent.includes("Generate Practice Exam"));
        },
        get outputPanel() { 
            return document.getElementById("output-panel") || 
                   document.getElementById("quiz-generation-output") ||
                   document.querySelector(".bg-slate-900\\/50") || 
                   document.querySelector(".bg-slate-900");
        },
        // UPDATED: Specifically targets selects and inputs inside the Assessment Parameters form container
        get streamSelect() { 
            return document.querySelector("#learning-tab select") || 
                   document.querySelector(".learning-panel-container select") ||
                   document.querySelector("select:nth-of-type(1)"); 
        },
        get subjectInput() { 
            // This avoids selecting the sidebar "Search conversations..." input box
            return document.getElementById("assessment-topic-input") || 
                   document.querySelector("input[placeholder*='chemistry']") ||
                   document.querySelector(".learning-panel-container input[type='text']") ||
                   document.querySelectorAll("input[type='text']")[1]; // Fallback to second text input on the page
        },
        get quantityInput() { 
            return document.querySelector("input[type='number']"); 
        },
        get strategySelect() { 
            return document.querySelectorAll("select")[1] || 
                   document.querySelector("select:nth-of-type(2)"); 
        }
    },

    init() {
        this.bindEvents();
        
        // Fail-safe: rebind dynamic inputs if the single-page view loads/re-renders
        document.addEventListener("learningViewLoaded", () => {
            console.log("[Learning Controller] Re-binding active DOM hooks...");
            this.bindEvents();
        });
    },

    bindEvents() {
        const btn = this.selectors.generateBtn;
        if (!btn) {
            console.warn("[Learning Controller] Generation button target not found in current view DOM context.");
            return;
        }

        // Clean any duplicate listeners using element clone recycling
        btn.removeAttribute("onclick");
        const cleanBtn = btn.cloneNode(true);
        btn.replaceWith(cleanBtn);

        cleanBtn.addEventListener("click", (e) => this.handleGeneration(e, cleanBtn));
        console.log("🎯 Learning Controller successfully initialized and event listener bound.");
    },

    async handleGeneration(e, activeBtn) {
        if (e) {
            e.preventDefault();
            e.stopPropagation();
        }

        const selectors = this.selectors;
        
        // Extrapolate parameter values with reliable fallbacks
        const stream = selectors.streamSelect ? selectors.streamSelect.value : "Senior Secondary School (SSS / WAEC / JAMB)";
        const subject = selectors.subjectInput ? selectors.subjectInput.value.trim() : "chemistry";
        const strategy = selectors.strategySelect ? selectors.strategySelect.value : "Standard Multiple Choice (MCQ)";
        
        let quantity = 4;
        if (selectors.quantityInput && selectors.quantityInput.value) {
            quantity = parseInt(selectors.quantityInput.value, 10);
        }

        if (!subject) {
            alert("⚠️ Please specify a topic or subject context before generating.");
            return;
        }

        // Toggle state visually
        this.setLoadingState(selectors.outputPanel, activeBtn, true);

        const payload = {
            topic: subject, // Changed key from "subject" to "topic" to match your backend
            stream: stream,
            quantity: quantity,
            strategy: strategy
        };

        try {
            // Attempt 1: Standard environment relative route
            const response = await fetch("/api/generate", { 
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });

            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            const data = await response.json();
            this.renderOutput(selectors.outputPanel, data);

        } catch (err) {
            console.warn("[Learning Controller] Port redirection fallback engaged...", err);

            try {
                // Attempt 2: Explicit Local Server routing loop (port 8000)
                const fallbackResponse = await fetch("http://127.0.0.1:8000/api/generate", { 
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify(payload)
                });

                if (!fallbackResponse.ok) throw new Error(`HTTP ${fallbackResponse.status}`);
                const data = await fallbackResponse.json();
                this.renderOutput(selectors.outputPanel, data);

          } catch (fallbackErr) {
                console.error("[Learning Controller] Generation Endpoint Unreachable:", fallbackErr);
                this.renderError(selectors.outputPanel);
            }
        }
    }, // <--- REPLACE WITH THIS (Closing brace + comma)
        
    setLoadingState(panel, btn, isLoading) {
        if (!panel) return;
        
        if (isLoading) {
            if (btn) {
                btn.disabled = true;
                btn.style.opacity = "0.6";
                btn.innerHTML = `⚡ Loading Engine Matrix...`;
            }
            panel.innerHTML = `
                <div class="flex flex-col items-center justify-center h-full min-h-[300px] p-12 space-y-4 text-emerald-400 text-center">
                    <div class="animate-spin rounded-full h-10 w-10 border-b-2 border-emerald-400"></div>
                    <div>
                        <p class="text-base font-semibold tracking-wide text-emerald-400">Assembling Practice Session Matrix...</p>
                        <p class="text-xs text-slate-400 mt-1">Processing model inference offline with local engine backend.</p>
                    </div>
                </div>
            `;
        } else {
            if (btn) {
                btn.disabled = false;
                btn.style.opacity = "1";
                btn.innerHTML = `⚡ Generate Practice Exam`;
            }
        }
    },

    renderOutput(panel, data) {
        if (!panel) return;

        // Clean container context
        panel.innerHTML = "";

        if (data && data.success) {
            // Check if backend returned a structured JSON array or raw string data
            if (data.questions && Array.isArray(data.questions)) {
                // Render gorgeous interactive quiz cards
                if (window.AppRenderer && typeof window.AppRenderer.renderQuizCards === "function") {
                    window.AppRenderer.renderQuizCards(panel, data.questions);
                } else {
                    panel.innerHTML = `<pre class="p-6 whitespace-pre-wrap font-mono text-slate-100 text-sm leading-relaxed">${JSON.stringify(data.questions, null, 2)}</pre>`;
                }
            } else if (data.exam_data) {
                // Render output text formatted with Markdown & LaTeX equations (using your standard formatter)
                const formattedContent = typeof formatAIResponse === "function" 
                    ? formatAIResponse(data.exam_data) 
                    : data.exam_data;

                panel.innerHTML = `
                    <div class="p-6 text-left max-h-[75vh] overflow-y-auto style-scrollbar">
                        <div class="prose prose-invert text-slate-100 text-sm leading-relaxed">
                            ${formattedContent}
                        </div>
                    </div>
                `;
            } else {
                panel.innerHTML = `<div class="p-8 text-center text-slate-400">⚠️ Empty structural metrics returned from LLM.</div>`;
            }
        } else {
            panel.innerHTML = `
                <div class="p-8 text-center text-red-400">
                    <p class="font-bold">Generation Stopped</p>
                    <p class="text-xs text-slate-400 mt-1">${data.detail || "The local LLM returned an invalid execution status."}</p>
                </div>
            `;
        }
    },

    renderError(panel) {
        if (!panel) return;
        panel.innerHTML = `
            <div class="p-8 text-center text-red-400 min-h-[300px] flex flex-col justify-center items-center">
                <svg class="w-12 h-12 text-red-500 mb-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"></path></svg>
                <p class="font-medium text-slate-200 text-base">Server Connection Offline</p>
                <p class="text-xs text-slate-400 mt-2 max-w-sm">Could not access backend service on port 8000. Verify that your local FastAPI server is currently running.</p>
            </div>
        `;
    }
};

// Make sure controller instance is globally accessible
window.LearningController = LearningController;