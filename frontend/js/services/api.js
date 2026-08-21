/* ==========================================================================
   LOCAL LLM STUDIO — API & BACKEND SERVICE ENGINE
   Author: Habib Aliyu Yunus
   Competition: Africa Deep Tech Laptop LLM Challenge 2026
   Description: Manages backend health status sync, optimized model payloads,
                STEM guardrails, dynamic language/mode routing, and error-tolerant API communications.
   ========================================================================== */

"use strict";

/* ==========================================
   DYNAMIC SYSTEM INSTRUCTIONS BUILDER
========================================== */
/**
 * Constructs system instructions dynamically based on operation mode and target language.
 * @param {string} mode - Active operational mode ('general', 'code_breakdown', 'math').
 * @param {string} language - Target response language.
 * @returns {string} Fully articulated system instructions prompt.
 */
function buildSystemInstruction(mode = "general", language = "English") {
    const modeDirectives = {
        general: `You are Local LLM Studio's expert offline assistant.
CRITICAL MANDATES:
1. ACCURACY: Provide precise, factual definitions and explanations.
2. CONCISENESS: Do not repeat sentences or loop text. End your response cleanly once complete.`,

        code_breakdown: `You are Local LLM Studio's senior software engineering assistant.
CRITICAL MANDATES:
1. CODE ANALYSIS: Provide clear, line-by-line syntax analysis, identify edge cases, and highlight potential bugs or performance bottlenecks.
2. FORMATTING: Output code cleanly inside properly tagged Markdown code blocks.`,

        math: `You are Local LLM Studio's primary STEM and Science calculation engine.
CRITICAL MANDATES:
1. STEP-BY-STEP DERIVATION: Structure mathematics and calculation responses as follows:
   - **Given Data**: List parameters, variables, and units.
   - **Formula**: State standard formula(s) used.
   - **Calculation**: Step-by-step substitution and arithmetic working.
   - **Final Result**: Clearly state the final answer with bolded SI units.
2. ANTI-REPETITION: Never repeat paragraphs or loop equations.
3. DATA INTEGRITY: When constructing frequency tables, verify raw data accuracy and sum totals.`
    };

    const languageDirectives = {
        English: "Respond strictly and entirely in clear Standard English.",
        Pidgin: "Respond using authentic, natural Nigerian Pidgin English while preserving technical terms, math formulas, and code intact.",
        Hausa: "Respond fluently in Hausa while keeping technical syntax and code logic clear.",
        Yoruba: "Respond fluently in Yoruba while keeping technical syntax and code logic clear.",
        Igbo: "Respond fluently in Igbo while keeping technical syntax and code logic clear.",
        Swahili: "Respond fluently in Swahili while keeping technical syntax and code logic clear."
    };

    const basePrompt = modeDirectives[mode] || modeDirectives.general;
    const langPrompt = languageDirectives[language] || languageDirectives.English;

    return `${basePrompt}\n\n[LANGUAGE DIRECTIVE]: ${langPrompt}`;
}

/* ==========================================
   PROMPT FORMATTING HELPERS
========================================== */
/**
 * Wraps user STEM/Math questions in a structured template to enforce step-by-step derivation.
 * @param {string} userQuestion - Raw question input from user.
 * @returns {string} Structured prompt string.
 */
function formatSciencePrompt(userQuestion) {
    return `
[TASK]: Solve the following Science/Math question.
[INSTRUCTION]: You MUST follow this exact structure step-by-step:

1. **Given Data**: List all parameters with their values and units.
2. **Formula**: State the standard formula needed.
3. **Step-by-Step Calculation**: Substitute values and compute step-by-step.
4. **Final Answer**: State the final result clearly with units bolded.

Question: ${userQuestion}
`;
}

/**
 * Extracts current configuration state from ChatController or direct DOM elements.
 * @returns {Object} Active configuration containing model, language, and mode.
 */
function getActiveToolbarConfig() {
    if (window.ChatController && typeof window.ChatController.getActiveChatConfig === "function") {
        return window.ChatController.getActiveChatConfig();
    }

    return {
        model: document.getElementById("modelSelect")?.value || "qwen2-math:1.5b",
        language: document.getElementById("languageSelect")?.value || "English",
        mode: document.getElementById("modeSelect")?.value || "general"
    };
}

/* ==========================================
   DOM UI BACKEND STATUS SYNC ENGINE
========================================== */
/**
 * Verifies backend server health status and updates DOM indicators accordingly.
 */
async function updateBackendStatus() {
    const indicator = document.getElementById("backendIndicator");
    const text = document.getElementById("backendText");

    if (!indicator || !text) return;

    try {
        const response = await fetch("/api/status", { method: "GET" });
        
        if (response.ok) {
            indicator.textContent = "🟢";
            text.textContent = "Backend Online";
        } else {
            throw new Error("Server returned a non-OK status code");
        }
    } catch (error) {
        console.warn("⚠️ [Status Engine] Connection to status endpoint failed:", error);
        indicator.textContent = "🔴";
        text.textContent = "Backend Offline";
    }
}

/* ==========================================
   OPTIMIZED LLM INFERENCE ENGINE
========================================== */
/**
 * Sends a chat query to the local backend engine combined with active toolbar configurations.
 * @param {string} userQuery - The user's prompt text.
 * @param {string|null} overrideModel - Optional explicit model identifier override.
 * @returns {Promise<string>} The sanitized, math-formatted response text from the LLM.
 */
async function sendChatMessage(userQuery, overrideModel = null) {
    // 1. Extract dynamic toolbar configuration state
    const config = getActiveToolbarConfig();
    const activeModel = overrideModel || config.model;
    const activeLanguage = config.language;
    const activeMode = config.mode;

    // 2. Auto-detect STEM/Math context if model or keyword matches
    const isMathOrStem = activeMode === "math" || 
                        activeModel.includes("math") || 
                        /calculate|solve|physics|chemistry|formula|mass|velocity|moles|mean|median|mode|variance|pie chart|frequency/i.test(userQuery);

    const effectiveMode = isMathOrStem ? "math" : activeMode;

    // 3. Construct system directive and format target prompt
    const systemInstruction = buildSystemInstruction(effectiveMode, activeLanguage);
    const finalPrompt = effectiveMode === "math" ? formatSciencePrompt(userQuery) : userQuery;

    // 4. Assemble consolidated API payload with full configuration context
    const apiPayload = {
        prompt: finalPrompt,
        message: userQuery,
        model: activeModel,
        language: activeLanguage,
        mode: effectiveMode,
        system: systemInstruction,
        timestamp: new Date().toISOString(),
        options: {
            temperature: 0.1,      // Low temperature prevents hallucinations & language bleed
            repeat_penalty: 1.18,  // Stops infinite token loops
            top_p: 0.8,            // Concentrates probability distribution
            top_k: 40,             // Bounds vocabulary scope
            num_predict: 1024      // Token output ceiling
        },
        stream: false
    };

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Accept": "application/json"
            },
            body: JSON.stringify(apiPayload)
        });

        if (!response.ok) {
            const errorText = await response.text();
            throw new Error(`Server response error (${response.status}): ${errorText}`);
        }

        const data = await response.json();
        
        // Support common backend response structures
        const rawContent = data.response || data.reply || data.message?.content || data.message || data.output || "";

        // 5. Clean, sanitize LaTeX math delimiters, and return processed text
        return sanitizeResponseText(rawContent);

    } catch (error) {
        console.error("❌ [API Engine] Inference error:", error);
        return `⚠️ **Error communicating with Local AI Engine.**\n\n*Details:* ${error.message}\n\nPlease check if your local backend process (e.g., Python/Ollama engine) is running and accessible.`;
    }
}

/* ==========================================
   TEXT SANITIZER & LATEX CONVERTER
========================================== */
/**
 * Sanitizes LLM text output and converts raw LaTeX delimiters to standard KaTeX/MathJax format.
 * @param {string} text - Raw text output from LLM.
 * @returns {string} Cleaned markdown and LaTeX-ready text.
 */
function sanitizeResponseText(text) {
    if (!text) return "No response generated by the local model.";

    return text
        .trim()
        // Convert display math delimiters \[ ... \] to $$ ... $$
        .replace(/\\\[\s*/g, "$$\n")
        .replace(/\s*\\\]/g, "\n$$")
        // Convert inline math delimiters \( ... \) to $ ... $
        .replace(/\\\(\s*/g, "$")
        .replace(/\s*\\\)/g, "$")
        // Replace multiple consecutive blank lines with double newlines
        .replace(/\n{3,}/g, "\n\n");
}

/* ==========================================
   GLOBAL ENGINE EXPORTS
========================================== */
window.sendChatMessage = sendChatMessage;
window.updateBackendStatus = updateBackendStatus;
window.sanitizeResponseText = sanitizeResponseText;