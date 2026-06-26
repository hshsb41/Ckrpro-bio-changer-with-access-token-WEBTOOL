import os
import sys
import re
import json
import requests
from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)

# Premium, Ultra-Compact Minimalist UI Template
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Long Bio Changer</title>
    <!-- Font Awesome Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <!-- Google Inter Font -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-color: #040508;
            --card-color: #0a0b10;
            --card-hover: #0f1017;
            --text-color: #ffffff;
            --text-muted: #747885;
            --primary-gradient: linear-gradient(135deg, #4f46e5 0%, #3b82f6 100%);
            --btn-hover-gradient: linear-gradient(135deg, #4338ca 0%, #2563eb 100%);
            --success-color: #10b981;
            --error-color: #ef4444;
            --font-family: 'Inter', sans-serif;
            --control-height: 38px;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            -webkit-tap-highlight-color: transparent;
            transition: background-color 0.15s ease, transform 0.15s ease, opacity 0.15s ease;
        }

        body {
            background-color: var(--bg-color);
            background-image: radial-gradient(circle at 50% 0%, #101118 0%, #040508 100%);
            color: var(--text-color);
            font-family: var(--font-family);
            padding: 8px;
            display: flex;
            flex-direction: column;
            align-items: center;
            min-height: 100vh;
            justify-content: flex-start;
            -webkit-font-smoothing: antialiased;
        }

        .container {
            width: 100%;
            max-width: 380px;
            display: flex;
            flex-direction: column;
            gap: 6px;
            align-items: center;
            padding-bottom: 20px;
        }

        /* Header redesign */
        .header {
            width: 100%;
            height: 56px;
            display: flex;
            align-items: center;
            justify-content: flex-start;
            padding: 0 16px;
            background: var(--card-color);
            border-radius: 12px;
            margin-bottom: 1px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
        }

        .header-logo {
            width: 28px;
            height: 28px;
            border-radius: 50%;
            object-fit: cover;
            cursor: pointer;
        }

        /* Cards */
        .card {
            background: var(--card-color);
            border-radius: 12px;
            padding: 10px 12px;
            width: 100%;
            border: none;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
            animation: fadeIn 0.15s ease forwards;
        }

        .card:hover {
            background: var(--card-hover);
        }

        .card-title {
            font-size: 10px;
            font-weight: 800;
            color: var(--text-muted);
            letter-spacing: 0.8px;
            text-transform: uppercase;
            margin-bottom: 5px;
            display: flex;
            align-items: center;
            gap: 5px;
        }

        /* Inputs & inner elements */
        .input-group {
            display: flex;
            flex-direction: column;
            gap: 5px;
            width: 100%;
        }

        .input-wrapper {
            position: relative;
            display: flex;
            align-items: center;
            width: 100%;
            background: rgba(255, 255, 255, 0.03);
            border-radius: 8px;
            height: var(--control-height);
            padding-right: 4px;
            padding-left: 10px;
        }

        .input-wrapper:focus-within {
            background: rgba(255, 255, 255, 0.05);
        }

        /* Highlighting Access Token brief animation */
        .highlight-active {
            animation: highlightFade 1s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        }

        @keyframes highlightFade {
            0% { background: rgba(79, 70, 229, 0.35); }
            100% { background: rgba(255, 255, 255, 0.03); }
        }

        .input-wrapper input {
            flex: 1;
            background: transparent;
            border: none;
            outline: none;
            color: #ffffff;
            font-size: 11px;
            height: 100%;
            padding: 0;
            font-family: var(--font-family);
        }

        .input-wrapper input::placeholder {
            color: #51545e;
        }

        .clear-icon {
            color: var(--text-muted);
            cursor: pointer;
            padding: 6px;
            font-size: 11px;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .clear-icon:hover {
            color: #ffffff;
        }

        /* Textarea control */
        .textarea-field {
            background: rgba(255, 255, 255, 0.03);
            color: #ffffff;
            border: none;
            border-radius: 8px;
            padding: 8px 10px;
            font-size: 11px;
            width: 100%;
            min-height: 46px;
            outline: none;
            font-family: var(--font-family);
            resize: none;
            line-height: 1.4;
        }

        .textarea-field:focus {
            background: rgba(255, 255, 255, 0.05);
        }

        .textarea-field::placeholder {
            color: #51545e;
        }

        /* Dropdown custom height */
        .dropdown {
            background: rgba(255, 255, 255, 0.03);
            color: #ffffff;
            border: none;
            border-radius: 8px;
            padding: 0 10px;
            font-size: 11px;
            width: 100%;
            height: var(--control-height);
            outline: none;
            cursor: pointer;
            appearance: none;
            background-image: url("data:image/svg+xml;utf8,<svg fill='white' height='16' viewBox='0 0 24 24' width='16' xmlns='http://www.w3.org/2000/svg'><path d='M7 10l5 5 5-5z'/></svg>");
            background-repeat: no-repeat;
            background-position: right 10px center;
        }

        .dropdown:focus {
            background-color: rgba(255, 255, 255, 0.05);
        }

        /* Toolbar styles */
        .toolbar {
            display: flex;
            gap: 2px;
            background: rgba(255, 255, 255, 0.01);
            padding: 2px;
            border-radius: 6px;
            width: 100%;
            overflow-x: auto;
            scrollbar-width: none;
            margin-bottom: 2px;
        }

        .toolbar::-webkit-scrollbar {
            display: none;
        }

        .toolbar-btn {
            background: transparent;
            border: none;
            color: var(--text-muted);
            padding: 5px;
            border-radius: 5px;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 9px;
            font-weight: 700;
            gap: 3px;
            flex: 1;
            min-width: 38px;
        }

        .toolbar-btn:hover {
            background: rgba(255, 255, 255, 0.04);
            color: #ffffff;
        }

        .char-counter {
            font-size: 9px;
            color: var(--text-muted);
            text-align: right;
            margin-top: 1px;
            font-weight: 500;
        }

        /* Color Codes Section Grid */
        .color-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 4px;
            width: 100%;
        }

        .color-tile {
            height: 22px;
            border-radius: 5px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 8px;
            font-weight: 800;
            cursor: pointer;
            user-select: none;
        }

        /* Button Structures */
        .btn-row {
            display: flex;
            gap: 6px;
            width: 100%;
            margin-top: 2px;
            align-items: center;
            justify-content: flex-start;
        }

        .btn {
            background: rgba(255, 255, 255, 0.04);
            color: #ffffff;
            border: none;
            height: var(--control-height);
            border-radius: 8px; /* Rounded corners */
            font-size: 11px;
            font-weight: 700;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 5px;
            padding: 0 10px;
            width: auto;
            flex: 1; /* Match Convert, Paste, Clear sizing exactly */
        }

        .btn:hover:not(:disabled) {
            background: rgba(255, 255, 255, 0.07);
        }

        .btn:active:not(:disabled) {
            transform: scale(0.97);
        }

        .btn:disabled {
            opacity: 0.4;
            cursor: not-allowed;
        }

        .btn-gradient {
            background: var(--primary-gradient);
        }

        .btn-gradient:hover:not(:disabled) {
            background: var(--btn-hover-gradient);
        }

        .btn-large {
            width: 100%;
            height: 38px;
            font-size: 11px;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-top: 2px;
        }

        /* Token Response Card specific style */
        .token-response-card {
            margin-top: 8px;
            background: rgba(255, 255, 255, 0.02);
            border-radius: 8px;
            padding: 8px 10px;
            display: flex;
            flex-direction: column;
            gap: 4px;
            align-items: center;
            width: 100%;
            animation: fadeInUp 0.2s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        }

        .token-response-header {
            font-size: 9px;
            font-weight: 800;
            color: var(--text-muted);
            letter-spacing: 1px;
            text-transform: uppercase;
        }

        .token-response-val {
            font-size: 10px;
            font-weight: 700;
            color: #ffffff;
            word-break: break-all;
            text-align: center;
            font-family: monospace;
            background: rgba(0, 0, 0, 0.2);
            padding: 4px 6px;
            border-radius: 4px;
            width: 100%;
        }

        .btn-card-copy {
            height: 28px !important;
            font-size: 9px !important;
            padding: 0 10px !important;
            background: var(--primary-gradient) !important;
            border-radius: 6px !important;
            width: auto !important;
            flex: none !important;
            margin-top: 4px;
        }

        /* External Access Link Button */
        .btn-extra {
            background: rgba(255, 255, 255, 0.02);
            color: #ffffff;
            font-size: 9px;
            font-weight: 700;
            padding: 6px 12px;
            border-radius: 20px;
            border: none;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 5px;
            text-decoration: none;
        }

        .btn-extra:hover {
            background: rgba(255, 255, 255, 0.05);
        }

        /* Response Card Layout */
        .response-card {
            background: #06070a;
            border-radius: 12px;
            padding: 10px 12px;
            width: 100%;
            display: none;
            flex-direction: column;
            gap: 5px;
            font-size: 11px;
            font-weight: 700;
            color: #ffffff;
            border: none;
            box-shadow: none;
            animation: fadeInUp 0.25s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        }

        .response-row {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            padding: 3px 0;
            gap: 12px;
        }

        .response-row:not(:last-child) {
            border-bottom: 1px solid rgba(255, 255, 255, 0.01);
        }

        .response-label {
            color: var(--text-muted);
            font-weight: 500;
            flex-shrink: 0;
            display: flex;
            align-items: center;
            gap: 4px;
        }

        .response-value {
            text-align: right;
            word-break: break-all;
        }

        .badge {
            padding: 2px 5px;
            border-radius: 3px;
            font-size: 8px;
            font-weight: 800;
            text-transform: uppercase;
        }

        .badge-success {
            background: rgba(16, 185, 129, 0.12);
            color: #10b981;
        }

        .badge-failed {
            background: rgba(239, 68, 68, 0.12);
            color: #ef4444;
        }

        .extra-card {
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 4px;
        }

        /* Toast Styling */
        .toast-container {
            position: fixed;
            bottom: 70px;
            left: 50%;
            transform: translateX(-50%);
            z-index: 10000;
            display: flex;
            flex-direction: column;
            gap: 4px;
            pointer-events: none;
            width: 90%;
            max-width: 260px;
        }

        .toast {
            background: rgba(8, 9, 13, 0.95);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
            color: #ffffff;
            padding: 8px 12px;
            border-radius: 8px;
            font-size: 10px;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 5px;
            opacity: 0;
            transform: translateY(10px);
            pointer-events: auto;
        }

        .toast.show {
            opacity: 1;
            transform: translateY(0);
        }

        .toast-success i {
            color: var(--success-color);
        }

        .toast-error i {
            color: var(--error-color);
        }

        .spinner {
            border: 2px solid rgba(255, 255, 255, 0.15);
            border-top: 2px solid #ffffff;
            border-radius: 50%;
            width: 12px;
            height: 12px;
            animation: spin 0.6s linear infinite;
            display: inline-block;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(4px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .hidden {
            display: none !important;
        }
    </style>
</head>
<body>

    <div class="container">
        <!-- Compact Header -->
        <div class="header">
            <a href="https://wa.me/9779840825493" target="_blank" style="display: flex; align-items: center; text-decoration: none;">
                <img class="header-logo" src="https://i.ibb.co/Y4KjTgvP/Picsart-26-02-07-02-21-57-621.jpg" alt="Logo" loading="lazy">
            </a>
        </div>

        <!-- Section 1: Eat Token Input -->
        <div class="card">
            <div class="card-title">
                <i class="fa-solid fa-cookie-bite"></i> Eat Token
            </div>
            <div class="input-group">
                <div class="input-wrapper">
                    <input type="text" id="eatTokenInput" placeholder="Paste Eat Token..." autocomplete="off">
                    <span class="clear-icon hidden" id="clearEat"><i class="fa-solid fa-xmark"></i></span>
                </div>
                <div class="btn-row">
                    <button id="btnPasteEat" class="btn"><i class="fa-solid fa-clipboard"></i> Paste</button>
                    <button id="btnClearEat" class="btn"><i class="fa-solid fa-trash"></i> Clear</button>
                    <button id="btnConvert" class="btn btn-gradient">
                        <span id="btnConvertText" style="display: inline-flex; align-items: center; gap: 5px;"><i class="fa-solid fa-key"></i> Convert</span>
                        <span id="btnConvertSpinner" class="spinner hidden"></span>
                    </button>
                </div>
                
                <!-- Token Conversion Response Card -->
                <div id="tokenResponseCard" class="token-response-card hidden">
                    <div class="token-response-header">ACCESS TOKEN</div>
                    <div id="tokenResponseVal" class="token-response-val"></div>
                    <button id="btnCopyTokenCard" class="btn btn-card-copy">📋 Copy</button>
                </div>
            </div>
        </div>

        <!-- Section 2: Access Token Input -->
        <div class="card">
            <div class="card-title">
                <i class="fa-solid fa-user-lock"></i> Access Token
            </div>
            <div class="input-group">
                <div class="input-wrapper" id="accessInputWrapper">
                    <input type="text" id="access_token" placeholder="Access Token..." autocomplete="off">
                    <span class="clear-icon hidden" id="clearAccess"><i class="fa-solid fa-xmark"></i></span>
                </div>
                <div class="btn-row">
                    <button id="btnCopyAccess" class="btn"><i class="fa-solid fa-copy"></i> Copy</button>
                    <button id="btnClearAccess" class="btn"><i class="fa-solid fa-trash"></i> Clear</button>
                </div>
            </div>
        </div>

        <!-- Section 3: Long Bio Area -->
        <div class="card">
            <div class="card-title">
                <i class="fa-solid fa-pen-fancy"></i> Long Bio
            </div>
            
            <div class="toolbar">
                <button class="toolbar-btn" onclick="insertFormat('b')"><i class="fa-solid fa-bold"></i> Bold</button>
                <button class="toolbar-btn" onclick="insertFormat('i')"><i class="fa-solid fa-italic"></i> Italic</button>
                <button class="toolbar-btn" onclick="insertFormat('u')"><i class="fa-solid fa-underline"></i> Underline</button>
                <button class="toolbar-btn" onclick="insertFormat('s')"><i class="fa-solid fa-strikethrough"></i> Strike</button>
                <button class="toolbar-btn" onclick="insertFormat('c')"><i class="fa-solid fa-code"></i> Code</button>
                <button class="toolbar-btn" onclick="insertFormat('q')"><i class="fa-solid fa-quote-left"></i> Quote</button>
            </div>

            <div class="input-group">
                <textarea id="bioTextarea" class="textarea-field" placeholder="Write Long Bio..."></textarea>
                <div class="char-counter" id="charCounter">0 Characters</div>
                <div class="btn-row">
                    <button id="btnCopyBio" class="btn">
                        <i class="fa-solid fa-copy"></i> Copy Bio
                    </button>
                    <button id="btnClearBio" class="btn">
                        <i class="fa-solid fa-trash"></i> Clear Bio
                    </button>
                </div>
            </div>
        </div>

        <!-- Section 4: Color Picker Grid -->
        <div class="card">
            <div class="card-title">
                <i class="fa-solid fa-palette"></i> Color Codes
            </div>
            <div class="color-grid" id="colorGrid"></div>
        </div>

        <!-- Section 5: Region Selection -->
        <div class="card">
            <div class="card-title">
                <i class="fa-solid fa-earth-americas"></i> Region Dropdown
            </div>
            <select id="regionSelect" class="dropdown">
                <option value="BD" selected>BD</option>
                <option value="SG">SG</option>
                <option value="ID">ID</option>
                <option value="BR">BR</option>
                <option value="VN">VN</option>
                <option value="TH">TH</option>
                <option value="PH">PH</option>
                <option value="PK">PK</option>
                <option value="IN">IN</option>
            </select>
        </div>

        <!-- Section 6: Set Long Bio Button (Exactly One Button Exists) -->
        <div style="width: 100%;">
            <button id="btnSetBio" class="btn btn-gradient btn-large">
                <span id="btnSetText"><i class="fa-solid fa-upload"></i> Set Long Bio</span>
                <span id="btnSetSpinner" class="spinner hidden"></span>
            </button>
        </div>

        <!-- Response Card Display -->
        <div id="responseCard" class="response-card">
            <div class="response-row">
                <span class="response-label"><i class="fa-solid fa-circle-check"></i> Status</span>
                <span id="respStatus" class="response-value"></span>
            </div>
            <div class="response-row">
                <span class="response-label"><i class="fa-solid fa-user"></i> UID</span>
                <span id="respUid" class="response-value">-</span>
            </div>
            <div class="response-row">
                <span class="response-label"><i class="fa-solid fa-earth-americas"></i> Region</span>
                <span id="respRegion" class="response-value">-</span>
            </div>
            <div class="response-row">
                <span class="response-label"><i class="fa-solid fa-pen-nib"></i> Bio</span>
                <span id="respBio" class="response-value" style="white-space: pre-wrap;">-</span>
            </div>
        </div>

        <!-- Extra Ticket Card Link -->
        <div class="extra-card">
            <a href="https://ticket.kiosgamer.co.id/" target="_blank" class="btn-extra">
                <i class="fa-solid fa-ticket"></i> Get Eat Token
            </a>
        </div>
    </div>

    <!-- Toast Notifications Grid -->
    <div id="toastContainer" class="toast-container"></div>

    <script>
        const colorsList = [
            "FFFFFF", "000000", "FF0000", "00FF00", "0000FF", 
            "FFFF00", "FF00FF", "00FFFF", "FFA500", "800080", 
            "FFC0CB", "808080", "A52A2A", "7FFF00", "FFD700", 
            "40E0D0", "8A2BE2", "DC143C", "00CED1", "ADFF2F",
            "FF8C00", "FF1493", "00FF7F", "1E90FF"
        ];

        function showToast(message, type = 'success') {
            const container = document.getElementById('toastContainer');
            const toast = document.createElement('div');
            toast.className = `toast toast-${type}`;
            const icon = type === 'success' 
                ? '<i class="fa-solid fa-circle-check"></i>' 
                : '<i class="fa-solid fa-circle-exclamation"></i>';
            toast.innerHTML = `${icon}<span>${message}</span>`;
            container.appendChild(toast);
            
            toast.offsetHeight; 
            toast.classList.add('show');
            
            setTimeout(() => {
                toast.classList.remove('show');
                setTimeout(() => toast.remove(), 200);
            }, 2500);
        }

        function getContrastYIQ(hexcolor){
            hexcolor = hexcolor.replace("#", "");
            const r = parseInt(hexcolor.substr(0,2),16);
            const g = parseInt(hexcolor.substr(2,2),16);
            const b = parseInt(hexcolor.substr(4,2),16);
            const yiq = ((r*299)+(g*587)+(b*114))/1000;
            return (yiq >= 128) ? '#000000' : '#ffffff';
        }

        function initColorGrid() {
            const grid = document.getElementById('colorGrid');
            grid.innerHTML = '';
            colorsList.forEach(color => {
                const box = document.createElement('div');
                box.className = 'color-tile';
                box.style.backgroundColor = `#${color}`;
                box.style.color = getContrastYIQ(color);
                box.textContent = `[${color}]`;
                
                box.addEventListener('click', () => {
                    const code = `[${color}]`;
                    navigator.clipboard.writeText(code).then(() => {
                        showToast('Copied', 'success');
                    }).catch(() => {
                        showToast('Could not copy', 'error');
                    });
                    insertTextIntoBio(code);
                });
                grid.appendChild(box);
            });
        }

        function insertFormat(tag) {
            const textarea = document.getElementById('bioTextarea');
            const start = textarea.selectionStart;
            const end = textarea.selectionEnd;
            const text = textarea.value;
            const selectedText = text.substring(start, end);
            
            let insertion = selectedText.length > 0 ? `[${tag}]${selectedText}[/${tag}]` : `[${tag}]`;
            textarea.value = text.substring(0, start) + insertion + text.substring(end);
            textarea.focus();
            const newPos = start + insertion.length;
            textarea.setSelectionRange(newPos, newPos);
            updateCharCount();
            autoResizeTextarea(textarea);
        }

        function insertTextIntoBio(textToInsert) {
            const textarea = document.getElementById('bioTextarea');
            const start = textarea.selectionStart;
            const end = textarea.selectionEnd;
            const text = textarea.value;
            
            textarea.value = text.substring(0, start) + textToInsert + text.substring(end);
            textarea.focus();
            const newPos = start + textToInsert.length;
            textarea.setSelectionRange(newPos, newPos);
            updateCharCount();
            autoResizeTextarea(textarea);
        }

        const bioTextarea = document.getElementById('bioTextarea');
        function autoResizeTextarea(element) {
            element.style.height = 'auto';
            element.style.height = (element.scrollHeight) + 'px';
        }
        bioTextarea.addEventListener('input', function() {
            autoResizeTextarea(this);
            updateCharCount();
        });

        function updateCharCount() {
            document.getElementById('charCounter').textContent = `${bioTextarea.value.length} Characters`;
        }

        function setConvertLoading(isLoading) {
            const btn = document.getElementById('btnConvert');
            const text = document.getElementById('btnConvertText');
            const spinner = document.getElementById('btnConvertSpinner');
            
            btn.disabled = isLoading;
            document.getElementById('btnPasteEat').disabled = isLoading;
            document.getElementById('btnClearEat').disabled = isLoading;
            
            if (isLoading) {
                text.classList.add('hidden');
                spinner.classList.remove('hidden');
            } else {
                text.classList.remove('hidden');
                spinner.classList.add('hidden');
            }
        }

        function setBioLoading(isLoading) {
            const dBtn = document.getElementById('btnSetBio');
            const dText = document.getElementById('btnSetText');
            const dSpinner = document.getElementById('btnSetSpinner');

            dBtn.disabled = isLoading;

            if (isLoading) {
                dText.classList.add('hidden');
                dSpinner.classList.remove('hidden');
            } else {
                dText.classList.remove('hidden');
                dSpinner.classList.add('hidden');
            }
        }

        document.addEventListener('DOMContentLoaded', () => {
            initColorGrid();
            autoResizeTextarea(bioTextarea);
            updateCharCount();
            
            const eatInput = document.getElementById('eatTokenInput');
            const accessInput = document.getElementById('access_token');
            const accessWrapper = document.getElementById('accessInputWrapper');
            const clearEat = document.getElementById('clearEat');
            const clearAccess = document.getElementById('clearAccess');
            const tokenResponseCard = document.getElementById('tokenResponseCard');
            const tokenResponseVal = document.getElementById('tokenResponseVal');

            // Toggle visibility of clear icon
            eatInput.addEventListener('input', () => {
                if (eatInput.value.length > 0) {
                    clearEat.classList.remove('hidden');
                } else {
                    clearEat.classList.add('hidden');
                }
            });

            clearEat.addEventListener('click', () => {
                eatInput.value = '';
                clearEat.classList.add('hidden');
                tokenResponseCard.classList.add('hidden');
                eatInput.focus();
            });

            accessInput.addEventListener('input', () => {
                if (accessInput.value.length > 0) {
                    clearAccess.classList.remove('hidden');
                } else {
                    clearAccess.classList.add('hidden');
                }
            });

            clearAccess.addEventListener('click', () => {
                accessInput.value = '';
                clearAccess.classList.add('hidden');
                accessInput.focus();
            });
            
            // Clipboard functions
            document.getElementById('btnPasteEat').addEventListener('click', async () => {
                try {
                    const text = await navigator.clipboard.readText();
                    eatInput.value = text.trim();
                    clearEat.classList.remove('hidden');
                    showToast('Pasted', 'success');
                } catch (err) {
                    showToast('Clipboard access blocked. Paste manually.', 'error');
                }
            });

            document.getElementById('btnClearEat').addEventListener('click', () => {
                eatInput.value = '';
                clearEat.classList.add('hidden');
                tokenResponseCard.classList.add('hidden');
                showToast('Cleared Eat Token', 'success');
            });

            document.getElementById('btnCopyAccess').addEventListener('click', () => {
                const token = accessInput.value.trim();
                if (!token) {
                    showToast('Field is empty', 'error');
                    return;
                }
                navigator.clipboard.writeText(token).then(() => {
                    showToast('Copied', 'success');
                });
            });

            document.getElementById('btnClearAccess').addEventListener('click', () => {
                accessInput.value = '';
                clearAccess.classList.add('hidden');
                showToast('Cleared Access Token', 'success');
            });

            // Conversion, Binding, and strict state propagation with NO raw/JSON popups
            document.getElementById('btnConvert').addEventListener('click', async () => {
                const eatToken = eatInput.value.trim();
                if (!eatToken) {
                    showToast('Please enter an Eat Token', 'error');
                    return;
                }
                
                setConvertLoading(true);

                try {
                    const res = await fetch("/convert", { 
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ eat_token: eatToken })
                    });
                    const data = await res.json();

                    if (data.success) {
                        const token = data.access_token;
                        
                        // 1. Show only the clean Response Card with the token wrapped in quotes [5]
                        tokenResponseVal.textContent = `"${token}"`;
                        tokenResponseCard.classList.remove('hidden');

                        // 2. Automatically update & bind the input textbox
                        const input = document.querySelector("#access_token");
                        input.removeAttribute("readonly");
                        input.removeAttribute("disabled");
                        input.value = token;

                        // 3. Dispatch native DOM sync events
                        input.dispatchEvent(new Event("input", { bubbles: true }));
                        input.dispatchEvent(new Event("change", { bubbles: true }));

                        // 4. Set Focus
                        input.focus();

                        // 5. Update layout details
                        clearAccess.classList.remove('hidden');

                        // 6. Briefly highlight background wrapper
                        accessWrapper.classList.add('highlight-active');
                        setTimeout(() => {
                            accessWrapper.classList.remove('highlight-active');
                        }, 1000);

                        // 7. Success Toast message only
                        showToast('✅ Access Token Generated Successfully', 'success');
                    } else {
                        throw new Error(data.message || '❌ Conversion failed. Try again.');
                    }
                } catch (err) {
                    showToast(err.message, 'error');
                } finally {
                    setConvertLoading(false);
                }
            });

            // Copy Access Token inside custom card
            document.getElementById('btnCopyTokenCard').addEventListener('click', () => {
                // Extracts the raw token strip of the wrapping double quotes
                const rawVal = tokenResponseVal.textContent;
                const tokenVal = rawVal.replace(/^"|"$/g, '');
                if (tokenVal) {
                    navigator.clipboard.writeText(tokenVal).then(() => {
                        showToast('✅ Copied', 'success');
                    }).catch(() => {
                        showToast('Clipboard block. Copy manually.', 'error');
                    });
                }
            });

            // Bio manipulation tools
            document.getElementById('btnCopyBio').addEventListener('click', () => {
                const bioVal = bioTextarea.value.trim();
                if (!bioVal) {
                    showToast('Field is empty', 'error');
                    return;
                }
                navigator.clipboard.writeText(bioVal).then(() => {
                    showToast('Bio copied', 'success');
                });
            });

            document.getElementById('btnClearBio').addEventListener('click', () => {
                bioTextarea.value = '';
                updateCharCount();
                autoResizeTextarea(bioTextarea);
                showToast('Cleared Bio', 'success');
            });

            const executeBioSubmission = () => {
                const access = accessInput.value.trim();
                const bio = bioTextarea.value.trim();
                const region = document.getElementById('regionSelect').value;

                if (!access) {
                    showToast('Access Token required', 'error');
                    return;
                }
                if (!bio) {
                    showToast('Bio cannot be empty', 'error');
                    return;
                }

                setBioLoading(true);

                fetch('/set_bio', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ access, bio, region })
                })
                .then(res => {
                    return res.json().then(data => {
                        if (!res.ok) {
                            throw new Error(data.error || 'API Error');
                        }
                        return data;
                    });
                })
                .then(data => {
                    renderResponseCard(data, bio, region);
                    showToast('Update executed', 'success');
                })
                .catch(err => {
                    showToast(err.message || 'Unable to save Bio', 'error');
                })
                .finally(() => {
                    setBioLoading(false);
                });
            };

            document.getElementById('btnSetBio').addEventListener('click', executeBioSubmission);
        });

        function renderResponseCard(data, localBio, localRegion) {
            const card = document.getElementById('responseCard');
            const respStatus = document.getElementById('respStatus');
            const respUid = document.getElementById('respUid');
            const respRegion = document.getElementById('respRegion');
            const respBio = document.getElementById('respBio');

            let isSuccess = false;
            let statusLabel = 'Failed';

            if (data.status === 'success' || data.success === true || (data.status && data.status.toString().toLowerCase().includes('success'))) {
                isSuccess = true;
                statusLabel = 'Success';
            } else if (data.raw_response && data.raw_response.toLowerCase().includes('success')) {
                isSuccess = true;
                statusLabel = 'Success';
            } else if (data.status) {
                statusLabel = data.status;
                if (statusLabel.toLowerCase() === 'success') isSuccess = true;
            }

            if (isSuccess) {
                respStatus.innerHTML = '<span class="badge badge-success">✅ Success</span>';
            } else {
                respStatus.innerHTML = `<span class="badge badge-failed">❌ ${statusLabel}</span>`;
            }

            const uidVal = data.uid || data.UID || data.player_id || data.id || 'N/A';
            const regionVal = data.region || data.zone || localRegion || 'N/A';
            const bioVal = data.bio || data.signature || data.new_bio || localBio || 'N/A';

            respUid.textContent = uidVal;
            respRegion.textContent = regionVal.toUpperCase();
            respBio.textContent = bioVal;

            card.style.display = 'flex';
            card.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        }
    </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route("/convert", methods=["POST"])
def convert_token():
    payload = request.get_json() or {}
    eat_token = payload.get("eat_token", "").strip()
    
    if not eat_token:
        return jsonify({"success": False, "message": "❌ Please enter an Eat Token"}), 400
    
    url = "https://eat-to-access-api-pi.vercel.app/token"
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/json,text/plain,*/*"
    }
    
    try:
        response = requests.get(
            url,
            params={"eat_token": eat_token},
            timeout=30,
            headers=headers
        )
        
        text = response.text
        print(f"[VERCEL LOG] API HTTP Status: {response.status_code}", file=sys.stderr, flush=True)
        print(f"[VERCEL LOG] API Raw Content: {text}", file=sys.stderr, flush=True)
        
        # EXTRACT TOKEN EXACTLY AS REQUESTED [1, 5]
        match = re.search(r'"access_token"\s*:\s*([A-Za-z0-9]+)', text)
        
        if not match:
            match = re.search(r'access_token"\s*:\s*"([^"]+)"', text)
            
        if match:
            access_token = match.group(1)
            return jsonify({
                "success": True,
                "access_token": access_token
            })
            
        return jsonify({
            "success": False,
            "message": "Access Token Not Found"
        }), 400

    except requests.exceptions.Timeout:
        return jsonify({"success": False, "message": "❌ API Timeout"}), 504
    except requests.exceptions.ConnectionError:
        return jsonify({"success": False, "message": "❌ Unable to Reach Server"}), 503
    except Exception as e:
        return jsonify({"success": False, "message": f"❌ Unexpected Error: {str(e)}"}), 500

@app.route("/set_bio", methods=["POST"])
def set_bio():
    payload = request.get_json() or {}
    access = payload.get("access", "").strip()
    bio = payload.get("bio", "").strip()
    region = payload.get("region", "").strip()

    if not access or not bio or not region:
        return jsonify({"error": "❌ Missing required inputs"}), 400

    user_agent = request.headers.get("User-Agent", "Mozilla/5.0")
    headers = {"User-Agent": user_agent}
    url = "https://bio-changer-api-ob54.vercel.app/bio_upload"
    params = {
        "access": access,
        "bio": bio,
        "region": region
    }

    try:
        response = requests.get(url, params=params, headers=headers, timeout=30)
        
        print(f"[DEBUG] Set Bio Status: {response.status_code}", file=sys.stderr, flush=True)
        print(f"[DEBUG] Set Bio Body: {response.text}", file=sys.stderr, flush=True)

        if response.status_code == 408 or response.status_code == 504:
            return jsonify({"error": "❌ API Timeout"}), 408
            
        if response.status_code != 200:
            return jsonify({"error": f"❌ Server returned {response.status_code}"}), response.status_code
        
        try:
            return jsonify(response.json())
        except Exception:
            raw_text = response.text.strip()
            status = "success" if "success" in raw_text.lower() or "ok" in raw_text.lower() else "failed"
            return jsonify({
                "status": status,
                "raw_response": raw_text
            })
            
    except requests.exceptions.Timeout:
        return jsonify({"error": "❌ API Timeout"}), 504
    except requests.exceptions.ConnectionError:
        return jsonify({"error": "❌ Unable to Reach Server"}), 503
    except Exception as e:
        return jsonify({"error": f"❌ Unexpected Error: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)