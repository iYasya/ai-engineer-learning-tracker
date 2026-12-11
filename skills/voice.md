# Voice AI Engineer

uk: Voice AI Engineer
en: Voice AI Engineer
order: 12

## Summary

uk: Будує голосові продукти: транскрибацію дзвінків і зустрічей, озвучення та realtime голосових агентів для вебу й телефонії на основі STT, TTS і speech-to-speech моделей. Відповідає за якість розпізнавання і синтезу, природний turn-taking і наскрізну latency голосової розмови в production.
en: Builds voice products: call and meeting transcription, narration and realtime voice agents for the web and telephony on top of STT, TTS and speech-to-speech models. Owns recognition and synthesis quality, natural turn-taking and the end-to-end latency of voice conversations in production.

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| python | 3 | 4 |
| async-python | 3 | 4 |
| backend-api | 3 | 4 |
| testing | 2 | 3 |
| llm-basics | 2 | 3 |
| llm-apis | 3 | 4 |
| prompt-engineering | 2 | 3 |
| tool-calling | 3 | 4 |
| llm-cost-latency | 3 | 4 |
| agent-architecture | 1 | 3 |
| eval-design | 2 | 3 |
| llm-data-privacy | 2 | 3 |
| audio-basics | 3 | 4 |
| speech-to-text | 3 | 4 |
| text-to-speech | 3 | 4 |
| realtime-voice | 3 | 4 |
| ai-system-design | 2 | 3 |
| algorithms | 2 | 3 |
| interview-prep | 3 | 4 |

## Skill: audio-basics

uk: Основи цифрового аудіо
en: Digital audio fundamentals
requires: python

### Description

uk: Як звук стає даними: sample rate, bit depth, канали, теорема Найквіста, PCM і різниця між контейнером (WAV) та кодеком (Opus, MP3, G.711 μ-law). Resampling з anti-aliasing фільтром, нарізання потоку на frames, нормалізація гучності та voice activity detection (VAD).
en: How sound becomes data: sample rate, bit depth, channels, the Nyquist theorem, PCM and the difference between a container (WAV) and a codec (Opus, MP3, G.711 μ-law). Resampling with an anti-aliasing filter, splitting a stream into frames, loudness normalisation and voice activity detection (VAD).

### Sources

- [Hugging Face Audio course: Introduction to audio data](https://huggingface.co/learn/audio-course/chapter1/audio_data)
- [RFC 6716: Definition of the Opus Audio Codec](https://datatracker.ietf.org/doc/html/rfc6716)
- [RFC 7874: WebRTC Audio Codec and Processing Requirements](https://datatracker.ietf.org/doc/html/rfc7874)
- [FFmpeg: Filters documentation](https://ffmpeg.org/ffmpeg-filters.html)
- [python-soundfile documentation](https://python-soundfile.readthedocs.io/)
- [Silero VAD](https://github.com/snakers4/silero-vad)

### Tasks

- uk: Прочитати WAV-файл через `soundfile`, вивести sample rate, кількість каналів, dtype і тривалість; вручну порахувати очікуваний розмір PCM16 mono 16 kHz і звірити з розміром файлу.
  en: Read a WAV file with `soundfile`, print the sample rate, channel count, dtype and duration; compute the expected size of PCM16 mono 16 kHz by hand and check it against the file size.
- uk: Через `ffmpeg` перетворити стерео MP3 44.1 kHz на PCM16 mono 16 kHz WAV і на μ-law 8 kHz; побудувати спектрограми та показати, що у версії 8 kHz немає частот вище 4 kHz.
  en: Use `ffmpeg` to convert a stereo 44.1 kHz MP3 into PCM16 mono 16 kHz WAV and into 8 kHz μ-law; plot spectrograms and show that the 8 kHz version has nothing above 4 kHz.
- uk: Зменшити sample rate тестового sweep-сигналу з 48 kHz до 16 kHz двома способами: відкиданням кожних двох із трьох семплів і через `scipy.signal.resample_poly`; показати aliasing на спектрограмі першого варіанту.
  en: Downsample a test sweep signal from 48 kHz to 16 kHz in two ways: by dropping two of every three samples and with `scipy.signal.resample_poly`; show the aliasing on the spectrogram of the first variant.
- uk: Написати генератор, який ріже потік PCM16-байтів довільними шматками на рівні frames по 20 ms і конвертує int16 у float32 в діапазоні [-1, 1]; покрити тестами межі буферів, що не діляться на розмір frame.
  en: Write a generator that cuts a PCM16 byte stream arriving in arbitrary pieces into even 20 ms frames and converts int16 to float32 in the range [-1, 1]; cover buffer boundaries that do not divide by the frame size with tests.
- uk: Запустити Silero VAD на записі з паузами та фоновим шумом і вивести сегменти мовлення; порівняти з простим порогом енергії (RMS) за кількістю хибних спрацювань.
  en: Run Silero VAD on a recording with pauses and background noise and output the speech segments; compare it with a simple energy (RMS) threshold by the number of false triggers.
- uk: Закодувати ту саму хвилину мовлення в Opus (`libopus`, `-application voip`) на 12, 24 і 32 kbit/s та в MP3 на 64 kbit/s; звести в таблицю розмір файлів і субʼєктивну якість і пояснити, чому для мовлення вистачає низького bitrate Opus.
  en: Encode the same minute of speech to Opus (`libopus`, `-application voip`) at 12, 24 and 32 kbit/s and to MP3 at 64 kbit/s; tabulate file sizes and subjective quality and explain why a low Opus bitrate is enough for speech.

### Project

uk: Бібліотека або CLI для підготовки аудіо до speech-пайплайна: (1) приймає будь-який формат, який читає `ffmpeg`, і видає PCM16 mono 16 kHz з коректним resampling; (2) VAD ділить запис на сегменти мовлення, таймкоди зберігаються в JSON; (3) streaming-режим приймає шматки довільного розміру і видає 20 ms frames без пропусків і дублікатів, що підтверджено тестами; (4) звіт по файлу містить тривалість, піковий рівень, частку clipped семплів і частку мовлення.
en: A library or CLI that prepares audio for a speech pipeline: (1) it accepts any format `ffmpeg` can read and outputs PCM16 mono 16 kHz with correct resampling; (2) VAD splits the recording into speech segments whose timestamps are saved as JSON; (3) a streaming mode accepts pieces of any size and emits 20 ms frames with no gaps or duplicates, proven by tests; (4) a per-file report includes duration, peak level, share of clipped samples and share of speech.

### Quiz: basic

#### 1

uk: Потрібно зберегти частоти мовлення до 8 kHz. Який мінімальний sample rate для цього потрібен?
en: You need to keep speech frequencies up to 8 kHz. What is the minimum sample rate required?

- [ ] uk: 8 kHz, бо sample rate має дорівнювати найвищій частоті сигналу
  en: 8 kHz, because the sample rate must equal the top signal frequency
- [ ] uk: 44.1 kHz, бо нижчі значення спотворюють голос
  en: 44.1 kHz, because lower values distort the voice
- [ ] uk: 11.025 kHz, бо достатньо запасу в третину
  en: 11.025 kHz, because a one-third margin is enough
- [x] uk: 16 kHz, бо sample rate має бути щонайменше вдвічі вищим за частоту
  en: 16 kHz, because the sample rate must be at least twice the frequency

why.uk: За теоремою Найквіста дискретний сигнал передає частоти лише до половини sample rate. Тому 16 kHz — типовий формат для STT: він покриває основну смугу мовлення.
why.en: By the Nyquist theorem a sampled signal can represent frequencies only up to half the sample rate. That is why 16 kHz is the typical STT format: it covers the main speech band.

#### 2

uk: Скільки байтів за секунду займає PCM16 mono з sample rate 24 kHz без стиснення?
en: How many bytes per second does uncompressed PCM16 mono at 24 kHz take?

- [ ] 24000
- [x] 48000
- [ ] 96000
- [ ] 384000

why.uk: 24000 семплів за секунду × 2 байти на семпл (16 біт) × 1 канал = 48000 байтів. Число 384000 — це бітрейт у бітах, а не в байтах.
why.en: 24000 samples per second × 2 bytes per sample (16 bits) × 1 channel = 48000 bytes. The figure 384000 is the bitrate in bits, not bytes.

#### 3

uk: Яке твердження про WAV і PCM правильне?
en: Which statement about WAV and PCM is correct?

- [x] uk: WAV — контейнер із заголовком, зазвичай з нестисненим PCM
  en: WAV is a container with a header, usually holding uncompressed PCM
- [ ] uk: WAV — lossy-кодек, а PCM — його стиснений варіант для стрімінгу
  en: WAV is a lossy codec, and PCM is its compressed variant for streaming
- [ ] uk: WAV завжди має sample rate 44.1 kHz і два канали, як аудіо-CD
  en: WAV always has a 44.1 kHz sample rate and two channels
- [ ] uk: PCM — це формат файлу, а WAV — мережевий протокол
  en: PCM is a file format, and WAV is a network protocol

why.uk: PCM — це просто послідовність семплів, а WAV загортає їх у заголовок із sample rate, bit depth і кількістю каналів. Сирий PCM без заголовка не можна правильно прочитати, не знаючи цих параметрів.
why.en: PCM is just a sequence of samples, while WAV wraps them in a header with sample rate, bit depth and channel count. Raw headerless PCM cannot be read correctly without knowing those parameters.

#### 4

uk: Ви перевели аудіо з 48 kHz у 16 kHz, просто залишивши кожен третій семпл. Що найімовірніше зіпсується?
en: You converted audio from 48 kHz to 16 kHz by simply keeping every third sample. What is most likely to break?

- [ ] uk: Висота голосу, бо швидкість відтворення зміниться
  en: The pitch of the voice, because playback speed changes
- [ ] uk: Гучність, бо енергія сигналу впаде втричі
  en: The loudness, because the signal energy drops threefold
- [x] uk: Зʼявиться aliasing: високі частоти віддзеркаляться в нижні
  en: Aliasing appears: high frequencies fold into lower ones
- [ ] uk: Зʼявиться clipping, бо амплітуда семплів вийде за межі int16
  en: Clipping appears, because sample amplitudes exceed the int16 range

why.uk: Перед зменшенням sample rate треба прибрати частоти вище нової межі Найквіста low-pass фільтром. Без нього вони накладаються на корисну смугу як шум. Висота не зміниться, якщо новий sample rate правильно вказано.
why.en: Before downsampling you must remove frequencies above the new Nyquist limit with a low-pass filter. Without it they fold into the useful band as noise. The pitch does not change as long as the new sample rate is declared correctly.

#### 5

uk: Що робить voice activity detection (VAD)?
en: What does voice activity detection (VAD) do?

- [ ] uk: Визначає, хто саме з учасників зараз говорить
  en: Determines which participant is speaking right now
- [ ] uk: Прибирає фоновий шум із сигналу перед кодуванням
  en: Removes background noise from the signal before it gets encoded
- [ ] uk: Перетворює фрагменти мовлення на текст у реальному часі
  en: Turns speech fragments into text in real time
- [x] uk: Позначає, у яких frames є мовлення, а в яких тиша чи шум
  en: Marks which frames contain speech and which contain silence or noise

why.uk: VAD — бінарний класифікатор «мовлення / не мовлення» на рівні frames. Хто говорить, визначає diarization, а шум прибирає окремий noise suppression.
why.en: VAD is a binary "speech / not speech" classifier at the frame level. Who is speaking is diarization's job, and removing noise is done by a separate noise suppression step.

#### 6

uk: У якому форматі зазвичай передається голос у класичній телефонній мережі (PSTN)?
en: In which format is voice usually carried in the classic telephone network (PSTN)?

- [ ] uk: Opus, 48 kHz, стерео, з увімкненим FEC
  en: Opus, 48 kHz, stereo, with FEC enabled
- [x] uk: G.711 μ-law або A-law, 8 kHz, mono
  en: G.711 μ-law or A-law, 8 kHz, mono
- [ ] uk: MP3 на 64 kbps, 44.1 kHz, mono
  en: MP3 at 64 kbps, 44.1 kHz, mono
- [ ] uk: FLAC, 16 kHz, mono
  en: FLAC, 16 kHz, mono

why.uk: Телефонія традиційно вузькосмугова: G.711 на 8 kHz дає смугу приблизно до 4 kHz. Тому аудіо з дзвінків звучить «глухо» і розпізнається гірше, ніж широкосмуговий запис.
why.en: Telephony is historically narrowband: G.711 at 8 kHz gives a band up to about 4 kHz. That is why call audio sounds muffled and is recognised worse than a wideband recording.

### Quiz: advanced

#### 1

uk: Браузерний клієнт передає мікрофон на сервер голосового агента через мобільний інтернет із втратами пакетів. Який вибір кодека і транспорту найкращий?
en: A browser client streams the microphone to a voice agent server over a mobile network with packet loss. Which codec and transport choice is best?

- [ ] uk: Нестиснений PCM через WebSocket, бо без кодека немає артефактів
  en: Uncompressed PCM over WebSocket, because no codec means no artifacts
- [ ] uk: MP3-фрагменти по секунді через HTTP POST для простоти й кешування
  en: One-second MP3 fragments over HTTP POST for simplicity and caching
- [x] uk: Opus через WebRTC: jitter buffer, FEC і маскування втрат
  en: Opus over WebRTC: jitter buffer, FEC and loss concealment
- [ ] uk: FLAC через WebSocket, щоб зберегти якість без втрат
  en: FLAC over WebSocket to keep lossless quality

why.uk: TCP-транспорт при втратах пакетів чекає на повторну передачу, і затримка накопичується. WebRTC працює поверх UDP, а Opus має вбудовані FEC і packet loss concealment, тож розмова деградує плавно, а не зависає.
why.en: A TCP transport waits for retransmission on packet loss, so delay piles up. WebRTC runs over UDP, and Opus has built-in FEC and packet loss concealment, so the conversation degrades gracefully instead of stalling.

#### 2

uk: Після переходу з вебзаписів на телефонні дзвінки точність STT помітно впала. Аудіо приходить як μ-law 8 kHz, і ви робите upsampling до 16 kHz. Що з цього правда?
en: After moving from web recordings to phone calls, STT accuracy dropped noticeably. Audio arrives as 8 kHz μ-law and you upsample it to 16 kHz. Which statement is true?

- [ ] uk: Upsampling до 48 kHz поверне втрачені високі частоти
  en: Upsampling to 48 kHz will restore the lost high frequencies
- [x] uk: Upsampling не поверне смугу вище 4 kHz; оцінюйте на телефонному аудіо
  en: Upsampling cannot restore the band above 4 kHz; evaluate on telephony audio
- [ ] uk: Конвертація в 32-bit float відновить деталі, втрачені в μ-law
  en: Converting to 32-bit float will restore details lost in μ-law
- [ ] uk: Достатньо продублювати канал у стерео, щоб модель бачила більше даних
  en: Duplicating the channel into stereo is enough to give the model more data

why.uk: Інформацію вище 4 kHz втрачено ще в мережі, і жодна конвертація її не поверне. Правильний шлях — обрати модель або налаштування, що добре працюють на narrowband, і міряти WER саме на дзвінках.
why.en: Information above 4 kHz was lost in the network, and no conversion brings it back. The right path is to pick a model or settings that work well on narrowband audio and to measure WER on actual calls.

#### 3

uk: Ви обираєте розмір шматка, яким клієнт шле аудіо з мікрофона в streaming STT через WebSocket. Який компроміс тут реальний?
en: You are choosing the chunk size a client uses to send microphone audio to a streaming STT over WebSocket. Which trade-off is real?

- [ ] uk: Розмір не важливий, бо сервер усе одно буферизує аудіо до кінця фрази
  en: Size does not matter, because the server buffers audio until the phrase ends anyway
- [ ] uk: Великі шматки завжди дають меншу latency, бо повідомлень і заголовків менше
  en: Large chunks always give lower latency, because there are fewer messages and headers
- [ ] uk: Шматок має дорівнювати рівно одній секунді, інакше VAD не спрацює
  en: A chunk must be exactly one second, otherwise VAD will not work
- [x] uk: Менші шматки знижують latency, але додають накладні витрати на повідомлення
  en: Smaller chunks lower latency but add per-message overhead

why.uk: Кожен шматок — окреме повідомлення з заголовками й обробкою, тож дуже дрібні шматки навантажують мережу та сервер. Великі ж шматки додають свою тривалість до затримки, тому на практиці обирають десятки мілісекунд.
why.en: Every chunk is a separate message with headers and processing, so very small chunks load the network and server. Large chunks add their own duration to the delay, so in practice tens of milliseconds are chosen.

#### 4

uk: У колл-центрі енергетичний VAD (поріг RMS) постійно спрацьовує на гул і розмови колег, і агент перериває сам себе. Що зробити насамперед?
en: In a call centre an energy VAD (RMS threshold) keeps firing on hum and colleagues' voices, and the agent keeps interrupting itself. What should you do first?

- [ ] uk: Підняти gain мікрофона, щоб мовлення абонента завжди було гучнішим за шум
  en: Raise the microphone gain so the caller's speech is always louder than the noise
- [x] uk: Перейти на нейромережевий VAD і підібрати поріг на записах цього шуму
  en: Switch to a neural VAD and tune its threshold on recordings with this noise
- [ ] uk: Знизити sample rate до 8 kHz, щоб відрізати високочастотний шум ще до VAD
  en: Lower the sample rate to 8 kHz to cut the high-frequency noise off before VAD
- [ ] uk: Записувати в стерео, щоб VAD міг відокремити абонента від фонових джерел
  en: Record in stereo so VAD can separate the caller from the background sources

why.uk: Gain підсилює і шум теж, а гул і чужі голоси лежать у тій самій смузі, що й мовлення. Модельний VAD (наприклад, Silero) значно краще відрізняє мовлення від шуму, а поріг і мінімальну тривалість треба калібрувати на реальних записах.
why.en: Gain amplifies the noise too, and hum and other voices sit in the same band as speech. A model-based VAD (for example, Silero) separates speech from noise much better, and its threshold and minimum duration must be calibrated on real recordings.

## Skill: speech-to-text

uk: Розпізнавання мовлення (STT)
en: Speech-to-text (STT)
requires: audio-basics, llm-basics

### Description

uk: Моделі сімейства Whisper (encoder-decoder, вікна по 30 секунд, `faster-whisper`, WhisperX) і API STT провайдерів, batch проти streaming і partial проти final результатів. Оцінка якості через WER з нормалізацією тексту, diarization і DER, підказки для доменних термінів і hallucinations на тиші.
en: Whisper-family models (encoder-decoder, 30-second windows, `faster-whisper`, WhisperX) and provider STT APIs, batch versus streaming and partial versus final results. Quality evaluation with WER and text normalisation, diarization and DER, hints for domain terms and hallucinations on silence.

### Sources

- [Radford et al.: Robust Speech Recognition via Large-Scale Weak Supervision (Whisper)](https://arxiv.org/abs/2212.04356)
- [openai/whisper](https://github.com/openai/whisper)
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper)
- [WhisperX](https://github.com/m-bain/whisperX)
- [pyannote.audio](https://github.com/pyannote/pyannote-audio)
- [OpenAI: Speech to text](https://developers.openai.com/api/docs/guides/speech-to-text)

### Tasks

- uk: Транскрибувати 5 однакових записів локальним `faster-whisper` двох розмірів і одним API STT; записати real-time factor (RTF) і вартість години аудіо для кожного варіанту.
  en: Transcribe the same 5 recordings with local `faster-whisper` in two sizes and with one STT API; record the real-time factor (RTF) and the cost per hour of audio for each option.
- uk: Зібрати тестовий набір із 20 кліпів з еталонними транскриптами і порахувати WER через `jiwer` до і після нормалізації тексту (регістр, пунктуація, числа); пояснити різницю.
  en: Build a test set of 20 clips with reference transcripts and compute WER with `jiwer` before and after text normalisation (case, punctuation, numbers); explain the difference.
- uk: Передати доменні терміни (назви продуктів, артикули) через `initial_prompt` у Whisper або через `prompt` в API STT і виміряти зміну WER і частки помилок саме в цих термінах; перевірити, що не зʼявилися вставки неозвучених слів.
  en: Pass domain terms (product names, SKUs) through `initial_prompt` in Whisper or `prompt` in an STT API and measure the change in WER and in the error rate on those terms specifically; check that no unspoken words were inserted.
- uk: Транскрибувати запис із довгими паузами і музикою з VAD-фільтром (`vad_filter` у `faster-whisper`) і без нього; знайти й порахувати галюциновані сегменти.
  en: Transcribe a recording with long pauses and music with and without the VAD filter (`vad_filter` in `faster-whisper`); find and count the hallucinated segments.
- uk: Зробити diarization розмови 2–3 спікерів через `pyannote.audio`, обʼєднати з word timestamps у транскрипт із мітками спікерів і порахувати DER на вручну розміченому фрагменті.
  en: Run diarization on a 2–3 speaker conversation with `pyannote.audio`, merge it with word timestamps into a speaker-labelled transcript and compute DER on a hand-labelled fragment.
- uk: Реалізувати streaming-транскрибацію з мікрофона: показувати partial результати, замінювати їх на final і виміряти час від кінця фрази до final тексту.
  en: Implement streaming transcription from a microphone: show partial results, replace them with final ones and measure the time from the end of a phrase to the final text.

### Project

uk: Сервіс транскрибації дзвінків: (1) приймає запис і повертає транскрипт з word timestamps і мітками спікерів у JSON та SRT; (2) відтворюваний eval-скрипт рахує нормалізований WER і DER на розміченому наборі з 20+ кліпів і виводить таблицю по кожному рушію; (3) файли довші за годину обробляються частинами без втрачених чи продубльованих слів на межах, що перевірено тестом; (4) локальний або API-рушій обирається конфігом, а RTF і вартість години аудіо логуються.
en: A call transcription service: (1) it accepts a recording and returns a transcript with word timestamps and speaker labels as JSON and SRT; (2) a reproducible eval script computes normalised WER and DER on a labelled set of 20+ clips and prints a table per engine; (3) files longer than an hour are processed in parts with no lost or duplicated words at the boundaries, checked by a test; (4) a local or API engine is chosen by config, and RTF and cost per audio hour are logged.

### Quiz: basic

#### 1

uk: Як рахується word error rate (WER)?
en: How is word error rate (WER) computed?

- [ ] uk: Частка правильних слів серед усіх слів гіпотези
  en: The share of correct words among all hypothesis words
- [x] uk: (замін + видалень + вставок) / кількість слів в еталоні
  en: (substitutions + deletions + insertions) / words in the reference
- [ ] uk: Кількість відмінних символів, поділена на довжину еталонного тексту
  en: The number of differing characters over the reference length
- [ ] uk: Одиниця мінус BLEU між гіпотезою та еталоном
  en: One minus BLEU between the hypothesis and the reference

why.uk: WER базується на edit distance на рівні слів між еталоном і гіпотезою. Варіант із символами описує CER — окрему метрику, корисну для мов без чітких меж слів.
why.en: WER is based on word-level edit distance between the reference and the hypothesis. The character variant describes CER, a separate metric useful for languages without clear word boundaries.

#### 2

uk: Модель дописала багато зайвих слів, і WER вийшов 120%. Чи це помилка в обчисленні?
en: The model added many extra words and WER came out at 120%. Is this a calculation bug?

- [ ] uk: Так: WER за визначенням лежить у межах від 0 до 100%
  en: Yes: by definition WER lies between 0 and 100%
- [ ] uk: Так: при такій кількості помилок WER рахують у символах
  en: Yes: with so many errors it must be computed in characters
- [ ] uk: Ні: понад 100% означає, що аудіо було в стерео
  en: No: above 100% means the audio was stereo
- [x] uk: Ні: вставки можуть дати більше помилок, ніж слів в еталоні
  en: No: insertions can produce more errors than reference words

why.uk: Знаменник — кількість слів в еталоні, а вставки додаються до чисельника без обмежень. Тому WER понад 100% можливий, наприклад, коли модель галюцинує на тиші.
why.en: The denominator is the number of reference words, while insertions add to the numerator without limit. So WER above 100% is possible, for example when the model hallucinates on silence.

#### 3

uk: Що отримує на вхід модель Whisper?
en: What does the Whisper model take as input?

- [x] uk: Log-Mel спектрограму аудіо 16 kHz вікнами по 30 секунд
  en: A log-Mel spectrogram of 16 kHz audio in 30-second windows
- [ ] uk: Сиру хвилю 44.1 kHz будь-якої довжини, оброблену за один прохід
  en: A raw 44.1 kHz waveform of any length, processed in a single pass
- [ ] uk: MFCC-ознаки аудіо 8 kHz вікнами по 10 секунд
  en: MFCC features of 8 kHz audio in 10-second windows
- [ ] uk: Послідовність фонем від окремого акустичного розпізнавача
  en: A phoneme sequence from a separate acoustic recogniser

why.uk: Whisper — encoder-decoder Transformer: encoder обробляє log-Mel спектрограму 30-секундного вікна, decoder генерує текстові токени. Довші записи обробляються послідовними вікнами.
why.en: Whisper is an encoder-decoder Transformer: the encoder processes the log-Mel spectrogram of a 30-second window and the decoder generates text tokens. Longer recordings are processed as consecutive windows.

#### 4

uk: На яке питання відповідає speaker diarization?
en: Which question does speaker diarization answer?

- [ ] uk: Якою мовою говорять у записі
  en: Which language is spoken in the recording
- [ ] uk: Де в записі починається й закінчується мовлення
  en: Where speech starts and ends in the recording
- [x] uk: Хто і коли говорив у записі
  en: Who spoke when in the recording
- [ ] uk: Що саме було сказано в записі
  en: What exactly was said in the recording

why.uk: Diarization ділить запис на сегменти й групує їх за спікерами, не знаючи тексту. Межі мовлення — задача VAD, а текст — задача STT.
why.en: Diarization splits a recording into segments and groups them by speaker without knowing the text. Speech boundaries are VAD's job, and the text is STT's job.

#### 5

uk: Чим streaming STT відрізняється від batch-транскрибації готового файлу?
en: How does streaming STT differ from batch transcription of a finished file?

- [ ] uk: Streaming завжди точніший, бо обробляє аудіо раніше й частіше
  en: Streaming is always more accurate, because it processes audio earlier and more often
- [ ] uk: Batch не вміє повертати word timestamps, а streaming завжди вміє
  en: Batch cannot return word timestamps, while streaming always can
- [ ] uk: Streaming не потребує визначення кінця фрази
  en: Streaming does not need end-of-phrase detection
- [x] uk: Streaming дає partial результати, які ще можуть змінитися
  en: Streaming gives partial results that may still change

why.uk: У streaming модель бачить лише аудіо до поточного моменту, тому проміжний текст уточнюється, доки не прийде final. Batch бачить увесь контекст і зазвичай трохи точніший.
why.en: In streaming the model sees only the audio up to now, so the interim text is refined until the final result arrives. Batch sees the whole context and is usually slightly more accurate.

#### 6

uk: На записах із довгими паузами Whisper видає фрази, яких ніхто не казав. Що найімовірніше відбувається і що зробити першим?
en: On recordings with long pauses Whisper outputs phrases nobody said. What is most likely happening and what should you do first?

- [ ] uk: Завеликий sample rate; знизити його до 8 kHz
  en: The sample rate is too high; lower it to 8 kHz
- [x] uk: Decoder галюцинує на не-мовленні; вирізати тишу через VAD
  en: The decoder hallucinates on non-speech; cut silence with VAD
- [ ] uk: Замалий beam size; збільшити його в кілька разів, щоб розширити пошук
  en: The beam size is too small; increase it several times to widen the search
- [ ] uk: Аудіо в стерео; змішати канали в mono перед декодуванням
  en: The audio is stereo; mix the channels down to mono before decoding

why.uk: Whisper — генеративна модель і на тиші чи музиці часто «вигадує» правдоподібний текст. VAD-фільтр, який подає лише сегменти з мовленням, — стандартний перший захід.
why.en: Whisper is a generative model and on silence or music it often invents plausible text. A VAD filter that passes only speech segments is the standard first measure.

### Quiz: advanced

#### 1

uk: Два STT-провайдери мають WER 8% і 11% на публічному бенчмарку. Ваш продукт — дзвінки у страхову компанію з номерами полісів. Як обрати?
en: Two STT providers have WER of 8% and 11% on a public benchmark. Your product is calls to an insurance company with policy numbers. How do you choose?

- [ ] uk: Взяти перший, бо публічний бенчмарк уже усереднює різні домени та акценти
  en: Take the first, because a public benchmark already averages different domains
- [ ] uk: Порівняти на синтезованому через TTS аудіо, щоб мати точні еталони без розмітки
  en: Compare on TTS-synthesised audio to have exact references without labelling
- [x] uk: Порівняти на власній розміченій вибірці дзвінків, окремо — помилки в номерах
  en: Compare on your own labelled call sample, scoring number errors separately
- [ ] uk: Взяти той, що підтримує більше мов, бо він краще узагальнює
  en: Take the one that supports more languages, because it generalises better

why.uk: Порядок моделей на чистому бенчмарку часто не зберігається на телефонному аудіо з акцентами й доменною лексикою. Загальний WER також ховає помилки в числах і назвах, які для бізнесу важать найбільше. Синтетичне аудіо не відтворює реальних умов дзвінка.
why.en: The ranking on a clean benchmark often does not hold on telephony audio with accents and domain vocabulary. Overall WER also hides errors in numbers and names, which matter most to the business. Synthetic audio does not reproduce real call conditions.

#### 2

uk: Клієнт із медицини забороняє виводити аудіо за межі свого VPC. Обсяг — тисячі годин записів на місяць, результат потрібен до ранку. Що обрати?
en: A healthcare client forbids audio from leaving its VPC. Volume is thousands of hours of recordings a month, with results needed by the morning. What do you choose?

- [ ] uk: Публічний API STT із zero data retention, бо аудіо не зберігається
  en: A public STT API with zero data retention, since the audio is never stored
- [ ] uk: Realtime speech-to-speech API, щоб скоротити кількість кроків
  en: A realtime speech-to-speech API to cut the number of steps
- [ ] uk: Розпізнавання в браузері кожного лікаря під час прийому
  en: Recognition in each doctor's browser during the appointment
- [x] uk: Self-hosted модель сімейства Whisper на GPU у VPC з batch-обробкою
  en: A self-hosted Whisper-family model on GPUs in the VPC with batch processing

why.uk: Zero data retention не скасовує того, що аудіо покидає VPC, тож вимогу порушено. Для великого нічного обсягу self-hosted модель із батчингом дає контроль над даними і передбачувану вартість, але вимагає власного eval і експлуатації GPU.
why.en: Zero data retention does not change the fact that audio leaves the VPC, so the requirement is broken. For a large overnight volume a self-hosted model with batching gives data control and predictable cost, but needs its own evals and GPU operations.

#### 3

uk: Щоб зменшити latency голосового агента, команда запускає LLM на partial транскриптах, не чекаючи final. Який ризик і як його контролювати?
en: To cut a voice agent's latency the team starts the LLM on partial transcripts without waiting for the final one. What is the risk and how do you control it?

- [ ] uk: Ризику немає: partial і final завжди збігаються вже після першої секунди мовлення
  en: There is no risk: partial and final always match after the first second of speech
- [x] uk: Partial може змінитися: відповідь спекулятивна, без побічних дій до final
  en: The partial may change: the reply is speculative, no side effects before final
- [ ] uk: Partial не містить пунктуації, тому LLM відмовиться відповідати або зависне
  en: Partials have no punctuation, so the LLM will refuse to answer or stall on them
- [ ] uk: Partial дорожчі за final, тому кожен виклик LLM на них треба обовʼязково кешувати
  en: Partials cost more than finals, so every LLM call made on them must be cached

why.uk: Кінець фрази може змінити зміст («скасуйте… ні, перенесіть»). Спекулятивну генерацію можна запускати, але її треба відкидати, якщо final відрізняється, а tool calls із побічними ефектами виконувати лише після final.
why.en: The end of a phrase can change the meaning ("cancel... no, reschedule"). Speculative generation is fine, but it must be discarded when the final differs, and tool calls with side effects must run only after the final.

#### 4

uk: Word timestamps від STT і сегменти від diarization не збігаються там, де спікери говорять одночасно. Який підхід до злиття правильний?
en: Word timestamps from STT and segments from diarization disagree where speakers talk over each other. Which merge approach is right?

- [ ] uk: Чергувати спікерів по реченнях, бо в діалозі говорять по черзі
  en: Alternate speakers by sentence, because people take turns in a dialogue
- [ ] uk: Віддати LLM лише текст і попросити вгадати, хто що сказав
  en: Give the LLM only the text and ask it to guess who said what
- [ ] uk: Кластеризувати embeddings речень тексту замість аудіо
  en: Cluster sentence embeddings of the text instead of the audio
- [x] uk: Кожне слово — до сегмента з найбільшим перетином у часі
  en: Each word to the segment with the largest time overlap

why.uk: Час — єдиний спільний ключ між двома системами, тому слова розподіляють за перетином інтервалів. Перекриття мовлення — відоме слабке місце, його варто позначати й враховувати в DER, а текстові евристики ігнорують акустику.
why.en: Time is the only shared key between the two systems, so words are assigned by interval overlap. Overlapped speech is a known weak spot that should be flagged and counted in DER, while text-only heuristics ignore the acoustics.

## Skill: text-to-speech

uk: Синтез мовлення (TTS)
en: Text-to-speech (TTS)
requires: audio-basics

### Description

uk: API TTS провайдерів (OpenAI, ElevenLabs, Cartesia) і відкриті моделі (Kokoro, Piper), streaming-синтез і time to first audio, формати виводу (PCM, Opus, MP3). Нормалізація тексту (числа, дати, скорочення), SSML і керування вимовою (`<break>`, `<say-as>`, `<phoneme>`), вибір голосу і стилю, voice cloning лише з підтвердженою згодою власника голосу.
en: Provider TTS APIs (OpenAI, ElevenLabs, Cartesia) and open models (Kokoro, Piper), streaming synthesis and time to first audio, output formats (PCM, Opus, MP3). Text normalisation (numbers, dates, abbreviations), SSML and pronunciation control (`<break>`, `<say-as>`, `<phoneme>`), voice and style selection, and voice cloning only with verified consent from the voice owner.

### Sources

- [OpenAI: Text to speech](https://developers.openai.com/api/docs/guides/text-to-speech)
- [OpenAI: Custom voices](https://developers.openai.com/api/docs/guides/custom-voices)
- [W3C: Speech Synthesis Markup Language (SSML) 1.1](https://www.w3.org/TR/speech-synthesis11/)
- [ElevenLabs: Text to speech best practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices)
- [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
- [Piper](https://github.com/OHF-Voice/piper1-gpl)

### Tasks

- uk: Синтезувати той самий абзац через один API TTS і одну локальну відкриту модель (Kokoro або Piper); виміряти time to first audio, загальний час і RTF локальної моделі на CPU.
  en: Synthesise the same paragraph with one TTS API and one local open model (Kokoro or Piper); measure time to first audio, total time and the local model's RTF on CPU.
- uk: Отримувати TTS як потік PCM і відтворювати шматки одразу після надходження; порівняти відчутну затримку з варіантом, де клієнт чекає на повний MP3.
  en: Receive TTS as a PCM stream and play chunks as soon as they arrive; compare the perceived delay with a variant where the client waits for a complete MP3.
- uk: Написати нормалізатор тексту для TTS вашою мовою: числа, суми з валютою, дати, номери телефонів, скорочення; покрити його 30 unit-тестами.
  en: Write a TTS text normaliser for your language: numbers, amounts with currency, dates, phone numbers, abbreviations; cover it with 30 unit tests.
- uk: Через SSML або теги провайдера додати паузу, прочитати номер телефону по цифрах (`<say-as>`) і задати вимову назви бренду (`<phoneme>` або pronunciation dictionary); порівняти з простим текстом.
  en: Using SSML or provider tags, add a pause, read a phone number digit by digit (`<say-as>`) and set the pronunciation of a brand name (`<phoneme>` or a pronunciation dictionary); compare with plain text.
- uk: Різати потокову відповідь LLM на речення і відправляти в TTS перше речення, щойно воно завершилося; виміряти виграш у time to first audio порівняно з синтезом усієї відповіді.
  en: Split a streaming LLM reply into sentences and send the first sentence to TTS as soon as it is complete; measure the gain in time to first audio compared with synthesising the whole reply.
- uk: Налаштувати voice cloning у провайдера, що вимагає згоди (наприклад, consent recording), зберігати артефакт згоди разом з voice ID і описати правила: хто може створювати голоси, як повідомляти слухачів і як видаляти голос на вимогу.
  en: Set up voice cloning with a provider that requires consent (for example, a consent recording), store the consent artifact with the voice ID and write down the rules: who may create voices, how listeners are informed and how a voice is deleted on request.

### Project

uk: Сервіс озвучення відповідей: (1) HTTP endpoint стримить аудіо (PCM або Opus), а time to first audio логуються з p50/p95; (2) нормалізація тексту і словник вимови доменних термінів покриті тестами, зокрема перевіркою через STT round-trip; (3) API-провайдер і локальна модель перемикаються конфігом, при помилці провайдера спрацьовує fallback; (4) повторювані фрази кешуються за ключем «текст + голос + налаштування», а hit rate видно в метриках.
en: A reply narration service: (1) an HTTP endpoint streams audio (PCM or Opus), and time to first audio is logged with p50/p95; (2) text normalisation and a pronunciation dictionary for domain terms are covered by tests, including an STT round-trip check; (3) an API provider and a local model are switched by config, with a fallback on provider errors; (4) repeated phrases are cached by a "text + voice + settings" key, and the hit rate is visible in metrics.

### Quiz: basic

#### 1

uk: Яка метрика TTS найбільше впливає на відчуття швидкості в голосовому діалозі?
en: Which TTS metric most affects perceived responsiveness in a voice dialogue?

- [ ] uk: Загальний час синтезу всієї відповіді від запиту до останнього байта
  en: Total synthesis time of the whole reply, from request to last byte
- [x] uk: Час до першого шматка аудіо (time to first audio)
  en: Time to the first audio chunk (time to first audio)
- [ ] uk: Bitrate вихідного аудіопотоку, який надсилається клієнту
  en: Bitrate of the output audio stream sent to the client
- [ ] uk: Кількість голосів і мов, доступних у каталозі провайдера
  en: Number of voices and languages the provider offers in its catalogue

why.uk: При streaming-відтворенні користувач чує початок, поки решта ще синтезується. Тому пауза перед першим звуком важить більше, ніж загальний час, якщо синтез іде швидше за відтворення.
why.en: With streaming playback the user hears the beginning while the rest is still being synthesised. So the pause before the first sound matters more than total time, as long as synthesis runs faster than playback.

#### 2

uk: Ваш сервер передає вихід TTS прямо в аудіопайплайн, що очікує сирі семпли. Який формат виводу уникає зайвого декодування?
en: Your server feeds TTS output straight into an audio pipeline that expects raw samples. Which output format avoids extra decoding?

- [ ] uk: MP3, бо менші файли приходять швидше
  en: MP3, because smaller files arrive faster
- [ ] uk: FLAC, бо він стискає звук без втрат якості
  en: FLAC, because it compresses audio without quality loss
- [ ] uk: AAC, бо його підтримують усі браузери
  en: AAC, because every browser supports it
- [x] uk: PCM, бо це вже готові семпли без контейнера
  en: PCM, because it is already samples with no container

why.uk: PCM можна одразу передавати в пайплайн чи на відтворення, а стиснені формати спершу треба декодувати. Для передачі мережею з обмеженою смугою натомість має сенс Opus.
why.en: PCM can go straight into the pipeline or to playback, while compressed formats must be decoded first. For transfer over a bandwidth-limited network, Opus makes sense instead.

#### 3

uk: Який елемент SSML вставляє паузу заданої тривалості?
en: Which SSML element inserts a pause of a given duration?

- [ ] `<prosody>`
- [ ] `<emphasis>`
- [x] `<break>`
- [ ] `<phoneme>`

why.uk: `<break time="500ms"/>` задає паузу. `<prosody>` керує темпом, висотою і гучністю, `<emphasis>` — наголосом, `<phoneme>` — вимовою через фонетичний запис.
why.en: `<break time="500ms"/>` sets a pause. `<prosody>` controls rate, pitch and volume, `<emphasis>` controls stress, and `<phoneme>` sets pronunciation through a phonetic transcription.

#### 4

uk: Навіщо нормалізувати текст перед TTS?
en: Why normalise text before TTS?

- [x] uk: Числа, дати і скорочення читаються по-різному залежно від контексту
  en: Numbers, dates and abbreviations are read differently by context
- [ ] uk: Щоб зменшити кількість символів у запиті й заплатити провайдеру менше
  en: To reduce the character count per request and pay the provider less
- [ ] uk: Бо TTS-моделі приймають лише текст у нижньому регістрі
  en: Because TTS models accept only lower-case text
- [ ] uk: Щоб прибрати пунктуацію, яка ламає інтонацію
  en: To strip punctuation, which breaks intonation

why.uk: «1/2», «10:30» чи «$5» можна прочитати кількома способами, і модель не завжди вгадує потрібний. Пунктуацію якраз варто залишати: вона допомагає моделі з паузами та інтонацією.
why.en: "1/2", "10:30" or "$5" can be read in several ways, and the model does not always guess the right one. Punctuation should actually stay: it helps the model with pauses and intonation.

#### 5

uk: Продукт має говорити голосом реальної людини. Що потрібно перед клонуванням голосу?
en: A product must speak in a real person's voice. What is required before cloning the voice?

- [ ] uk: Нічого, якщо записи цієї людини вже лежать у відкритому доступі в мережі
  en: Nothing, if recordings of this person are already publicly available online
- [ ] uk: Лише платна ліцензія TTS-провайдера на клонування
  en: Only a paid cloning licence from the TTS provider
- [x] uk: Явна задокументована згода власника голосу на таке використання
  en: Explicit, documented consent from the voice owner for this use
- [ ] uk: Згода потрібна лише для комерційного використання голосу на території ЄС
  en: Consent is needed only for commercial use of the voice in the EU

why.uk: Публічність записів не дає права створювати синтетичну копію голосу. Провайдери вимагають підтвердження згоди: наприклад, OpenAI для custom voices із запису просить окремий consent recording з фіксованою фразою.
why.en: Public availability of recordings does not grant the right to create a synthetic copy of a voice. Providers require proof of consent: for example, OpenAI asks for a separate consent recording with a fixed phrase for custom voices built from a recording.

#### 6

uk: Яка головна причина обрати локальну відкриту TTS-модель (наприклад, Kokoro чи Piper) замість API?
en: What is the main reason to choose a local open TTS model (for example, Kokoro or Piper) over an API?

- [ ] uk: Вона завжди звучить природніше за комерційні API
  en: It always sounds more natural than commercial APIs
- [ ] uk: Вона має нижчу latency на будь-якому залізі, навіть лише на CPU
  en: It has lower latency on any hardware, including CPU-only machines
- [x] uk: Дані лишаються у вас, немає оплати за символ, працює офлайн
  en: Data stays with you, no per-character fees, works offline
- [ ] uk: Вона вміє клонувати будь-який голос без згоди
  en: It can clone any voice without consent

why.uk: Локальна модель знімає питання передачі тексту провайдеру й оплати за обсяг, але якість і швидкість залежать від моделі та заліза. Вимоги до згоди на клонування не залежать від того, де працює модель.
why.en: A local model removes the issues of sending text to a provider and paying per volume, but quality and speed depend on the model and hardware. Consent requirements for cloning do not depend on where the model runs.

### Quiz: advanced

#### 1

uk: LLM стримить відповідь токенами, і її треба озвучувати якомога раніше. Як подавати текст у TTS?
en: An LLM streams its reply token by token, and it must be voiced as early as possible. How should text be fed to TTS?

- [ ] uk: Кожен токен окремим запитом, щоб звук почався миттєво
  en: Every token as a separate request so sound starts instantly
- [x] uk: Шматками до межі речення чи фрази, перший шматок короткий
  en: In pieces up to a sentence or clause boundary, short first piece
- [ ] uk: Лише повну відповідь, бо інакше зламається інтонація
  en: Only the complete reply, because otherwise intonation breaks
- [ ] uk: Шматками по 50 символів незалежно від пунктуації
  en: Fixed 50-character pieces regardless of punctuation

why.uk: Окремі токени дають рвану інтонацію і накладні витрати на кожен запит, повна відповідь — довгу паузу. Межі речень зберігають природну просодію, а короткий перший шматок зменшує time to first audio. Розрізання посеред слова псує вимову.
why.en: Single tokens give choppy intonation and per-request overhead, while the full reply gives a long pause. Sentence boundaries keep natural prosody, and a short first piece reduces time to first audio. Cutting mid-word breaks pronunciation.

#### 2

uk: IVR на кожному дзвінку вимовляє однакове привітання, а потім імʼя клієнта і суму боргу. Як зменшити вартість і latency синтезу?
en: An IVR says the same greeting on every call, followed by the customer's name and amount owed. How do you reduce synthesis cost and latency?

- [ ] uk: Синтезувати все наново на кожному дзвінку, щоб голос був однорідним
  en: Synthesise everything afresh on each call so the voice stays uniform
- [ ] uk: Кешувати повну фразу за ID клієнта і повторно використовувати її на кожному дзвінку
  en: Cache the full phrase per customer ID and reuse it on every following call
- [x] uk: Кешувати статичні частини, синтезувати лише змінні тим самим голосом
  en: Cache static parts; synthesise only the variable ones in the same voice
- [ ] uk: Перейти на вищий sample rate, щоб синтез ішов швидше
  en: Switch to a higher sample rate so synthesis runs faster

why.uk: Статичний текст достатньо синтезувати один раз; динамічна частина — лише імʼя та сума. Кеш за клієнтом швидко застаріває через зміну суми й зберігає персональні дані. Голос і налаштування мають збігатися, щоб склейка не була помітна.
why.en: Static text needs to be synthesised only once; the dynamic part is just the name and amount. A per-customer cache goes stale as the amount changes and stores personal data. Voice and settings must match so the splice is not audible.

#### 3

uk: У production TTS неправильно вимовляє назви ліків і бренду. Яке рішення найнадійніше?
en: In production TTS mispronounces drug and brand names. Which fix is most reliable?

- [ ] uk: Змінити голос, бо інший голос може вимовляти краще
  en: Change the voice, since another one may pronounce better
- [ ] uk: Переписати назви фонетично в базі контенту для всіх користувачів
  en: Rewrite the names phonetically in the content database shown to all users
- [ ] uk: Підвищити sample rate виводу, щоб вимова стала чіткішою
  en: Raise the output sample rate so pronunciation becomes clearer
- [x] uk: Лексикон вимови в шарі нормалізації і регресійний набір для перевірки
  en: A pronunciation lexicon in normalisation plus a regression set to check it

why.uk: Словник вимови (`<phoneme>` або pronunciation dictionary провайдера) застосовується лише при синтезі й не псує текст, який бачать користувачі. Регресійний набір, наприклад зі STT round-trip і вибірковим прослуховуванням, ловить повернення помилок після зміни моделі.
why.en: A pronunciation lexicon (`<phoneme>` or the provider's pronunciation dictionary) applies only at synthesis time and does not corrupt the text users see. A regression set, for example with an STT round-trip and spot listening, catches regressions after a model change.

#### 4

uk: Замовник хоче, щоб агент робив вихідні дзвінки клієнтам клонованим голосом CEO. Яка позиція інженера правильна?
en: A client wants the agent to make outbound calls to customers in the CEO's cloned voice. What is the engineer's correct position?

- [x] uk: Згода CEO, розкриття синтетичного голосу і перевірка законів про дзвінки
  en: CEO's verified consent, disclosed synthetic voice, a check of calling laws
- [ ] uk: Достатньо згоди CEO, бо слухачам не обовʼязково знати, що голос синтетичний
  en: The CEO's consent is enough, because listeners need not know the voice is synthetic
- [ ] uk: Достатньо записати голос із публічних виступів CEO, бо він публічна особа
  en: Recording the voice from the CEO's public talks is enough, because they are a public figure
- [ ] uk: Обмежень немає, якщо дзвінки йдуть лише наявним клієнтам компанії
  en: There are no restrictions if the calls go only to existing customers

why.uk: Окрім згоди власника голосу, діють правила для автоматизованих дзвінків: наприклад, FCC у 2024 році визнала AI-згенеровані голоси «штучними» в розумінні TCPA, тож на такі дзвінки поширюються вимоги про згоду отримувачів. Приховування синтетичного голосу також підриває довіру й полегшує шахрайство.
why.en: Besides the voice owner's consent, rules for automated calls apply: for example, in 2024 the FCC ruled that AI-generated voices are "artificial" under the TCPA, so recipient consent requirements apply to such calls. Hiding a synthetic voice also erodes trust and makes fraud easier.

## Skill: realtime-voice

uk: Realtime голосові агенти
en: Realtime voice agents
requires: speech-to-text, text-to-speech, async-python

### Description

uk: Архітектури голосових агентів: chained STT → LLM → TTS проти speech-to-speech realtime API (OpenAI Realtime API, Gemini Live API) і фреймворки LiveKit Agents та Pipecat. Транспорт (WebRTC для клієнтів, WebSocket між серверами, SIP і телефонія), turn-taking з VAD і semantic turn detection, barge-in з обрізанням непрослуханого аудіо, наскрізний latency budget і tool calls у голосовій розмові.
en: Voice agent architectures: chained STT → LLM → TTS versus speech-to-speech realtime APIs (OpenAI Realtime API, Gemini Live API) and the LiveKit Agents and Pipecat frameworks. Transport (WebRTC for clients, WebSocket between servers, SIP and telephony), turn-taking with VAD and semantic turn detection, barge-in with truncation of unplayed audio, the end-to-end latency budget and tool calls in a voice conversation.

### Sources

- [OpenAI: Realtime API](https://developers.openai.com/api/docs/guides/realtime)
- [OpenAI: Realtime conversations](https://developers.openai.com/api/docs/guides/realtime-conversations)
- [OpenAI: Voice activity detection](https://developers.openai.com/api/docs/guides/realtime-vad)
- [LiveKit Agents: Turns](https://docs.livekit.io/agents/logic/turns/)
- [Pipecat: Speech input and turn detection](https://docs.pipecat.ai/pipecat/learn/speech-input)
- [Twilio: Media Streams WebSocket messages](https://www.twilio.com/docs/voice/media-streams/websocket-messages)

### Tasks

- uk: Зібрати chained голосового бота (STT → LLM → TTS) на Pipecat або LiveKit Agents, що працює в браузері через WebRTC; логувати таймкоди кожного етапу для кожного ходу розмови.
  en: Build a chained voice bot (STT → LLM → TTS) on Pipecat or LiveKit Agents that runs in the browser over WebRTC; log timestamps of every stage for every conversation turn.
- uk: Зробити того самого бота на speech-to-speech realtime API через WebRTC, де браузер отримує ephemeral client secret від вашого backend; порівняти latency і якість із chained-версією на 10 однакових сценаріях.
  en: Build the same bot on a speech-to-speech realtime API over WebRTC, with the browser getting an ephemeral client secret from your backend; compare latency and quality with the chained version on 10 identical scenarios.
- uk: Реалізувати barge-in для WebSocket-транспорту: на `input_audio_buffer.speech_started` зупиняти відтворення, надсилати `conversation.item.truncate` з кількістю відтворених мілісекунд і перевірити, що модель не «памʼятає» непрозвучений текст.
  en: Implement barge-in for a WebSocket transport: on `input_audio_buffer.speech_started` stop playback, send `conversation.item.truncate` with the number of milliseconds played and check that the model does not "remember" the unspoken text.
- uk: Порівняти `server_vad` і `semantic_vad` (або turn detector у LiveKit чи Pipecat) на записах із паузами посеред речення; порахувати хибні завершення ходу і затримку відповіді.
  en: Compare `server_vad` and `semantic_vad` (or the turn detector in LiveKit or Pipecat) on recordings with pauses mid-sentence; count false end-of-turn detections and the reply delay.
- uk: Підключити телефонний номер через Twilio Media Streams (двонапрямний WebSocket, μ-law 8 kHz) до агента; при barge-in надсилати `clear`, а через `mark` відстежувати, що саме вже прозвучало.
  en: Connect a phone number to the agent through Twilio Media Streams (bidirectional WebSocket, 8 kHz μ-law); send `clear` on barge-in and use `mark` to track what has actually been played.
- uk: Додати tool call, що триває 2–3 секунди (наприклад, перевірку вільних слотів): агент коротко повідомляє, що перевіряє, лишається перериваним під час виконання, а тиша без звуку вимірюється.
  en: Add a tool call that takes 2–3 seconds (for example, a free-slot check): the agent briefly says it is checking, stays interruptible while it runs, and the silent gap is measured.

### Project

uk: Голосовий агент для запису на прийом: (1) працює і в браузері (WebRTC), і по телефону (SIP або Twilio) з однією бізнес-логікою; (2) для кожного ходу логується latency від кінця мовлення користувача до першого звуку агента, p50/p95 видно на дашборді, а budget розписано по етапах; (3) при перебиванні відтворення зупиняється, а в історії розмови лишається лише прозвучена частина, що перевірено тестом; (4) 20+ сценаріїв із синтезованим голосом проганяються автоматично, а успіх перевіряється за фінальним станом записів у БД.
en: A voice agent for booking appointments: (1) it works both in the browser (WebRTC) and over the phone (SIP or Twilio) with one set of business logic; (2) every turn logs the latency from the end of user speech to the agent's first audio, p50/p95 is shown on a dashboard, and the budget is broken down by stage; (3) on interruption playback stops and the conversation history keeps only the part that was played, checked by a test; (4) 20+ scenarios with a synthesised voice run automatically, and success is checked by the final state of bookings in the DB.

### Quiz: basic

#### 1

uk: Чому для аудіо з браузера до realtime-моделі зазвичай обирають WebRTC, а не WebSocket?
en: Why is WebRTC usually chosen over WebSocket for audio from a browser to a realtime model?

- [x] uk: WebRTC має UDP-транспорт, jitter buffer, Opus і echo cancellation
  en: WebRTC has UDP transport, a jitter buffer, Opus and echo cancellation
- [ ] uk: WebSocket не вміє передавати бінарні дані, лише текст
  en: WebSocket cannot carry binary data, only text
- [ ] uk: WebRTC шифрує медіа, а WebSocket шифрування взагалі не підтримує
  en: WebRTC encrypts traffic, while WebSocket has no encryption support
- [ ] uk: Realtime API приймають аудіо лише через WebRTC
  en: Realtime APIs accept audio only over WebRTC

why.uk: WebRTC створено для медіа в реальному часі: він переживає втрати пакетів і має вбудовану обробку звуку в браузері. WebSocket передає і бінарні дані, і має шифрування через `wss`; realtime API підтримують і WebSocket, переважно для server-to-server.
why.en: WebRTC is built for realtime media: it survives packet loss and has built-in audio processing in the browser. WebSocket carries binary data too and is encrypted via `wss`; realtime APIs also support WebSocket, mostly for server-to-server.

#### 2

uk: Що таке barge-in у голосовому агенті?
en: What is barge-in in a voice agent?

- [ ] uk: Агент перебиває користувача, якщо той говорить задовго без паузи
  en: The agent interrupts the user if they talk for too long without a pause
- [ ] uk: Переведення дзвінка з агента на живого оператора на вимогу користувача
  en: Transferring a call from the agent to a human operator on the user's request
- [x] uk: Користувач заговорив, поки агент говорить, і агент має замовкнути
  en: The user starts speaking while the agent talks, and the agent must stop
- [ ] uk: Користувач натискає кнопку, щоб почати говорити
  en: The user presses a button to start speaking

why.uk: Barge-in — природна поведінка в розмові: людина перебиває, і агент має швидко зупинити відтворення та слухати. Кнопка «натисни й говори» — це push-to-talk, а переведення на оператора — handoff.
why.en: Barge-in is natural conversational behaviour: a person interrupts, and the agent must quickly stop playback and listen. A press-to-talk button is push-to-talk, and transfer to an operator is a handoff.

#### 3

uk: Агент на realtime API підключений через WebSocket і відтворює аудіо на клієнті. Хто має обрізати непрослухану частину відповіді при перебиванні?
en: An agent on a realtime API is connected over WebSocket and plays audio on the client. Who must truncate the unplayed part of a reply on interruption?

- [ ] uk: Сервер API робить це автоматично, так само як і для WebRTC-зʼєднань
  en: The API server does it automatically, the same way it does for WebRTC
- [ ] uk: Ніхто: модель і так не враховує сказане в наступних ходах
  en: Nobody: the model ignores what it said in later turns anyway
- [x] uk: Клієнт: зупиняє відтворення і надсилає `conversation.item.truncate`
  en: The client: it stops playback and sends `conversation.item.truncate`
- [ ] uk: LLM сама визначає, що її перебили, за наступним текстом користувача
  en: The LLM itself detects the interruption from the user's next message

why.uk: У WebRTC і SIP сервер керує буфером вихідного аудіо й знає, що прозвучало. У WebSocket відтворення на боці клієнта, тож лише клієнт знає, скільки мілісекунд відіграно, і має повідомити про це, інакше модель вважатиме, що користувач почув усю відповідь.
why.en: With WebRTC and SIP the server manages the output audio buffer and knows what was played. With WebSocket playback is on the client, so only the client knows how many milliseconds were played and must report it, otherwise the model assumes the user heard the whole reply.

#### 4

uk: У chained-пайплайні STT, LLM і TTS швидкі, але агент усе одно відповідає із запізненням приблизно на пів секунди більше, ніж хочеться. Що перевірити першим?
en: In a chained pipeline STT, LLM and TTS are fast, but the agent still replies about half a second later than desired. What do you check first?

- [ ] uk: Sample rate і формат кодування аудіо на виході TTS
  en: The TTS output sample rate and audio encoding format
- [x] uk: Тривалість тиші, після якої VAD завершує хід
  en: The silence duration after which VAD ends the turn
- [ ] uk: `temperature` і налаштування top-p моделі LLM
  en: The LLM model's `temperature` and its top-p setting
- [ ] uk: Кількість інструментів, описаних у system prompt
  en: The number of tool definitions described in the prompt

why.uk: Агент не може почати відповідь, доки не вирішить, що користувач закінчив. Параметр на кшталт `silence_duration_ms` напряму додається до кожної відповіді, тож його треба балансувати з ризиком перебити користувача.
why.en: The agent cannot start replying until it decides the user has finished. A setting like `silence_duration_ms` adds directly to every reply, so it has to be balanced against the risk of cutting the user off.

#### 5

uk: Навіщо браузеру підключатися до realtime API через короткоживучий ephemeral token, який видає ваш backend?
en: Why should a browser connect to a realtime API with a short-lived ephemeral token issued by your backend?

- [ ] uk: Бо WebRTC не вміє передавати заголовки авторизації
  en: Because WebRTC cannot carry authorisation headers
- [ ] uk: Бо ephemeral token дешевший за звичайний API key
  en: Because an ephemeral token is cheaper than a regular API key
- [ ] uk: Бо ephemeral token зменшує latency першої відповіді
  en: Because an ephemeral token lowers first-reply latency
- [x] uk: Щоб постійний API key ніколи не потрапив на клієнт
  en: So the long-lived API key never reaches the client

why.uk: Усе, що є в браузері, може прочитати користувач. Backend видає короткоживучий секрет для однієї сесії і може заодно задати її конфігурацію та перевірити права.
why.en: Anything in the browser can be read by the user. The backend issues a short-lived secret for one session and can also set its configuration and check permissions.

#### 6

uk: У якому форматі Twilio Media Streams передає аудіо дзвінка на ваш WebSocket-сервер?
en: In which format does Twilio Media Streams send call audio to your WebSocket server?

- [ ] uk: Opus 48 kHz у бінарних frames
  en: Opus 48 kHz in binary frames
- [ ] uk: PCM16 24 kHz у бінарних frames
  en: PCM16 24 kHz in binary frames
- [x] uk: `audio/x-mulaw` 8000 Hz, закодований у base64 в JSON
  en: `audio/x-mulaw` 8000 Hz, base64-encoded inside JSON
- [ ] uk: MP3 44.1 kHz на 128 kbps, закодований у base64 в JSON
  en: MP3 44.1 kHz at 128 kbps, base64-encoded inside JSON

why.uk: Media Streams шле JSON-повідомлення `media` з μ-law 8 kHz у base64, і назад приймає той самий формат. Тому між телефонією і моделлю, що очікує, наприклад, PCM 24 kHz, потрібне перекодування й resampling, якщо модель не приймає μ-law напряму.
why.en: Media Streams sends JSON `media` messages with base64 8 kHz μ-law and accepts the same format back. So between telephony and a model that expects, say, 24 kHz PCM you need transcoding and resampling, unless the model accepts μ-law directly.

### Quiz: advanced

#### 1

uk: Банк вимагає, щоб кожна відповідь голосового агента перевірялася на відповідність правилам до того, як прозвучить, а текст зберігався для аудиту. Яку архітектуру обрати?
en: A bank requires every voice agent reply to be checked against compliance rules before it is spoken and the text to be stored for audit. Which architecture do you choose?

- [ ] uk: Speech-to-speech: найменша latency сама по собі покриває вимоги
  en: Speech-to-speech: the lowest latency covers the requirements on its own
- [ ] uk: Speech-to-speech із вищим порогом VAD для обережніших відповідей
  en: Speech-to-speech with a higher VAD threshold for more careful replies
- [ ] uk: Chained, але перевіряти вже синтезоване аудіо після відтворення
  en: Chained, but check the synthesised audio after it has been played
- [x] uk: Chained STT → LLM → TTS: текст перевіряється до синтезу
  en: Chained STT → LLM → TTS: the text is checked before synthesis

why.uk: У chained-пайплайні є явний текстовий крок між моделлю і синтезом, де можна застосувати guardrails і логування. Speech-to-speech дає природнішу і швидшу розмову, але проміжний текст там не є точкою контролю перед відтворенням. Перевірка після відтворення запізнюється.
why.en: A chained pipeline has an explicit text step between the model and synthesis where guardrails and logging can be applied. Speech-to-speech gives a more natural and faster conversation, but its intermediate text is not a control point before playback. Checking after playback is too late.

#### 2

uk: Користувачі диктують номер картки з паузами, і агент перебиває їх посередині. Збільшення тиші до 2 секунд виправило це, але весь діалог став повільним. Що краще?
en: Users dictate a card number with pauses, and the agent cuts them off midway. Raising the silence to 2 seconds fixed it, but the whole dialogue became slow. What is better?

- [ ] uk: Залишити 2 секунди всюди, бо для платежів точність важливіша за швидкість
  en: Keep 2 seconds everywhere, because for payments accuracy matters more than speed
- [x] uk: Semantic turn detection і довший таймаут лише на кроці збору цифр
  en: Semantic turn detection plus a longer timeout only when collecting digits
- [ ] uk: Знизити поріг VAD, щоб він чутливіше ловив тихе й невпевнене мовлення
  en: Lower the VAD threshold so it catches quiet and hesitant speech more readily
- [ ] uk: Перейти на batch STT, щоб бачити всю фразу перед відповіддю
  en: Switch to batch STT to see the whole phrase before replying

why.uk: Глобальний таймаут штрафує кожен хід заради одного кроку. Semantic turn detection розрізняє незавершену фразу («номер чотири один…») і завершену, а налаштування turn detection можна змінювати під стан діалогу.
why.en: A global timeout penalises every turn for the sake of one step. Semantic turn detection tells an unfinished phrase ("the number is four one...") from a finished one, and turn detection settings can be changed per dialogue state.

#### 3

uk: Tool call триває 4 секунди. Користувачі в тиші питають «алло?», і це запускає повторні відповіді та повторні виклики інструмента. Що робити?
en: A tool call takes 4 seconds. Users in the silence ask "hello?", which triggers repeated replies and repeated tool calls. What should you do?

- [ ] uk: Вимикати VAD на весь час виконання інструмента, щоб ніщо не перебивало
  en: Disable VAD for the whole time the tool runs so nothing can interrupt it
- [ ] uk: Перейти на більшу модель, щоб інструменти виконувалися швидше
  en: Switch to a larger model so tools run faster
- [x] uk: Коротка фраза перед викликом, асинхронний інструмент, захист від дублів
  en: A short phrase before the call, an async tool, and duplicate protection
- [ ] uk: Ставити музику очікування на кожен виклик інструмента
  en: Play hold music on every tool call

why.uk: Коротке «зараз перевірю» пояснює паузу, асинхронне виконання лишає агента здатним слухати, а ідемпотентність не дає повтору створити другий запис. Вимкнений VAD позбавляє користувача можливості виправитися, а розмір моделі не впливає на швидкість вашого backend.
why.en: A short "let me check" explains the pause, async execution keeps the agent able to listen, and idempotency stops a repeat from creating a second booking. Disabled VAD takes away the user's chance to correct themselves, and model size does not affect your backend's speed.

#### 4

uk: На гучномовці ноутбука агент постійно перебиває сам себе, хоча користувач мовчить. Яка найімовірніша причина?
en: On a laptop speaker the agent keeps interrupting itself even though the user is silent. What is the most likely cause?

- [ ] uk: Висока `temperature` змушує модель випадково обривати власні відповіді
  en: A high `temperature` makes the model randomly cut off its own replies
- [ ] uk: Невідповідність sample rate прискорює відтворення вдвічі
  en: A sample rate mismatch makes playback twice as fast
- [ ] uk: Модель вирішує завершити хід, коли відповідь стає задовгою для аудіо
  en: The model decides to end its turn when the reply grows too long for audio
- [x] uk: Голос агента з динаміка потрапляє в мікрофон і спрацьовує VAD
  en: The agent's voice from the speaker reaches the mic and triggers VAD

why.uk: Без acoustic echo cancellation власний голос агента виглядає для VAD як мовлення користувача. У браузері AEC вмикає WebRTC (`echoCancellation`), а в серверних чи телефонних інтеграціях про це треба подбати окремо.
why.en: Without acoustic echo cancellation the agent's own voice looks like user speech to VAD. In the browser WebRTC enables AEC (`echoCancellation`), while server or telephony integrations must take care of it separately.
