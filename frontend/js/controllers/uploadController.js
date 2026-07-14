/*
========================================================

Project    : Local LLM Studio
Version    : 6.5.0 (Production Multi-Format Clean)
Author     : Habib Aliyu Yunus
Competition: Africa Deep Tech Laptop LLM Challenge 2026

Upload Controller (Multi-Format Offline Text Extraction Pipeline)

========================================================
*/

"use strict";

// Configure pdf.js worker location globally
if (window['pdfjs-dist/build/pdf']) {
    window['pdfjs-dist/build/pdf'].GlobalWorkerOptions.workerSrc = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.4.120/pdf.worker.min.js';
}

const UploadController = {
    supportedFiles: [".txt", ".md", ".csv", ".json", ".pdf", ".docx", ".png", ".jpg", ".jpeg"],
    indexedDocuments: [],

    init() {
        const savedDocs = localStorage.getItem("studio_indexed_documents");
        if (savedDocs) {
            try {
                this.indexedDocuments = JSON.parse(savedDocs);
            } catch (e) {
                this.indexedDocuments = [];
            }
        }
        
        this.initializeChatInputEvents();
        this.initializePortalEvents();
        this.renderDocumentTable();
        
        console.log("✅ Multi-Format Upload Controller Synchronized.");
    },

    initializeChatInputEvents() {
        const attachButton = document.getElementById("attachButton");
        const fileInput = document.getElementById("fileInput");
        if (!attachButton || !fileInput) return;

        attachButton.onclick = (e) => {
            e.preventDefault();
            fileInput.click();
        };

        fileInput.onchange = (event) => {
            this.handleFiles(event.target.files, "chat");
            fileInput.value = "";
        };
    },

    initializePortalEvents() {
        const dropzone = document.getElementById("documentDropzone");
        const docPortalInput = document.getElementById("docPortalInput");
        if (!dropzone || !docPortalInput) return;

        docPortalInput.onchange = (event) => {
            this.handleFiles(event.target.files, "portal");
            docPortalInput.value = "";
        };

        ["dragenter", "dragover"].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.style.background = "rgba(5, 150, 105, 0.1)";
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
            this.handleFiles(e.dataTransfer.files, "portal");
        }, false);
    },

    handleFiles(files, source) {
        if (!files || files.length === 0) return;

        Array.from(files).forEach(file => {
            const extension = file.name.substring(file.name.lastIndexOf(".")).toLowerCase();
            
            if (!this.supportedFiles.includes(extension)) {
                this.notifyUser(`⚠️ Extension ${extension} not supported yet.`, "error");
                return;
            }

            console.log(`[Pipeline] Processing ${file.name} via ${source}`);
            this.extractTextSelector(file, extension);
        });
    },

    /* ==========================================
       ROUTING & PARSING STRATEGY SELECTOR
    ========================================= */
    extractTextSelector(file, extension) {
        this.notifyUser(`⏳ Processing ${file.name}...`);

        const reader = new FileReader();

        // Strategy A: Plain Text & Structures
        if ([".txt", ".md", ".csv", ".json"].includes(extension)) {
            reader.onload = (e) => this.saveDocumentRecord(file.name, e.target.result, file.size);
            reader.readAsText(file);
        } 
        // Strategy B: Word Processing Documents (.docx)
        else if (extension === ".docx") {
            reader.onload = (e) => {
                const arrayBuffer = e.target.result;
                if (!window.mammoth) {
                    this.notifyUser("❌ Mammoth Word parser library missing.", "error");
                    return;
                }
                window.mammoth.extractRawText({ arrayBuffer: arrayBuffer })
                    .then((result) => this.saveDocumentRecord(file.name, result.value, file.size))
                    .catch((err) => this.notifyUser("❌ Word file error.", "error"));
            };
            reader.readAsArrayBuffer(file);
        } 
        // Strategy C: Portable Document Format (.pdf)
        else if (extension === ".pdf") {
            reader.onload = async (e) => {
                const typedarray = new Uint8Array(e.target.result);
                if (!window['pdfjs-dist/build/pdf']) {
                    this.notifyUser("❌ PDF.js parser library missing.", "error");
                    return;
                }
                try {
                    const pdf = await window['pdfjs-dist/build/pdf'].getDocument(typedarray).promise;
                    let fullText = "";
                    for (let i = 1; i <= pdf.numPages; i++) {
                        const page = await pdf.getPage(i);
                        const textContent = await page.getTextContent();
                        const pageText = textContent.items.map(item => item.str).join(" ");
                        fullText += pageText + "\n";
                    }
                    this.saveDocumentRecord(file.name, fullText, file.size);
                } catch (err) {
                    this.notifyUser("❌ Error parsing PDF lines.", "error");
                }
            };
            reader.readAsArrayBuffer(file);
        }
        // Strategy D: Image Visual Characters (OCR via Tesseract)
        else if ([".png", ".jpg", ".jpeg"].includes(extension)) {
            reader.onload = () => {
                if (!window.Tesseract) {
                    this.notifyUser("❌ OCR Engine missing.", "error");
                    return;
                }
                window.Tesseract.recognize(file, 'eng')
                    .then(({ data: { text } }) => this.saveDocumentRecord(file.name, text, file.size))
                    .catch(() => this.notifyUser("❌ OCR processing failure.", "error"));
            };
            reader.readAsDataURL(file);
        }
    },

    saveDocumentRecord(fileName, extractedText, rawSize) {
        if (!extractedText || extractedText.trim() === "") {
            this.notifyUser(`⚠️ ${fileName} has no readable text.`, "error");
            return;
        }

        const newDoc = {
            id: "doc_" + Date.now() + "_" + Math.floor(Math.random() * 1000),
            name: fileName,
            size: (rawSize / 1024).toFixed(2) + " KB",
            type: fileName.substring(fileName.lastIndexOf(".")).toUpperCase(),
            status: "Indexed",
            content: extractedText,
            timestamp: new Date().toLocaleString()
        };

        this.indexedDocuments.push(newDoc);
        localStorage.setItem("studio_indexed_documents", JSON.stringify(this.indexedDocuments));
        
        this.notifyUser(`✅ ${fileName} indexed into workspace!`);
        this.renderDocumentTable();
        
        if (window.DashboardController && typeof DashboardController.refresh === "function") {
            DashboardController.refresh();
        }
    },

    renderDocumentTable() {
        const tableBody = document.getElementById("documentTableBody");
        const countBadge = document.getElementById("indexedCountBadge");
        const dashboardDocCount = document.getElementById("documentCount");

        if (countBadge) countBadge.innerText = `${this.indexedDocuments.length} Files`;
        if (dashboardDocCount) dashboardDocCount.innerText = this.indexedDocuments.length;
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

        tableBody.innerHTML = this.indexedDocuments.map(doc => `
            <tr style="border-bottom: 1px solid #2e2e2e;">
                <td style="padding: 12px; font-weight: 500;">${doc.name}</td>
                <td style="padding: 12px; color: #a3a3a3;">${doc.size}</td>
                <td style="padding: 12px;"><span style="background: #2e2e2e; padding: 2px 6px; border-radius: 4px; font-size: 0.8rem;">${doc.type}</span></td>
                <td style="padding: 12px; color: #059669;">✨ ${doc.status}</td>
                <td style="padding: 12px; text-align: right;">
                    <button class="primary-btn" style="background: #dc2626; width: auto; padding: 4px 10px; font-size: 0.8rem;" 
                            onclick="UploadController.deleteDocument('${doc.id}')">Delete</button>
                </td>
            </tr>
        `).join("");
    },

    deleteDocument(id) {
        this.indexedDocuments = this.indexedDocuments.filter(doc => doc.id !== id);
        localStorage.setItem("studio_indexed_documents", JSON.stringify(this.indexedDocuments));
        this.renderDocumentTable();
        
        if (window.DashboardController && typeof DashboardController.refresh === "function") {
            DashboardController.refresh();
        }
        this.notifyUser("🗑️ Document removed from index repository.");
    },

    notifyUser(msg, type = "info") {
        if (window.UI && typeof UI.notify === "function") {
            UI.notify(msg);
        } else {
            console.log(`[Notification] ${msg}`);
        }
    }
};

if (typeof window !== 'undefined') {
    window.UploadController = UploadController;
}

console.log("Upload Controller Ready");