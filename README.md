# ADGIPS Central Library: Library Management System

B.Tech (CSE) minor project by Anish (04815612723) and Amardeep Nayan (03915612723), supervised by Ms. Sunidhi.

A complete front-end library system: catalogue search, member accounts, issue / return / renew / reserve, fine calculation, librarian panel with reports, and an AI book finder that suggests books for an interest and shows the rack and shelf on a floor plan.

## How to run in VS Code

1. Unzip the folder and open it in VS Code (File > Open Folder).
2. Either double-click `index.html` to open it in your browser, or install the **Live Server** extension, right-click `index.html` and choose **Open with Live Server** (the page refreshes every time you save).

No installation, build step or internet connection is needed, except for the Google Fonts, which fall back to system fonts when offline.

## Demo logins

| Role | ID | Password |
|---|---|---|
| Librarian | `admin` | `admin123` |
| Student | `04815612723` | `student123` |

Data is stored in your browser (localStorage). Use **About and rules > Reset demo data** to start again.

## Project structure

```
library-management-system/
├── index.html          Page skeleton. Loads the CSS and scripts.
├── css/
│   └── style.css       All styling. Colours and fonts are variables at the top (:root).
└── js/                 Scripts load in this order (see the bottom of index.html)
    ├── utils.js        Helpers: escaping HTML, date maths, formatting
    ├── config.js       Loan days, fine per day, max books, optional AI backend URL
    ├── data.js         Categories/racks, the 54 starting books, demo members
    ├── store.js        Saving to localStorage + issue, return, renew, reserve, fines
    ├── ui.js           Toast, dialog, app state, floor map drawing, book card pieces
    ├── views.js        Header, home, catalogue, about, student account, librarian panel
    ├── assistant.js    AI book finder: chat page, recommender, AI connection
    ├── dialogs.js      Login, sign up, book details, add/edit book, add member, CSV export
    └── app.js          render() and all click / input / form event handlers
```

## Where to change things

| I want to... | Edit |
|---|---|
| Change loan days, fine, book limit | `js/config.js` |
| Add books or racks | `js/data.js` (book rows are `title, author, subject, year, copies, shelf, rating, keywords, description`) |
| Change colours, fonts, spacing | `css/style.css` (`:root` at the top) |
| Change a page layout | `js/views.js` |
| Change what the buttons do | `js/app.js` (`ACT` object) and `js/store.js` |
| Improve the recommendations | `js/assistant.js` (`SYN` synonym list and `localRecommend`) |

## AI book finder

It works in two ways:

1. **Built-in matcher (default).** `localRecommend()` scores every book by matching your words (and synonyms such as "ai" to "machine learning") against title, author, subject and keywords, then adds rating and availability. Works offline.
2. **Your own AI backend.** Set `AI_BACKEND_URL` in `js/config.js`. The page will POST `{message, history, books}` to it and expect `{reply, picks:[{id, why}]}` back. Build that endpoint with Node/Express or Flask and call any LLM API from the server (never put API keys in front-end code).

## Ideas to improve next

- Replace localStorage with a real backend and database (Node.js + MySQL or MongoDB, or Firebase). `js/store.js` is the only file that reads and writes data, so that is where the change goes.
- Hash passwords (bcrypt) and use real login tokens. Passwords are plain text here because this is a demo.
- Book cover images, barcode / QR scanning at the issue desk, email or SMS due-date reminders.
- Fine payment records, member categories (student / faculty) with different limits.
- A "recommended for you" section based on a member's borrowing history.
