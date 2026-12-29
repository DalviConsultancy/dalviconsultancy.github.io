/** @type {import('tailwindcss').Config} */
module.exports = {
    content: ["./*.{html,js}", "./projects/*.html"],
    theme: {
        extend: {
            colors: {
                paper:          "#fafbfc",
                "paper-raised": "#ffffff",
                ink:            "#141c28",
                "ink-soft":     "#565f6e",
                rule:           "#dfe3e8",
                cobalt:         "#2547d0",
                "cobalt-deep":  "#1c37ab",
                "cobalt-ink":   "#1a2450",
            },
            fontFamily: {
                sans:    ["Archivo", "system-ui", "sans-serif"],
                grotesk: ["Space Grotesk", "monospace", "sans-serif"],
            },
            borderRadius: {
                DEFAULT: "2px",
                sm:  "2px",
                md:  "4px",
                lg:  "6px",
            },
            boxShadow: {
                lift:  "0 2px 8px rgba(20, 28, 40, 0.06), 0 12px 32px rgba(20, 28, 40, 0.08)",
                panel: "0 1px 3px rgba(20, 28, 40, 0.05), 0 16px 48px rgba(20, 28, 40, 0.10)",
            },
            maxWidth: {
                site: "1200px",
            },
            transitionTimingFunction: {
                out:      "cubic-bezier(0.23, 1, 0.32, 1)",
                "in-out": "cubic-bezier(0.77, 0, 0.175, 1)",
            },
            zIndex: {
                nav: "40",
                menu: "50",
                palette: "60",
                toast: "70",
            },
        },
    },
    plugins: [
        require('@tailwindcss/typography'),
        require('@tailwindcss/forms'),
    ],
}
