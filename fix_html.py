import sys

with open('index.html', 'r', encoding='utf-8', errors='surrogateescape') as f:
    content = f.read()

target = """                <p>Қызылорда облысы, Сырдария ауданы, Асқар Тоқмағамбетов ауылы, А.Тоқмағамбетов атындағы 135 орта
                   <div class="bento-grid">"""

replacement = """                <p>Қызылорда облысы, Сырдария ауданы, Асқар Тоқмағамбетов ауылы, А.Тоқмағамбетов атындағы 135 орта мектеп</p>
            </div>
        </div>
    </header>

    <section class="info-section">
        <div class="info-container">
            <div class="bento-grid">"""

content = content.replace(target, replacement)

with open('index.html', 'w', encoding='utf-8', errors='surrogateescape') as f:
    f.write(content)
