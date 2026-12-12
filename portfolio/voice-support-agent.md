# Voice Support Agent

uk: Voice Support Agent
en: Voice Support Agent
order: 8
skills: realtime-voice 2, speech-to-text 2, text-to-speech 2, audio-basics 1, tool-calling 2, llm-cost-latency 1, eval-design 1, llm-data-privacy 1, async-python 2, backend-api 2, docker-ci 1

## Description

uk: Голосовий агент першої лінії підтримки, що відповідає на дзвінки по телефону та у браузері: розпізнає намір, через tools перевіряє статус замовлення чи створює звернення, а за потреби передає дзвінок оператору разом із коротким підсумком. Після кожного дзвінка запис транскрибується з мітками спікерів, з транскрипту витягується structured summary, а latency, вартість і результат дзвінка видно на дашборді. Порівнює chained pipeline (STT → LLM → TTS) і speech-to-speech модель за latency, вартістю та успішністю сценаріїв. Стек: Python, FastAPI, Pipecat або LiveKit Agents, Twilio, Deepgram або faster-whisper, PostgreSQL, Redis, OpenAI.
en: A first-line support voice agent that answers calls over the phone and in the browser: it recognises the intent, checks an order status or opens a ticket through tools, and hands the call to a human agent with a short summary when needed. After every call the recording is transcribed with speaker labels, a structured summary is extracted from the transcript, and latency, cost and call outcome are shown on a dashboard. It compares a chained pipeline (STT → LLM → TTS) with a speech-to-speech model by latency, cost and scenario success. Stack: Python, FastAPI, Pipecat or LiveKit Agents, Twilio, Deepgram or faster-whisper, PostgreSQL, Redis, OpenAI.

## Requirements

- uk: Дзвінки по телефону (SIP або Twilio) і в браузері (WebRTC) з однією бізнес-логікою
  en: Calls over the phone (SIP or Twilio) and in the browser (WebRTC) with one set of business logic
- uk: Tools для статусу замовлення і створення звернення з перевіркою, що абонент має доступ до даних
  en: Tools for order status and ticket creation that check the caller is allowed to see the data
- uk: Barge-in: перебивання зупиняє відтворення, а в історії лишається лише прозвучена частина
  en: Barge-in: an interruption stops playback, and the history keeps only the part that was played
- uk: Передача дзвінка оператору з підсумком розмови
  en: Handoff to a human agent with a summary of the conversation
- uk: Latency від кінця мовлення до першого звуку агента з p50/p95 по етапах на дашборді
  en: Latency from the end of user speech to the agent's first audio, with p50/p95 per stage on a dashboard
- uk: Порівняння chained pipeline і speech-to-speech моделі за latency, вартістю та успішністю сценаріїв
  en: A comparison of the chained pipeline and a speech-to-speech model by latency, cost and scenario success
- uk: Пост-обробка дзвінка: транскрипт із мітками спікерів і structured summary, WER виміряний на розміченому наборі
  en: Post-call processing: a transcript with speaker labels and a structured summary, with WER measured on a labelled set
- uk: 20+ автоматичних сценаріїв із синтезованим голосом, успіх перевіряється за фінальним станом у БД
  en: 20+ automated scenarios with a synthesised voice, with success checked by the final state in the DB
- uk: Маскування PII у транскриптах і логах та політика зберігання записів
  en: PII masking in transcripts and logs, and a retention policy for recordings
- uk: Вартість кожного дзвінка в розрізі STT, LLM і TTS
  en: The cost of every call broken down by STT, LLM and TTS
