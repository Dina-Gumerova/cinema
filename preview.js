/* Для статической копии на GitHub Pages. В проекте форму обрабатывает Django. */
const themeButton = document.querySelector('[name="theme"]');
const genres = document.querySelectorAll('[name="genre"]');
const movies = document.querySelectorAll("article");

function readPreference(key, fallback) {
    try {
        if (location.protocol === "file:") return localStorage.getItem(key) || fallback;
        const entry = document.cookie.split("; ").find(item => item.startsWith(key + "="));
        return entry ? entry.substring(key.length + 1) : fallback;
    } catch {
        return fallback;
    }
}

function savePreference(key, value) {
    try {
        if (location.protocol === "file:") localStorage.setItem(key, value);
        else document.cookie = key + "=" + value + "; Max-Age=31536000; SameSite=Lax";
    } catch {
        // При отключённых cookies фильтр действует до перезагрузки страницы.
    }
}

function showTheme(value) {
    const dark = value === "dark";
    document.documentElement.dataset.theme = dark ? "dark" : "light";
    themeButton.value = dark ? "light" : "dark";
    themeButton.textContent = dark ? "Светлая тема" : "Тёмная тема";
}

function showGenre(value) {
    if (![...genres].some(button => button.value === value)) value = "all";
    for (const button of genres) button.setAttribute("aria-pressed", button.value === value);
    for (const movie of movies) movie.hidden = value !== "all" && movie.dataset.genre !== value;
}

document.querySelector("form").addEventListener("submit", event => {
    event.preventDefault();
    const button = event.submitter;
    if (!button) return;
    savePreference("cinema_" + button.name, button.value);
    if (button === themeButton) showTheme(button.value);
    else showGenre(button.value);
});

showGenre(readPreference("cinema_genre", "all"));
showTheme(readPreference("cinema_theme", "light"));
