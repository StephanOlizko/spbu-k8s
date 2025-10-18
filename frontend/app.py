from fastapi import FastAPI
from fastapi.responses import HTMLResponse, PlainTextResponse
import os
import uvicorn

app = FastAPI(title="spbu-frontend", version="1.0.0")


@app.get("/", response_class=HTMLResponse)
def index():
        return """
        <!doctype html>
        <html lang=\"ru\">
        <head>
            <meta charset=\"utf-8\" />
            <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
            <title>Random in range</title>
            <style>
                body { font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif; margin: 2rem; }
                .card { max-width: 420px; padding: 1rem 1.25rem; border: 1px solid #e5e7eb; border-radius: 8px; }
                label { display:block; margin: .5rem 0 .25rem; font-weight: 600; }
                input { width: 100%; padding: .5rem .6rem; border: 1px solid #d1d5db; border-radius: 6px; }
                button { margin-top: 1rem; padding: .6rem 1rem; background: #2563eb; color: white; border: 0; border-radius: 6px; cursor: pointer; }
                button:disabled { background: #93c5fd; cursor: not-allowed; }
                .muted { color: #6b7280; font-size: .9rem; }
                .result { margin-top: 1rem; font-size: 1.1rem; font-weight: 600; }
                .error { color: #b91c1c; }
            </style>
        </head>
        <body>
            <div class=\"card\">
                <h2>Случайное число в диапазоне</h2>
                <p class=\"muted\">Введите два целых числа. Мы вернём случайное число в их диапазоне.</p>
                <label for=\"a\">Число A</label>
                <input id=\"a\" type=\"number\" value=\"1\" />
                <label for=\"b\">Число B</label>
                <input id=\"b\" type=\"number\" value=\"10\" />
                <button id=\"btn\">Получить случайное число</button>
                <div id=\"out\" class=\"result\"></div>
            </div>
            <script>
                const btn = document.getElementById('btn');
                const out = document.getElementById('out');
                btn.addEventListener('click', async () => {
                    const a = document.getElementById('a').value;
                    const b = document.getElementById('b').value;
                    out.textContent = '';
                    btn.disabled = true;
                    try {
                        const res = await fetch(`/api/random?a=${encodeURIComponent(a)}&b=${encodeURIComponent(b)}`);
                        if(!res.ok) throw new Error('Request failed: ' + res.status);
                        const data = await res.json();
                        out.classList.remove('error');
                        out.textContent = `Значение: ${data.value} (диапазон: [${data.min}, ${data.max}])`;
                    } catch (err) {
                        out.classList.add('error');
                        out.textContent = 'Ошибка: ' + err.message;
                    } finally {
                        btn.disabled = false;
                    }
                });
            </script>
        </body>
        </html>
        """


@app.get("/health", response_class=PlainTextResponse)
def health():
        return "OK"


if __name__ == "__main__":
        port = int(os.environ.get("PORT", 8080))
        uvicorn.run("app:app", host="0.0.0.0", port=port, reload=False)
