# 🏏 CricHD App v8.0

**CricHD App v8.0** is a modern, responsive cricket streaming web application inspired by **CricHD**.
It allows users to watch live matches, check live scores, explore upcoming fixtures, and toggle between **dark and light modes** — all in a sleek, fast, and mobile-friendly interface.

---

## 🚀 Features

### 🎥 Live Streaming

* Watch live cricket matches directly on the platform.
* Organized stream grid with multiple stream options per match.
* Embedded video player with mute, fullscreen, and autoplay options.

### 📊 Live Scores & Fixtures

* Real-time match score updates.
* Upcoming match listings and results.

### 🌗 Dark/Light Mode

* One-click toggle between dark and light UI themes.
* Smooth transitions and theme memory using local storage.

### 📱 Responsive Design

* Optimized for desktop, tablet, and mobile users.
* Adaptive stream layout using **Bootstrap 5** and **custom CSS**.

### 📰 Match Highlights & News (Optional Section)

* Space for integrating latest cricket headlines or highlights (can be connected to an API later).

---

## 🧩 Tech Stack

| Category               | Technology                                       |
| ---------------------- | ------------------------------------------------ |
| **Frontend**           | HTML5, CSS3, JavaScript, Bootstrap 5, jQuery     |
| **Backend (optional)** | Node.js / Express.js *(if applicable)*           |
| **Streaming Source**   | Embedded iframe or third-party streams           |
| **Design Tools**       | Custom CSS with modern layout inspired by CricHD |
| **Version**            | 8.0                                              |

---

## ⚙️ Installation & Setup

1. **Download or Clone this Repository**

   ```bash
   git clone https://github.com/yourusername/crichd-app.git
   cd crichd-app
   ```

2. **Unzip the Project (if downloaded as ZIP)**

   ```
   crichd-app 8.0/
   ```

3. **Open the App**

   * Simply open `index.html` in your browser
   * or serve locally using a lightweight server:

     ```bash
     npx live-server
     ```
   * Access via: `http://localhost:8080`

4. **(Optional)** If using Express.js backend:

   ```bash
   npm install
   node server.js
   ```

---

## 📁 Folder Structure

```
crichd-app 8.0/
│
├── index.html               # Main homepage
├── /css/
│   ├── style.css            # Custom styles
│   └── dark-mode.css        # Theme-specific styles
│
├── /js/
│   ├── script.js            # Core app logic
│   ├── toggle-theme.js      # Dark/Light mode logic
│   └── live-scores.js       # (Optional) Live score script
│
├── /assets/
│   ├── /images/             # Icons, banners, thumbnails
│   └── /videos/             # Stream/test videos
│
├── /streams/
│   └── match1.html          # Example stream page
│
└── README.md
```

---

## 💡 Future Enhancements

* 🧠 Add AI-powered live commentary or sentiment analysis.
* 📺 Integrate real live score APIs (e.g., ESPN, CricAPI, RapidAPI).
* 📱 Build a PWA (Progressive Web App) version.
* 🕹️ Add “Watch Highlights” and “Player Stats” sections.

---

## 🧑‍💻 Author

**Developed by:** Hammad Amir
**Version:** 8.0
**GitHub:** [github.com/hammadamir](https://github.com/hammadamir) *(replace with your actual username)*

---

## 🪪 License

This project is for **educational and personal use only**.
Streaming links are **not hosted** by this app — all external links belong to their respective content providers.

---

## 🖼️ Screenshots

*(Add screenshots of your homepage, stream grid, and dark/light modes here)*

```
/assets/screenshots/
│
├── homepage-light.png
├── homepage-dark.png
└── stream-page.png
```
