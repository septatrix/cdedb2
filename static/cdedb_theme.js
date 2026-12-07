/**
 * Color modes (light, dark or automatic) of Bootstrap 5.3.
 *
 * The choice is stored locally in the browser, the default follows the operating system.
 * This script is loaded in the head of every page, before the stylesheets,
 * so that the page is not rendered in the wrong mode first.
 * The toggle in the navigation bar (see `base.tmpl`) is hidden without JavaScript,
 * in which case the light mode is used.
 */
(function () {
    'use strict';

    const STORAGE_KEY = 'cdedb-theme';
    const THEMES = ['light', 'dark', 'auto'];
    const darkQuery = window.matchMedia('(prefers-color-scheme: dark)');

    function getChoice() {
        let choice = null;
        try {
            choice = window.localStorage.getItem(STORAGE_KEY);
        } catch (e) {
            // Storage may be disabled, e.g. in private browsing modes.
        }
        return THEMES.includes(choice) ? choice : 'auto';
    }

    function storeChoice(choice) {
        try {
            window.localStorage.setItem(STORAGE_KEY, choice);
        } catch (e) {
            // The choice then only lasts until the next page is loaded.
        }
    }

    function apply(choice) {
        const theme = (choice === 'auto') ? (darkQuery.matches ? 'dark' : 'light') : choice;
        document.documentElement.setAttribute('data-bs-theme', theme);
    }

    function showChoice(choice) {
        document.querySelectorAll('[data-cdedb-theme]').forEach(function (button) {
            const active = button.dataset.cdedbTheme === choice;
            button.classList.toggle('active', active);
            button.setAttribute('aria-pressed', String(active));
            if (active) {
                const icon = document.querySelector('.theme-toggle-icon');
                const chosenIcon = button.querySelector('.fas');
                if (icon && chosenIcon) {
                    icon.className = chosenIcon.className + ' theme-toggle-icon';
                }
            }
        });
    }

    apply(getChoice());
    darkQuery.addEventListener('change', function () {
        apply(getChoice());
    });
    // Always print in the light mode.
    window.addEventListener('beforeprint', function () {
        document.documentElement.setAttribute('data-bs-theme', 'light');
    });
    window.addEventListener('afterprint', function () {
        apply(getChoice());
    });

    document.addEventListener('DOMContentLoaded', function () {
        const toggle = document.getElementById('theme-toggle');
        if (!toggle) {
            return;
        }
        toggle.classList.remove('d-none');
        showChoice(getChoice());
        document.querySelectorAll('[data-cdedb-theme]').forEach(function (button) {
            button.addEventListener('click', function () {
                const choice = button.dataset.cdedbTheme;
                storeChoice(choice);
                apply(choice);
                showChoice(choice);
            });
        });
    });
})();
