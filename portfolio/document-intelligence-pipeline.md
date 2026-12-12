# Document Intelligence Pipeline

uk: Document Intelligence Pipeline
en: Document Intelligence Pipeline
order: 4
skills: document-parsing 2, vision-language-models 2, structured-output 2, peft-lora 2, fine-tuning-data 2, model-serving 2, quantization 1, eval-design 2, data-quality 1

## Description

uk: Pipeline, що витягує поля зі сканів рахунків або договорів у structured output з валідацією. Порівнює два підходи: API-модель і власну малу модель, дотреновану через LoRA та розгорнуту на vLLM з quantization, за якістю, вартістю й latency. Має розмічений golden dataset, eval точності по кожному полю та моніторинг якості на нових документах. Стек: Python, FastAPI, PostgreSQL, Hugging Face Transformers, PEFT, vLLM, OpenAI.
en: A pipeline that extracts fields from scanned invoices or contracts into validated structured output. It compares two approaches, an API model and an own small model fine-tuned with LoRA and served on vLLM with quantization, by quality, cost and latency. It has a labelled golden dataset, per-field accuracy eval and quality monitoring on new documents. Stack: Python, FastAPI, PostgreSQL, Hugging Face Transformers, PEFT, vLLM, OpenAI.

## Requirements

- uk: Парсинг сканів через OCR або VLM
  en: Scan parsing with OCR or a VLM
- uk: Structured output з валідацією полів
  en: Structured output with field validation
- uk: Розмічений golden dataset
  en: A labelled golden dataset
- uk: Мала модель, дотренована через LoRA
  en: A small model fine-tuned with LoRA
- uk: Serving на vLLM з quantization
  en: Serving on vLLM with quantization
- uk: Порівняння API-моделі та власної за якістю, вартістю й latency
  en: A comparison of the API model and the own model by quality, cost and latency
- uk: Eval точності по кожному полю
  en: Per-field accuracy eval
- uk: Моніторинг якості на нових документах
  en: Quality monitoring on new documents
