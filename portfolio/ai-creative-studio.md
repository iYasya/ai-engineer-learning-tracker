# AI Creative Studio

uk: AI Creative Studio
en: AI Creative Studio
order: 5
skills: image-generation 2, video-generation 2, vision-language-models 1, model-serving 2, eval-design 1, llm-cost-latency 1, backend-api 2, docker-ci 1

## Description

uk: Сервіс, що з брифу й фото товару генерує рекламні креативи: зображення сцен зі збереженим товаром, з них короткі відео через image-to-video і варіанти під формати 1:1, 4:5 і 9:16. Генерації йдуть через чергу на GPU workers з fallback на hosted API, VLM автоматично перевіряє креативи на дефекти й відповідність брифу, а для кожного креативу рахується вартість. Стек: Python, FastAPI, PostgreSQL, Redis, diffusers, S3-сумісне сховище, OpenAI.
en: A service that turns a brief and a product photo into ad creatives: scene images that keep the product intact, short videos made from them with image-to-video, and variants for the 1:1, 4:5 and 9:16 formats. Generations run through a queue on GPU workers with a fallback to a hosted API, a VLM checks every creative for defects and brief adherence, and the cost of every creative is tracked. Stack: Python, FastAPI, PostgreSQL, Redis, diffusers, S3-compatible storage, OpenAI.

## Requirements

- uk: Генерація зображень сцен зі збереженими пікселями товару
  en: Scene image generation that keeps the product pixels intact
- uk: Image-to-video для коротких кліпів
  en: Image-to-video for short clips
- uk: Варіанти під формати 1:1, 4:5 і 9:16
  en: Variants for the 1:1, 4:5 and 9:16 formats
- uk: Черга задач на GPU workers з fallback на hosted API
  en: A job queue on GPU workers with a fallback to a hosted API
- uk: Автоматична перевірка креативів через VLM, зокрема незмінність товару в кадрах відео
  en: Automatic creative review with a VLM, including product fidelity in video frames
- uk: Відтворюваність: модель, revision, seed і параметри для кожного креативу
  en: Reproducibility: model, revision, seed and parameters for every creative
- uk: Safety-фільтри та C2PA-маркування AI-контенту
  en: Safety filters and C2PA labelling of AI content
- uk: Облік вартості й latency кожного креативу
  en: Cost and latency tracking for every creative
