/*
========================================================
Project     : Local LLM Studio
Author      : Habib Aliyu Yunus
Competition : Africa Deep Tech Laptop LLM Challenge 2026

Upload Controller (Normalized API Response Processing Layout)
========================================================
*/

"use strict";

const UploadController = {
    supportedFiles: [".txt", ".md", ".csv", ".json", ".pdf", ".docx"],
    indexedDocuments: [],

    async init() {
        this.initializePortalEvents();
        await this.fetchServerDocuments();
        console.log("✅ Live Repository Upload Pipeline Synchronized.");
    },

    initializePortalEvents() {
        // Fallbacks included to safeguard structural DOM mapping variations
        const dropzone = document.getElementById("documentDropzone") || document.querySelector(".dropzone");
        const docPortalInput = document.getElementById("docPortalInput") || document.querySelector("input[type='file']");
        const browseBtn = document.getElementById("browseBtn") || document.querySelector(".primary-btn, .browse-btn");

        if (browseBtn && docPortalInput) {
            browseBtn.addEventListener("click", (e) => {
                if (e.target !== docPortalInput) {
                    e.preventDefault();
                    docPortalInput.click();
                }
            });
        }

        if (docPortalInput) {
            docPortalInput.addEventListener("change", (event) => {
                if (event.target.files && event.target.files.length > 0) {
                    this.uploadFilesToServer(event.target.files);
                }
                docPortalInput.value = ""; // Safely reset file pointer to allow re-uploads of the same file name
            });
        }

        if (!dropzone) {
            console.warn("⚠️ [UploadController] Dropzone container not detected in current view context.");
            return;
        }

        ["dragenter", "dragover"].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.style.background = "rgba(5, 150, 105, 0.15)";
            }, false);
        });

        ["dragleave", "drop"].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.style.background = "transparent";
            }, false);
        });

        dropzone.addEventListener("drop", (e) => {
            if (e.dataTransfer && e.dataTransfer.files.length > 0) {
                this.uploadFilesToServer(e.dataTransfer.files);
            }
        }, false);
    },

    async fetchServerDocuments() {
        try {
            // 🎯 Relative routing used directly to prevent domain/port mismatch glitches
            const res = await fetch('/api/documents');
            if (res.ok) {
                this.indexedDocuments = await res.json();
                this.renderDocumentTable();
            } else {
                console.error("[Repository Sync Error]: Server responded with status", res.status);
            }
        } catch (err) {
            console.error("[Repository Sync Error]", err);
        }
    },

    async uploadFilesToServer(files) {
        if (!files || files.length === 0) return;

        for (let file of Array.from(files)) {
            const extension = file.name.substring(file.name.lastIndexOf(".")).toLowerCase();
            
            if (!this.supportedFiles.includes(extension)) {
                this.notifyUser(`⚠️ Extension ${extension} not supported yet.`, "error");
                continue;
            }

            this.notifyUser(`⏳ Processing & Ingesting ${file.name}...`);

            const formData = new FormData();
            formData.append("file", file);

            try {
                // 🎯 Relative path update ensures requests route securely over port 8000
                console.log(`📡 Streaming payload directly to: /api/documents/upload`);
                const response = await fetch('/api/documents/upload', {
                    method: "POST",
                    body: formData
                });

                const responseData = await response.json();

                if (!response.ok) {
                    throw new Error(responseData.detail || "Server transmission or parsing error.");
                }

                this.notifyUser(`✅ ${file.name} saved and indexed successfully!`);
                await this.fetchServerDocuments(); 

            } catch (error) {
                console.error("[Upload Pipeline Exception]", error);
                this.notifyUser(`❌ Upload failed for ${file.name}: ${error.message}`, "error");
            }
        }
    },

    async deleteDocumentFromServer(filename) {
        this.notifyUser(`⏳ Removing document...`);
        try {
            // 🎯 URL encode the filename token parameter safely to prevent routing breaking on symbols/spaces
            const encodedFilename = encodeURIComponent(filename);
            const response = await fetch(`/api/documents/${encodedFilename}`, {
                method: "DELETE"
            });

            if (response.ok) {
                this.notifyUser("🗑️ Document wiped from workspace index.");
                await this.fetchServerDocuments();
            } else {
                const errData = await response.json().catch(() => ({}));
                throw new Error(errData.detail || "Deletion failed on server side.");
            }
        } catch (err) {
            console.error("[Deletion Pipeline Exception]", err);
            this.notifyUser(`❌ Deletion process failed: ${err.message}`, "error");
        }
    },

    renderDocumentTable() {
        const tableBody = document.getElementById("documentTableBody") || document.querySelector("tbody");
        const countBadge = document.getElementById("indexedCountBadge");

        if (countBadge) countBadge.innerText = `${this.indexedDocuments.length} Files`;
        if (!tableBody) return;

        if (this.indexedDocuments.length === 0) {
            tableBody.innerHTML = `
                <tr>
                    <td colspan="5" style="padding: 30px; text-align: center; color: #a3a3a3;">
                        No reference documents loaded yet. Use the zone above to index files offline.
                    </td>
                </tr>`;
            return;
        }

        tableBody.innerHTML = this.indexedDocuments.map(doc => {
            const displayName = doc.name || doc.filename || "Unnamed Document";
            const displaySize = doc.size || "Unknown Size";
            const displayType = doc.type || "Document";

            // Prevent injection issues by string escaping values dynamically before rendering
            const escapedName = this.escapeHTML(displayName);
            const escapedSize = this.escapeHTML(displaySize);
            const escapedType = this.escapeHTML(displayType);

            return `
                <tr style="border-bottom: 1px solid #2e2e2e;">
                    <td style="padding: 12px; font-weight: 500;">${escapedName}</td>
                    <td style="padding: 12px; color: #a3a3a3;">${escapedSize}</td>
                    <td style="padding: 12px;"><span style="background: #2e2e2e; padding: 2px 6px; border-radius: 4px; font-size: 0.8rem;">${escapedType}</span></td>
                    <td style="padding: 12px; color: #059669;">✨ Ready</td>
                    <td style="padding: 12px; text-align: right;">
                        <button class="primary-btn" style="background: #dc2626; width: auto; padding: 4px 10px; font-size: 0.8rem;" 
                                onclick="UploadController.deleteDocumentFromServer('${escapedName.replace(/'/g, "\\'")}')">Delete</button>
                    </td>
                </tr>
            `;
        }).join("");
    },

    escapeHTML(str) {
        if (typeof str !== 'string') return String(str);
        return str.replace(/[&<>'"]/g, 
            tag => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;' }[tag] || tag)
        );
    },

    notifyUser(msg, type = "info") {
        if (window.UI && typeof window.UI.notify === "function") {
            window.UI.notify(msg, type);
        } else {
            console.log(`[Notification - ${type}] ${msg}`);
        }
    }
};

window.UploadController = UploadController;
console.log("Upload Controller Ready");