# 🎮 Gaming Store API Testing — Steam API

![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-7.4-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Steam](https://img.shields.io/badge/Steam-API-000000?style=for-the-badge&logo=steam&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

## Contexto del Negocio

Steam es la plataforma de distribucion de videojuegos mas grande del mundo con mas de 120 millones de usuarios activos. La integridad de su API es critica para el negocio ya que miles de aplicaciones y servicios de terceros dependen de ella para mostrar precios, resenas y detalles de juegos.

Este proyecto automatiza pruebas sobre la API publica de Steam validando que los endpoints respondan correctamente con datos consistentes y estructuras de respuesta validas.

## Objetivo

Validar mediante pruebas automatizadas los endpoints publicos de la Steam Store API cubriendo detalles de juegos, juegos destacados y resenas de usuarios.

## Juegos Utilizados para Testing

| Juego | App ID | Genero |
|-------|--------|--------|
| Counter-Strike 2 | 730 | FPS / Competitivo |
| Dota 2 | 570 | MOBA / Estrategia |
| Portal 2 | 620 | Puzzle / Aventura |

## Cobertura de Tests

| Modulo | Tests | Endpoint |
|--------|-------|----------|
| Game Details | 12 tests | /appdetails |
| Featured Games | 7 tests | /featured |
| Reviews | 7 tests | /appreviews |

## Tech Stack

- Python 3.14
- Pytest 7.4
- Requests
- pytest-html

## Estructura del Proyecto
```
gaming-store-api-testing/
├── tests/
│   ├── test_game_details.py
│   ├── test_featured_games.py
│   └── test_reviews.py
├── utils/
│   └── api_client.py
├── reports/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Como Ejecutar
```
pip install -r requirements.txt
pytest --html=reports/report.html --self-contained-html -v
```

## Autor

Luis Elizondo - QA Engineer
GitHub: https://github.com/luiselizondotech-dotcom
LinkedIn: https://www.linkedin.com/in/qa-engineer-elizondo-luis/
