# AetherLink — WiFi Management Software Website

A modern, fully bilingual (English + Kiswahili) marketing website for a complete WiFi management platform.

---

## 📁 Project Structure

```
aetherlink-website/
│
├── index.html          # Main HTML page
├── css/
│   └── styles.css      # Custom styles
├── js/
│   └── main.js         # Language switching, FAQ, payment modal
└── README.md           # This file
```

---

## ✨ Features

- **Full English ↔ Kiswahili language switch** (top right buttons)
- Responsive design (mobile, tablet, desktop)
- Hero section with dashboard mockup
- 9 feature cards
- How it Works (3 steps)
- Pricing plans (Free / Professional / Enterprise)
- Payment guidance modal (M-Pesa, Cards, Bank Transfer)
- FAQ section (also switches language)
- Clean modern design with Tailwind CSS

---

## 🚀 How to Put This on GitHub (Step-by-Step)

### 1. Create a new repository on GitHub

1. Go to [https://github.com/new](https://github.com/new)
2. Repository name: `aetherlink-website` (or any name you like)
3. Choose **Public**
4. **Do NOT** check “Add a README file”
5. Click **Create repository**

### 2. Download / Copy these files

Copy the entire folder structure above into a folder on your computer.

### 3. Upload to GitHub using the website (easiest method)

1. On your new empty repository page, click **uploading an existing file**
2. Drag and drop these files/folders:
   - `index.html`
   - `css` folder (with `styles.css` inside)
   - `js` folder (with `main.js` inside)
   - `README.md`
3. Write a commit message, for example: `Initial commit - AetherLink website`
4. Click **Commit changes**

### 4. (Optional) Enable GitHub Pages to make the website live

1. Go to your repository → **Settings** → **Pages** (left sidebar)
2. Under **Source**, select **Deploy from a branch**
3. Branch: `main` → Folder: `/ (root)`
4. Click **Save**
5. After 1–2 minutes your site will be live at:  
   `https://YOUR-USERNAME.github.io/aetherlink-website/`

---

## 🖥️ How to Test Locally

1. Download all files
2. Open `index.html` in any browser (Chrome, Firefox, Edge, Safari)
3. Click the **EN / SW** buttons to switch language
4. Click any pricing button or “How to Pay” to open the payment modal

No build tools or server needed — it works as pure HTML/CSS/JS.

---

## ✏️ Things You Should Customize

| Item | Where to change |
|------|-----------------|
| M-Pesa Business Number | `index.html` → Payment Modal section (search for `400400`) |
| Bank details | Same payment modal |
| WhatsApp number | Search for `+254 700 000 000` |
| Email addresses | Search for `aetherlink.example` |
| Pricing amounts | Inside the Pricing section in `index.html` |
| Product name / logo | Search for `AetherLink` |

---

## 🛠 Technologies Used

- HTML5
- Tailwind CSS (via CDN)
- Vanilla JavaScript
- Font Awesome icons
- Google Fonts (Inter)

---

## 📄 License

All rights are reserved by the creator.
