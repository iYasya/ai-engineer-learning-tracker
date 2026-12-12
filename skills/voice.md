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

- uk: Згенерувати WAV командою `say -o test.wav --file-format=WAVE --data-format=LEI16@16000 "..."` (macOS, ~10 s мовлення). Прочитати його через `soundfile` і вивести sample rate, кількість каналів, dtype і тривалість. Вручну порахувати очікуваний розмір PCM16 mono 16 kHz (`samples × 2` байти) і вивести різницю з розміром файлу: це заголовок WAV (44 байти в мінімальному WAV; macOS `say` додає padding-чанк `FLLR`, тож близько 4096 байт).
  en: Generate a WAV with `say -o test.wav --file-format=WAVE --data-format=LEI16@16000 "..."` (macOS, about 10 s of speech). Read it with `soundfile` and print the sample rate, channel count, dtype and duration. Compute the expected PCM16 mono 16 kHz size by hand (`samples × 2` bytes) and print the difference from the file size: it is the WAV header (44 bytes in a minimal WAV; macOS `say` adds a `FLLR` padding chunk, so about 4096 bytes).
- uk: Згенерувати стерео MP3 44.1 kHz із білим шумом (`ffmpeg -f lavfi -i anoisesrc=d=5 -ac 2 -ar 44100 noise.mp3`). Через `ffmpeg` перетворити його на PCM16 mono 16 kHz WAV і на μ-law 8 kHz (`-ar 8000 -acodec pcm_mulaw`). Побудувати спектрограми всіх трьох файлів з однаковою віссю частот 0–8 kHz. Вивести частку енергії в смузі 4–8 kHz для 16 kHz-версії та для 8 kHz-версії, передискретизованої назад до 16 kHz; для другої вона має бути ≈ 0.
  en: Generate a stereo 44.1 kHz MP3 of white noise (`ffmpeg -f lavfi -i anoisesrc=d=5 -ac 2 -ar 44100 noise.mp3`). Use `ffmpeg` to convert it into PCM16 mono 16 kHz WAV and into 8 kHz μ-law (`-ar 8000 -acodec pcm_mulaw`). Plot spectrograms of all three files on the same 0–8 kHz frequency axis. Print the share of energy in the 4–8 kHz band for the 16 kHz version and for the 8 kHz version resampled back to 16 kHz; for the latter it must be about 0.
- uk: Зменшити sample rate тестового sweep-сигналу з 48 kHz до 16 kHz двома способами: відкиданням кожних двох із трьох семплів і через `scipy.signal.resample_poly`; показати aliasing на спектрограмі першого варіанту.
  en: Downsample a test sweep signal from 48 kHz to 16 kHz in two ways: by dropping two of every three samples and with `scipy.signal.resample_poly`; show the aliasing on the spectrogram of the first variant.
- uk: Написати генератор, який приймає потік PCM16 mono 16 kHz шматками довільної довжини (зокрема з розрізаним навпіл семплом) і віддає рівні frames по 20 ms (320 семплів = 640 байтів) як float32 у діапазоні [-1, 1]. Тести з шматками по 1, 3, 639 і 641 байт перевіряють, що всі frames мають 320 семплів, що склеєний вихід дорівнює входу (без пропусків і дублів) і що залишок, менший за frame, не губиться.
  en: Write a generator that takes a PCM16 mono 16 kHz stream in pieces of any length (including a sample split in half) and yields even 20 ms frames (320 samples = 640 bytes) as float32 in [-1, 1]. Tests with pieces of 1, 3, 639 and 641 bytes check that every frame has 320 samples, that the joined output equals the input (no gaps or duplicates) and that a leftover shorter than a frame is not lost.
- uk: Скриптом зібрати тестовий запис: 5 фраз з LibriSpeech `test-clean` з паузами по 2 s, змішаних із білим шумом при SNR 10 dB; часові межі мовлення відомі зі скрипту. Запустити Silero VAD (`pip install silero-vad`, CPU) і простий RMS-поріг на 20 ms frames. Записати таблицю: метод | знайдені сегменти | хибні спрацювання (сегмент без мовлення) | пропущені фрази.
  en: Build a test recording with a script: 5 phrases from LibriSpeech `test-clean` separated by 2 s pauses, mixed with white noise at 10 dB SNR; the speech boundaries are known from the script. Run Silero VAD (`pip install silero-vad`, CPU) and a simple RMS threshold on 20 ms frames. Record a table: method | segments found | false triggers (a segment with no speech) | missed phrases.
- uk: Взяти 60 s мовлення з LibriSpeech `test-clean` і закодувати в Opus (`libopus`, `-application voip`) на 12, 24 і 32 kbit/s та в MP3 на 64 kbit/s. Записати таблицю: кодек | bitrate | розмір, KB | очікуваний розмір (bitrate × 60 / 8) | оцінка розбірливості 1–5 на навушниках. Під таблицею одним реченням пояснити, чому Opus voip на 12–24 kbit/s достатньо для мовлення.
  en: Take 60 s of speech from LibriSpeech `test-clean` and encode it to Opus (`libopus`, `-application voip`) at 12, 24 and 32 kbit/s and to MP3 at 64 kbit/s. Record a table: codec | bitrate | size, KB | expected size (bitrate × 60 / 8) | intelligibility score 1–5 on headphones. Below the table, explain in one sentence why Opus voip at 12–24 kbit/s is enough for speech.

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

#### 7

uk: Ви записуєте мовлення з bit depth 24 замість 16 при тому самому sample rate. Що змінюється?
en: You record speech at 24-bit depth instead of 16 bits with the same sample rate. What changes?

- [ ] uk: Розширюється смуга частот, яку можна записати без втрат
  en: The band of frequencies that can be recorded gets wider
- [x] uk: Зростає динамічний діапазон і зменшується шум квантування
  en: Dynamic range grows and quantisation noise drops
- [ ] uk: Зменшується затримка, бо кожен семпл несе більше даних
  en: Latency drops, because each sample carries more data
- [ ] uk: Звук стає стерео, бо додаткові біти кодують другий канал
  en: The sound becomes stereo, as the extra bits encode a second channel

why.uk: Bit depth визначає точність амплітуди кожного семпла (приблизно 6 dB динамічного діапазону на біт), а смугу частот задає лише sample rate. Для STT 16 бітів зазвичай достатньо.
why.en: Bit depth sets how precisely each sample's amplitude is stored (roughly 6 dB of dynamic range per bit), while the frequency band depends only on the sample rate. For STT 16 bits is usually enough.

#### 8

uk: Сирий PCM16 mono, записаний на 16 kHz, відкрили в аудіоредакторі, вказавши 8 kHz. Що ви почуєте?
en: Raw PCM16 mono recorded at 16 kHz is opened in an audio editor with 8 kHz declared. What will you hear?

- [ ] uk: Шум і тріск, бо байти прочитано в неправильному порядку
  en: Noise and crackle, because the bytes are read in the wrong order
- [ ] uk: Нормальний голос, бо редактор сам визначить справжню частоту
  en: A normal voice, because the editor detects the real rate by itself
- [x] uk: Удвічі довший запис із нижчим голосом
  en: A recording twice as long with a lower-pitched voice
- [ ] uk: Удвічі коротший запис із вищим голосом
  en: A recording half as long with a higher-pitched voice

why.uk: У сирому PCM немає заголовка, тож програвач вірить вказаній частоті й відтворює 16000 семплів за дві секунди замість однієї. Усі частоти падають удвічі, тому голос звучить повільно й низько.
why.en: Raw PCM has no header, so the player trusts the declared rate and plays 16000 samples over two seconds instead of one. Every frequency is halved, so the voice sounds slow and low.

#### 9

uk: У записі багато семплів дорівнюють 32767 або -32768, і голос хрипить. Чи допоможе зменшити гучність файлу після запису?
en: Many samples in a recording equal 32767 or -32768, and the voice sounds harsh. Will lowering the file's volume after recording help?

- [ ] uk: Так: зменшення гучності поверне зрізані верхівки хвилі
  en: Yes: lowering the volume brings the clipped peaks back
- [x] uk: Ні: піки вже зрізано, треба зменшити підсилення під час запису
  en: No: the peaks are already cut; lower the gain while recording
- [ ] uk: Так, якщо після цього перетворити файл на float32
  en: Yes, if the file is then converted to float32
- [ ] uk: Ні, бо це aliasing, і його прибирає лише resampling з фільтром
  en: No, this is aliasing, and only resampling with a filter removes it

why.uk: Це clipping: сигнал вийшов за межі int16, і верхівки хвилі стали пласкими. Інформацію про їхню справжню форму втрачено, тому пізніше зменшення гучності лише робить спотворений сигнал тихішим.
why.en: This is clipping: the signal went past the int16 range and the wave tops became flat. Their real shape is lost, so lowering the volume later only makes the distorted signal quieter.

#### 10

uk: VAD приймає frames по 20 ms у форматі PCM16 mono 16 kHz. Скільки байтів має бути в кожному frame?
en: A VAD accepts 20 ms frames of PCM16 mono 16 kHz. How many bytes must each frame hold?

- [ ] 320
- [ ] 1280
- [x] 640
- [ ] 32000

why.uk: 16000 семплів за секунду × 0.02 s = 320 семплів, а кожен семпл PCM16 займає 2 байти, тобто 640 байтів. Число 320 — це кількість семплів, а не байтів.
why.en: 16000 samples per second × 0.02 s = 320 samples, and each PCM16 sample takes 2 bytes, so 640 bytes. The figure 320 is the sample count, not the byte count.

#### 11

uk: Чим log-Mel спектрограма відрізняється від звичайної лінійної спектрограми?
en: How does a log-Mel spectrogram differ from an ordinary linear spectrogram?

- [x] uk: Частоти згруповано за mel-шкалою, детальнішою на низьких частотах
  en: Frequencies are grouped on the mel scale, finer at low frequencies
- [ ] uk: Вона показує лише амплітуду в часі без жодної частотної інформації
  en: It shows only amplitude over time, with no frequency information at all
- [ ] uk: Вона зберігає фазу, тому з неї можна точно відновити вихідний сигнал
  en: It keeps the phase, so the original signal can be restored from it exactly
- [ ] uk: Mel-шкала рівномірно ділить усі частоти від нуля до межі Найквіста
  en: The mel scale splits all frequencies evenly from zero up to the Nyquist limit

why.uk: Mel-шкала наближає сприйняття висоти звуку людиною: смуги вузькі на низьких частотах і широкі на високих, а логарифм стискає амплітуди, як слух. Фазу відкидають, тому точно відновити сигнал зі спектрограми не можна.
why.en: The mel scale approximates human pitch perception: bands are narrow at low frequencies and wide at high ones, and the log compresses amplitudes the way hearing does. The phase is dropped, so the signal cannot be restored exactly from the spectrogram.

#### 12

uk: Користувач надіслав MP3 на 32 kbit/s. Ви конвертували його у WAV PCM16 48 kHz. Що ви отримали?
en: A user sent a 32 kbit/s MP3. You converted it to WAV PCM16 at 48 kHz. What did you get?

- [ ] uk: Якість без втрат, бо WAV не стискає дані
  en: Lossless quality, because WAV does not compress data
- [ ] uk: Відновлені високі частоти, бо sample rate тепер 48 kHz
  en: Restored high frequencies, because the sample rate is now 48 kHz
- [ ] uk: Файл, який STT не прочитає без окремого MP3-декодера
  en: A file that STT cannot read without a separate MP3 decoder
- [x] uk: Більший файл із тими самими артефактами стиснення
  en: A bigger file with the same compression artifacts

why.uk: MP3 — lossy-кодек: відкинуту під час кодування інформацію декодування не повертає. Конвертація у WAV лише розпаковує вже спотворений сигнал у сирі семпли, тому файл росте, а якість не змінюється.
why.en: MP3 is a lossy codec: decoding does not bring back what encoding threw away. Converting to WAV only unpacks the already degraded signal into raw samples, so the file grows while quality stays the same.

#### 13

uk: Два кліпи нормалізовано за піком до -1 dBFS, але один звучить помітно тихіше. Чому і що робити?
en: Two clips are peak-normalised to -1 dBFS, but one sounds noticeably quieter. Why, and what should you do?

- [ ] uk: Один кліп має нижчий sample rate; треба вирівняти sample rate
  en: One clip has a lower sample rate; make the sample rates equal
- [x] uk: Пік не відображає сприйману гучність; нормалізувати за LUFS
  en: Peak does not reflect perceived loudness; normalise by LUFS
- [ ] uk: Пікова нормалізація працює лише для стерео; зробити обидва стерео
  en: Peak normalisation only works for stereo; make both clips stereo
- [ ] uk: Тихіший кліп має менший bit depth; перетворити його на 24 біти
  en: The quieter clip has a lower bit depth; convert it to 24 bits

why.uk: Пік задає один найгучніший сплеск, навіть якщо решта сигналу тиха. Інтегрована гучність у LUFS (EBU R128, фільтр `loudnorm` у `ffmpeg`) враховує сприйняття на всьому відрізку.
why.en: The peak is set by a single loudest spike even when the rest of the signal is quiet. Integrated loudness in LUFS (EBU R128, the `loudnorm` filter in `ffmpeg`) reflects perception over the whole clip.

#### 14

uk: Що робить μ-law (G.711) із семплами мовлення?
en: What does μ-law (G.711) do to speech samples?

- [ ] uk: Стискає сигнал у частотній області, як MP3, відкидаючи нечутні частоти
  en: Compresses in the frequency domain like MP3, dropping inaudible frequencies
- [ ] uk: Зберігає кожен семпл у 16 бітах, але додає до кожного контрольну суму
  en: Stores each sample in 16 bits but adds a checksum to every one of them
- [x] uk: Квантує кожен семпл у 8 бітів нерівномірно: тихі рівні точніші
  en: Quantises each sample to 8 bits non-uniformly: quiet levels are finer
- [ ] uk: Передає лише фрагменти з мовленням, а паузи повністю пропускає
  en: Sends only the fragments with speech and skips the pauses entirely

why.uk: μ-law — логарифмічне компандування: 8 бітів на семпл замість 14 бітів лінійного PCM, з дрібнішими кроками для тихих рівнів, тож відносна похибка приблизно однакова на всіх рівнях гучності. На 8 kHz це дає 64 kbit/s без жодного частотного аналізу.
why.en: μ-law is logarithmic companding: 8 bits per sample instead of 14 bits of linear PCM, with finer steps for quiet levels, so the relative error stays roughly the same at every loudness. At 8 kHz that gives 64 kbit/s with no frequency analysis at all.

#### 15

uk: Колл-центр записує дзвінки у стерео: клієнт у лівому каналі, оператор — у правому. Ви зводите все в mono перед STT. Що ви втрачаєте?
en: A call centre records calls in stereo: the customer on the left channel, the agent on the right. You downmix everything to mono before STT. What do you lose?

- [ ] uk: Нічого: mono лише вдвічі зменшує розмір файлу
  en: Nothing: mono only halves the file size
- [ ] uk: Половину смуги частот, бо в mono межа Найквіста вдвічі нижча
  en: Half the frequency band, because mono has half the Nyquist limit
- [ ] uk: Точність timestamps, бо в mono менше семплів за секунду часу
  en: Timestamp accuracy, because mono has fewer samples per second of time
- [x] uk: Готове розділення мовців: кожен канал — окремий мовець
  en: Free speaker separation: each channel is one speaker

why.uk: Канали — це окремі записи з тим самим sample rate, тож mono не змінює ні смугу, ні часову точність. Зате окремі канали дають мовців без diarization і без помилок на перекритті голосів.
why.en: Channels are separate recordings at the same sample rate, so mono changes neither the band nor the time precision. Separate channels, however, give you the speakers without diarization and without errors on overlapping speech.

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

#### 5

uk: Сервер отримує аудіо 48 kHz фрагментами по 20 ms і для кожного окремо викликає `resample_poly` до 16 kHz. На стиках фрагментів чути клацання. У чому причина?
en: A server receives 48 kHz audio in 20 ms chunks and calls `resample_poly` to 16 kHz on each one separately. Clicks are audible at the chunk joins. What is the cause?

- [x] uk: Фільтр щоразу стартує без історії; треба переносити його стан
  en: The filter restarts with no history; carry its state across chunks
- [ ] uk: 20 ms замало для resampling; фрагменти мають бути щонайменше по секунді
  en: 20 ms is too short to resample; chunks must be at least a second long
- [ ] uk: Співвідношення 48/16 не ціле, тому похибка накопичується між фрагментами
  en: The 48/16 ratio is not an integer, so error builds up between chunks
- [ ] uk: Клацання дає aliasing; перед resampling треба підняти гучність сигналу
  en: The clicks come from aliasing; raise the signal volume before resampling

why.uk: Anti-aliasing фільтр спирається на сусідні семпли, а окремий виклик доповнює краї фрагмента нулями, тож на кожному стику зʼявляється розрив. У потоці потрібен resampler, що переносить стан фільтра між фрагментами; співвідношення 48/16 = 3 якраз ціле.
why.en: The anti-aliasing filter relies on neighbouring samples, and a separate call pads the chunk edges with zeros, so every join gets a discontinuity. A stream needs a resampler that carries filter state across chunks; the 48/16 = 3 ratio is in fact an integer.

#### 6

uk: Для живого аудіопотоку хочуть застосувати двопрохідну нормалізацію EBU R128, як для файлів. Що з цим не так?
en: The team wants to apply two-pass EBU R128 normalisation to a live audio stream, as they do for files. What is wrong with this?

- [ ] uk: Нічого: достатньо виконувати обидва проходи для кожного 20 ms frame
  en: Nothing: just run both passes on every 20 ms frame separately
- [x] uk: Перший прохід міряє весь файл, а в потоці його немає; потрібна AGC
  en: The first pass needs the whole file, which a stream lacks; use AGC
- [ ] uk: EBU R128 визначено лише для музики й телебачення, а не для мовлення
  en: EBU R128 is defined only for music and television, not for speech
- [ ] uk: У потоці нормалізація не потрібна, бо кодек Opus виконує її сам
  en: A stream needs no normalisation, because the Opus codec does it itself

why.uk: Інтегрована гучність потребує всього сигналу наперед. У живому потоці застосовують AGC або однопрохідну нормалізацію з ковзним вікном і limiter, погоджуючись на невеликі коливання гучності; нормалізація кожного frame окремо дає «пампінг».
why.en: Integrated loudness needs the whole signal up front. A live stream uses AGC or one-pass normalisation with a sliding window and a limiter, accepting small loudness swings; normalising each frame on its own causes pumping.

#### 7

uk: STT часто пропускає початок першого слова в сегментах, які вирізав VAD. Що виправить це з найменшими втратами?
en: STT often drops the start of the first word in segments cut out by VAD. What fixes this at the lowest cost?

- [ ] uk: Підняти поріг VAD, щоб він спрацьовував лише на впевненому мовленні
  en: Raise the VAD threshold so it fires only on confident speech
- [ ] uk: Вимкнути VAD і надсилати в STT весь потік разом із тишею
  en: Turn VAD off and send the whole stream, silence included, to STT
- [ ] uk: Збільшити frame VAD до однієї секунди, щоб межі були точнішими
  en: Increase the VAD frame to one second so the boundaries are more precise
- [x] uk: Додати pre-roll: кільцевий буфер і кілька сотень ms до початку сегмента
  en: Add pre-roll: a ring buffer and a few hundred ms before the segment start

why.uk: VAD спрацьовує із запізненням на тихих приголосних на початку слова. Кільцевий буфер із кількома сотнями мілісекунд перед точкою старту (як `speech_pad_ms` у Silero VAD) повертає їх, а вимкнення VAD повертає галюцинації на тиші й зайві витрати.
why.en: VAD fires late on quiet consonants at the start of a word. A ring buffer adding a few hundred milliseconds before the start point (like `speech_pad_ms` in Silero VAD) brings them back, while turning VAD off brings back hallucinations on silence and extra cost.

#### 8

uk: Записи дзвінків надходять як μ-law 8 kHz і зберігатимуться роками для повторної транскрибації новими моделями. Як їх зберігати?
en: Call recordings arrive as 8 kHz μ-law and will be kept for years to be re-transcribed by newer models. How should you store them?

- [ ] uk: Перекодувати в MP3 64 kbit/s, бо він компактний і всюди підтримується
  en: Transcode to 64 kbit/s MP3, as it is compact and supported everywhere
- [ ] uk: Апсемплити до PCM24 48 kHz, щоб майбутні моделі мали запас якості
  en: Upsample to 48 kHz PCM24 so future models have quality headroom
- [x] uk: Зберегти оригінальні μ-law байти без перекодування, наприклад у WAV
  en: Keep the original μ-law bytes with no transcoding, for example in WAV
- [ ] uk: Зберігати лише транскрипти, бо нові моделі однаково працюють із текстом
  en: Store only transcripts, since newer models work on text anyway

why.uk: Кожне lossy-перекодування додає нові артефакти, а апсемплінг лише роздуває файли без нової інформації. μ-law — це вже компактні 64 kbit/s, а оригінал дає майбутнім моделям найкращий можливий вхід.
why.en: Every lossy transcode adds new artifacts, and upsampling only inflates files without adding information. μ-law is already a compact 64 kbit/s, and the original gives future models the best possible input.

#### 9

uk: Після мікшування у float32 частина семплів виходить за межі [-1, 1], а код робить `(x * 32767).astype(np.int16)`. Що станеться і як правильно?
en: After mixing in float32 some samples fall outside [-1, 1], and the code does `(x * 32767).astype(np.int16)`. What happens, and what is the right way?

- [ ] uk: NumPy сам обріже значення до меж int16, тож усе гаразд
  en: NumPy clips the values to the int16 range by itself, so all is fine
- [x] uk: Значення переповняться й дадуть тріски; спершу `np.clip` або limiter
  en: Values overflow into cracks; apply `np.clip` or a limiter first
- [ ] uk: Виникне aliasing, тому перед перетворенням потрібен low-pass фільтр
  en: Aliasing appears, so a low-pass filter is needed before the conversion
- [ ] uk: Втратиться лише точність молодших бітів, яку на слух не помітно
  en: Only the precision of the low bits is lost, which is inaudible

why.uk: Приведення float до int16 не насичує значення: те, що виходить за межі, перетворюється на непередбачувані числа, часто з протилежним знаком, і це чути як гучні тріски. Значення треба обрізати через `np.clip` або привести limiter-ом до допустимого діапазону.
why.en: Casting float to int16 does not saturate: out-of-range values turn into unpredictable numbers, often with the opposite sign, which sound like loud cracks. Clip with `np.clip` or bring the level into range with a limiter first.

#### 10

uk: Команда хоче поставити агресивний neural noise suppression перед STT, «щоб покращити розпізнавання». Яка позиція правильна?
en: The team wants to put aggressive neural noise suppression in front of STT "to improve recognition". What is the right position?

- [ ] uk: Це завжди знижує WER, бо модель отримує чистіший сигнал
  en: It always lowers WER, because the model gets a cleaner signal
- [ ] uk: Він потрібен лише для 8 kHz, а на 16 kHz шум не впливає на STT
  en: It is only needed at 8 kHz; at 16 kHz noise does not affect STT
- [x] uk: Може спотворити мовлення й підняти WER; перевірити на своїх записах
  en: It can distort speech and raise WER; test it on your own calls
- [ ] uk: Його треба ставити після STT, щоб очистити від шуму вже готовий текст
  en: It belongs after STT, to clean the noise out of the finished text

why.uk: Сучасні STT-моделі навчено на шумних даних, а агресивне шумозаглушення може зрізати частину мовлення й додати артефакти, до яких модель не звикла. Тому рішення ухвалюють лише за WER на реальних записах із ним і без нього.
why.en: Modern STT models are trained on noisy data, while aggressive suppression can cut parts of speech and add artifacts the model has not seen. So the decision is made only by WER on real recordings with and without it.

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

- uk: Взяти 5 кліпів із LibriSpeech `test-clean` (по 10–30 s). Транскрибувати їх через `faster-whisper` `small` і `large-v3-turbo` (на Mac лише CPU, `compute_type="int8"`) та через одне API STT (наприклад, OpenAI `gpt-transcribe`, ~$0.0045/хв, менше $0.05 на завдання). Записати таблицю: рушій | сумарна тривалість аудіо | час обробки | RTF (час обробки / тривалість) | вартість години аудіо ($0 для локального).
  en: Take 5 clips from LibriSpeech `test-clean` (10–30 s each). Transcribe them with `faster-whisper` `small` and `large-v3-turbo` (CPU only on Mac, `compute_type="int8"`) and with one STT API (for example OpenAI `gpt-transcribe`, about $0.0045/min, under $0.05 for the task). Record a table: engine | total audio duration | processing time | RTF (processing time / duration) | cost per audio hour ($0 for local).
- uk: Взяти 20 кліпів із LibriSpeech `test-clean` з еталонними транскриптами і транскрибувати їх `faster-whisper` `small`. Порахувати WER через `jiwer` на сирому тексті та після нормалізації (lowercase, без пунктуації, числа словами, наприклад `EnglishTextNormalizer` з `openai-whisper`). Записати таблицю: кліп | WER сирий | WER нормалізований, середні значення і 3 типові помилки, які зникли після нормалізації.
  en: Take 20 clips with reference transcripts from LibriSpeech `test-clean` and transcribe them with `faster-whisper` `small`. Compute WER with `jiwer` on raw text and after normalisation (lowercase, no punctuation, numbers as words, e.g. `EnglishTextNormalizer` from `openai-whisper`). Record a table: clip | raw WER | normalised WER, the means, and 3 typical errors that disappeared after normalisation.
- uk: Записати або синтезувати (`say`) 10 речень із 5 доменними термінами (назви продуктів, артикули на кшталт "XR-450") і 5 контрольних речень без них. Транскрибувати з `initial_prompt` (або `hotwords`) у `faster-whisper` чи `prompt` в API STT і без нього. Записати таблицю: режим | WER | частка правильно розпізнаних термінів | терміни, вставлені в контрольні речення (має бути 0).
  en: Record or synthesise (`say`) 10 sentences with 5 domain terms (product names, SKUs such as "XR-450") and 5 control sentences without them. Transcribe with and without `initial_prompt` (or `hotwords`) in `faster-whisper` or `prompt` in an STT API. Record a table: mode | WER | share of terms recognised correctly | terms inserted into control sentences (must be 0).
- uk: Скриптом склеїти запис: 30 s мовлення з LibriSpeech, 30 s тиші, 30 s музики (наприклад, `librosa.ex('nutcracker')`), ще 30 s мовлення. Транскрибувати `faster-whisper` з `vad_filter=True` і без нього. Галюцинований сегмент — це сегмент, чий текст лежить у тиші чи музиці або відсутній в еталоні. Записати таблицю: режим | сегментів | галюцинованих сегментів | їхній текст.
  en: Build a recording with a script: 30 s of LibriSpeech speech, 30 s of silence, 30 s of music (e.g. `librosa.ex('nutcracker')`), then 30 s more speech. Transcribe it with `faster-whisper` with and without `vad_filter=True`. A hallucinated segment is one whose text falls in the silence or music, or is not in the reference. Record a table: mode | segments | hallucinated segments | their text.
- uk: Взяти 5 хвилин розмови 2–3 спікерів (корпус AMI через HF `edinburghcstr/ami` або власний запис). Запустити `pyannote.audio` 4 з `pyannote/speaker-diarization-community-1` на CPU/MPS; для цього потрібні безкоштовний HF-акаунт, прийняті умови моделі й токен. Обʼєднати сегменти спікерів із word timestamps `faster-whisper` (`word_timestamps=True`) у транскрипт виду `[SPEAKER_00 00:12] текст`.
  en: Take 5 minutes of a 2–3 speaker conversation (the AMI corpus via HF `edinburghcstr/ami`, or your own recording). Run `pyannote.audio` 4 with `pyannote/speaker-diarization-community-1` on CPU/MPS; it needs a free HF account, accepted model conditions and a token. Merge the speaker segments with `faster-whisper` word timestamps (`word_timestamps=True`) into a transcript like `[SPEAKER_00 00:12] text`.
- uk: Вручну розмітити 2 хвилини того самого запису у форматі RTTM (або взяти еталон AMI) і порахувати DER через `pyannote.metrics`. Вивести DER і його складові: missed speech, false alarm, confusion.
  en: Hand-label 2 minutes of the same recording in RTTM format (or use the AMI reference) and compute DER with `pyannote.metrics`. Print DER and its parts: missed speech, false alarm, confusion.
- uk: Реалізувати streaming-транскрибацію з мікрофона (терміналу треба дати доступ до мікрофона в macOS) через streaming STT API (наприклад, Deepgram з безкоштовними кредитами або OpenAI Realtime transcription) або через локальний цикл `faster-whisper` по ковзному буферу раз на 1 s. Показувати partial рядок і замінювати його на final. Для 10 фраз записати час від кінця мовлення (за Silero VAD) до появи final тексту й вивести медіану.
  en: Implement streaming transcription from the microphone (allow microphone access for the terminal in macOS) with a streaming STT API (e.g. Deepgram with free credits, or OpenAI Realtime transcription) or with a local `faster-whisper` loop over a sliding buffer every 1 s. Show a partial line and replace it with the final one. For 10 phrases, record the time from the end of speech (by Silero VAD) to the final text and print the median.

### Project

uk: Сервіс транскрибації дзвінків: (1) приймає запис і повертає транскрипт з word timestamps і мітками спікерів у JSON та SRT; (2) відтворюваний eval-скрипт рахує нормалізований WER на 20+ кліпах LibriSpeech `test-clean` і DER на 5+ сегментах AMI (`edinburghcstr/ami`) з еталонним RTTM та виводить таблицю engine | WER | DER | RTF | $ за годину аудіо; (3) файли довші за годину (наприклад, 70 хв склеєного LibriSpeech `test-clean` зі склеєним еталоном) обробляються частинами без втрачених чи продубльованих слів на межах, що перевірено тестом; (4) локальний (`faster-whisper`) або API-рушій з word timestamps обирається конфігом, а RTF і вартість години аудіо логуються. (Платний STT API, < $1; pyannote потребує безплатного HF-токена.)
en: A call transcription service: (1) it accepts a recording and returns a transcript with word timestamps and speaker labels as JSON and SRT; (2) a reproducible eval script computes normalised WER on 20+ LibriSpeech `test-clean` clips and DER on 5+ AMI (`edinburghcstr/ami`) segments with reference RTTM, and prints a table engine | WER | DER | RTF | $ per audio hour; (3) files longer than an hour (for example 70 min of concatenated LibriSpeech `test-clean` with the joined reference) are processed in parts with no lost or duplicated words at the boundaries, checked by a test; (4) a local (`faster-whisper`) or an API engine with word timestamps is chosen by config, and RTF and cost per audio hour are logged. (Paid STT API, < $1; pyannote needs a free HF token.)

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

#### 7

uk: Еталон: «Meeting at 10:30, Dr. Smith», гіпотеза моделі: «meeting at ten thirty doctor smith». Зміст однаковий, але WER високий. Що робити?
en: Reference: "Meeting at 10:30, Dr. Smith", model hypothesis: "meeting at ten thirty doctor smith". The meaning is the same, but WER is high. What should you do?

- [ ] uk: Порахувати CER замість WER, бо він не залежить від написання
  en: Compute CER instead of WER, since it does not depend on spelling
- [x] uk: Застосувати однакову нормалізацію тексту до еталона й гіпотези
  en: Apply the same text normalisation to reference and hypothesis
- [ ] uk: Прибрати з набору кліпи з числами, бо вони псують метрику
  en: Remove clips with numbers from the set, as they spoil the metric
- [ ] uk: Нічого: модель справді помилилася, і WER це правильно показує
  en: Nothing: the model really made errors, and WER shows that correctly

why.uk: WER порівнює рядки слово за словом, тож регістр, пунктуація, числа й скорочення дають «помилки» без зміни змісту. Обидва тексти приводять до однакової форми (наприклад, `EnglishTextNormalizer` з Whisper) і лише тоді рахують WER.
why.en: WER compares strings word by word, so case, punctuation, numbers and abbreviations produce "errors" without any change in meaning. Both texts are brought to one form (for example, Whisper's `EnglishTextNormalizer`) and only then is WER computed.

#### 8

uk: Чому для streaming STT часто беруть CTC- або transducer-моделі (RNN-T), а не encoder-decoder на зразок Whisper?
en: Why do streaming STT systems often use CTC or transducer (RNN-T) models rather than an encoder-decoder like Whisper?

- [ ] uk: Вони не потребують навчальних даних із транскриптами
  en: They need no transcribed training data at all
- [x] uk: Вони видають токени покадрово, щойно надходить аудіо
  en: They emit tokens frame by frame as audio arrives
- [ ] uk: Вони працюють із сирим waveform, тому sample rate неважливий
  en: They work on raw waveform, so the sample rate does not matter
- [ ] uk: Вони завжди точніші за encoder-decoder на будь-якому аудіо
  en: They are always more accurate than encoder-decoder on any audio

why.uk: CTC і transducer мають монотонне вирівнювання аудіо й тексту, тож можуть видавати токени, щойно оброблено нові кадри. Encoder-decoder на зразок Whisper розрахований на ціле 30-секундне вікно, тому для стримінгу його доводиться обгортати повторним декодуванням.
why.en: CTC and transducers align audio and text monotonically, so they can emit tokens as soon as new frames are processed. An encoder-decoder like Whisper is built for a whole 30-second window, so streaming needs a wrapper that re-decodes repeatedly.

#### 9

uk: Whisper транскрибує короткі українські голосові повідомлення, але частина виходить іншою мовою. Що найімовірніше і що зробити?
en: Whisper transcribes short Ukrainian voice messages, but some come out in another language. What is most likely, and what should you do?

- [x] uk: Автовизначення мови хибить на коротких кліпах; задати `language="uk"`
  en: Language auto-detection fails on short clips; set `language="uk"`
- [ ] uk: Модель перекладає все мовою операційної системи; змінити локаль сервера
  en: The model translates into the OS language; change the server locale
- [ ] uk: Sample rate занизький для мови; підняти його до 48 kHz
  en: The sample rate is too low for language; raise it to 48 kHz
- [ ] uk: Це галюцинації на тиші; збільшити beam size у кілька разів
  en: These are hallucinations on silence; raise the beam size several times

why.uk: Whisper визначає мову за початком аудіо, і на коротких або змішаних кліпах часто обирає близьку мову. Якщо мова відома, її задають явно, і декодер не вгадує.
why.en: Whisper detects the language from the start of the audio and on short or mixed clips often picks a related language. When the language is known, set it explicitly so the decoder does not guess.

#### 10

uk: Навіщо WhisperX після транскрибації Whisper запускає окрему wav2vec2-модель?
en: Why does WhisperX run a separate wav2vec2 model after Whisper transcription?

- [ ] uk: Щоб перекласти готовий транскрипт англійською після розпізнавання
  en: To translate the finished transcript into English after recognition
- [ ] uk: Щоб перевірити текст Whisper і виправити в ньому орфографічні помилки
  en: To re-check Whisper's text and fix the spelling errors in it
- [x] uk: Для forced alignment: точні word timestamps для вже відомого тексту
  en: For forced alignment: precise word timestamps for already known text
- [ ] uk: Щоб визначити, хто говорить, і обійтися без окремої моделі pyannote
  en: To find out who is speaking, so a separate pyannote model is not needed

why.uk: Whisper дає надійні timestamps переважно на рівні сегментів. WhisperX вирівнює вже відомий текст по аудіо фонемною моделлю й отримує точні межі слів; diarization він робить окремо через pyannote.
why.en: Whisper gives reliable timestamps mostly at the segment level. WhisperX aligns the already known text to the audio with a phoneme model to get precise word boundaries; it does diarization separately with pyannote.

#### 11

uk: Ви передали у Whisper `initial_prompt="Kubernetes, PostgreSQL, Grafana"`. Що це робить?
en: You pass `initial_prompt="Kubernetes, PostgreSQL, Grafana"` to Whisper. What does it do?

- [ ] uk: Назавжди додає ці слова у словник моделі, як дообучення
  en: Adds these words to the model vocabulary for good, like fine-tuning
- [ ] uk: Гарантує, що ці слова зʼявляться в транскрипті
  en: Guarantees that these words appear in the transcript
- [ ] uk: Змінює акустичну частину моделі, щоб вона краще чула терміни
  en: Changes the acoustic part of the model so it hears the terms better
- [x] uk: Подає їх декодеру як попередній текст і схиляє до такого написання
  en: Feeds them to the decoder as prior text, biasing it to those spellings

why.uk: Prompt лише обумовлює декодер, ніби це кінець попереднього транскрипту: модель частіше обирає такі написання й стиль. Ваги не змінюються, а гарантії немає; задовгий список термінів може спричинити вставки неозвучених слів.
why.en: The prompt only conditions the decoder as if it were the end of the previous transcript, so the model favours those spellings and style. The weights do not change and nothing is guaranteed; an overly long term list can cause insertions of unspoken words.

#### 12

uk: Real-time factor (RTF) — це час обробки, поділений на тривалість аудіо. Модель має RTF 0.1 на вашому GPU. Скільки часу займе година аудіо?
en: The real-time factor (RTF) is processing time divided by audio duration. A model has an RTF of 0.1 on your GPU. How long will an hour of audio take?

- [ ] uk: 10 годин
  en: 10 hours
- [ ] uk: 10 хвилин
  en: 10 minutes
- [ ] uk: 1 хвилину
  en: 1 minute
- [x] uk: 6 хвилин
  en: 6 minutes

why.uk: 60 хвилин аудіо × 0.1 = 6 хвилин обробки. RTF менше за 1 означає швидше за реальний час; 10 годин вийшло б, якби поділити на RTF замість множення.
why.en: 60 minutes of audio × 0.1 = 6 minutes of processing. An RTF below 1 means faster than real time; 10 hours would come from dividing by the RTF instead of multiplying.

#### 13

uk: З чого складається diarization error rate (DER)?
en: What makes up the diarization error rate (DER)?

- [x] uk: Пропущене мовлення, хибні спрацювання й плутанина мовців за тривалістю
  en: Missed speech, false alarms and speaker confusion as a share of speech time
- [ ] uk: Частка неправильно розпізнаних слів, порахована окремо для кожного мовця
  en: The share of misrecognised words, computed separately for each speaker
- [ ] uk: Різниця між справжньою і знайденою кількістю мовців у розмові
  en: The difference between the true and the detected number of speakers in the call
- [ ] uk: Середня похибка word timestamps відносно еталона, виміряна в секундах
  en: The mean error of word timestamps against the reference, measured in seconds

why.uk: DER рахують за часом: тривалість пропущеного мовлення, хибно знайденого мовлення і мовлення, приписаного не тому мовцю, ділять на загальну тривалість мовлення в еталоні. Текст і кількість слів у ньому не беруть участі.
why.en: DER is time-based: the duration of missed speech, falsely detected speech and speech assigned to the wrong speaker, divided by the total speech duration in the reference. The text and its words play no part.

#### 14

uk: Чому година аудіо в streaming STT часто дорожча, ніж у batch-транскрибації?
en: Why does an hour of audio often cost more in streaming STT than in batch transcription?

- [ ] uk: Streaming-моделі завжди значно більші за batch-моделі
  en: Streaming models are always much larger than batch models
- [x] uk: Кожен одночасний потік тримає резерв потужності, і батчити важче
  en: Each live stream reserves capacity and is harder to batch
- [ ] uk: Streaming передає аудіо без стиснення, тому ви платите за трафік
  en: Streaming sends uncompressed audio, so you pay for the traffic
- [ ] uk: Batch-обробка запускає лише encoder і пропускає декодер
  en: Batch processing runs only the encoder and skips the decoder

why.uk: Batch може щільно пакувати багато файлів на GPU і працювати в непікові години, а streaming має відповідати за сотні мілісекунд для кожного живого потоку. Тому для аналітики після дзвінка зазвичай беруть batch, а streaming — лише там, де текст потрібен одразу.
why.en: Batch can pack many files densely onto a GPU and run off-peak, while streaming must answer within hundreds of milliseconds for every live stream. That is why post-call analytics usually uses batch, and streaming is kept for cases that need the text right away.

#### 15

uk: Двогодинний запис ріжуть на рівні шматки по 30 секунд і транскрибують кожен окремо. На стиках губляться й калічаться слова. Що це виправить?
en: A two-hour recording is cut into even 30-second pieces and each is transcribed separately. Words get lost and garbled at the joins. What fixes this?

- [ ] uk: Різати на шматки по 5 секунд, щоб стиків було більше, але коротших
  en: Cut into 5-second pieces so there are more joins, but shorter ones
- [ ] uk: Перетворити запис на 8 kHz, щоб у 30 секунд вміщалося більше мовлення
  en: Convert the recording to 8 kHz so 30 seconds hold more speech
- [x] uk: Різати в паузах за VAD або з перекриттям і прибирати дублікати
  en: Cut at VAD pauses, or with overlap and dedup at the joins
- [ ] uk: Транскрибувати кожен шматок двічі й залишати довший результат
  en: Transcribe each piece twice and keep the longer result

why.uk: Фіксований розріз потрапляє посеред слова, і жоден шматок не має його повністю. Межі в паузах, знайдених VAD, або перекриття з подальшим зведенням дублікатів за timestamps зберігають слова цілими; sample rate не змінює тривалості аудіо.
why.en: A fixed cut lands mid-word, and no piece holds the whole word. Boundaries at VAD-detected pauses, or overlap followed by dedup by timestamps, keep words whole; the sample rate does not change the audio's duration.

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

#### 5

uk: Дві моделі мають однаковий WER 6% на медичних диктовках, але одна інколи пропускає «не» («алергії не виявлено» → «алергії виявлено»). Що це каже про оцінювання?
en: Two models have the same 6% WER on medical dictation, but one sometimes drops "no" ("no allergies found" → "allergies found"). What does this say about the evaluation?

- [ ] uk: Нічого: однаковий WER означає однакову придатність для продукту
  en: Nothing: equal WER means equal fitness for the product
- [ ] uk: Треба перейти на CER, бо він краще ловить короткі слова
  en: Switch to CER, because it catches short words better
- [x] uk: WER зважує всі слова однаково; критичні слова міряти окремо
  en: WER weighs all words equally; track critical words separately
- [ ] uk: Треба порахувати WER без нормалізації, і тоді різниця проявиться
  en: Compute WER without normalisation, and then the gap will show up

why.uk: Для WER пропущене «не» важить стільки ж, скільки пропущений артикль, хоча зміст стає протилежним. Для продукту потрібні додаткові метрики на критичних словах: заперечення, дозування, назви препаратів, числа.
why.en: For WER a dropped "no" weighs the same as a dropped article, even though the meaning flips. A product needs extra metrics on critical words: negations, doses, drug names, numbers.

#### 6

uk: На довгих записах `faster-whisper` інколи «застрягає» і повторює ту саму фразу десятки сегментів поспіль. Який захід найдоречніший?
en: On long recordings `faster-whisper` sometimes gets stuck and repeats the same phrase for dozens of segments in a row. Which measure fits best?

- [x] uk: Вимкнути `condition_on_previous_text`, щоб помилка не переходила далі
  en: Turn off `condition_on_previous_text` so the error does not carry on
- [ ] uk: Збільшити вікно моделі з 30 до 120 секунд, щоб вона бачила більше
  en: Widen the model window from 30 to 120 seconds so it sees more context
- [ ] uk: Перейти з `float16` на `int8`, бо квантизація прибирає повтори
  en: Switch from `float16` to `int8`, since quantisation removes repeats
- [ ] uk: Задати `temperature=0` без fallback, щоб декодування стало стабільнішим
  en: Set `temperature=0` with no fallback so decoding becomes steadier

why.uk: Коли `condition_on_previous_text` увімкнено, текст попереднього вікна стає промптом для наступного, тож зациклення тягнеться далі. Вимкнення розриває цикл ціною трохи гіршої узгодженості між вікнами, а temperature fallback разом із `compression_ratio_threshold` якраз допомагають виходити з повторів; вікно моделі фіксоване й дорівнює 30 секундам.
why.en: With `condition_on_previous_text` on, the previous window's text becomes the prompt for the next one, so the loop keeps going. Turning it off breaks the loop at the cost of slightly weaker consistency across windows, while temperature fallback with `compression_ratio_threshold` is what helps escape repeats; the model window is fixed at 30 seconds.

#### 7

uk: Щоб краще розпізнавати назви препаратів, команда додала в hints 500 назв із максимальним boost. WER на кліпах із цими назвами впав. Що перевірити перед релізом?
en: To recognise drug names better, the team added 500 names to the hints with maximum boost. WER on clips with these names dropped. What must you check before release?

- [x] uk: Чи не вставляє модель назви, яких не казали: кліпи без цих термінів
  en: Whether the model inserts names nobody said: clips without the terms
- [ ] uk: Нічого: падіння WER на цільових кліпах доводить, що зміна безпечна
  en: Nothing: the WER drop on target clips proves the change is safe
- [ ] uk: Чи не зросла вартість, бо кожен hint тарифікується як секунда аудіо
  en: Whether cost went up, since every hint is billed as a second of audio
- [ ] uk: Чи підтримує модель 8 kHz, бо hints працюють лише з аудіо 16 kHz
  en: Whether the model supports 8 kHz, as hints only work with 16 kHz audio

why.uk: Сильний boost зсуває декодер до термінів, і на схожих за звучанням словах модель починає вставляти назви, яких не казали. Без контрольного набору без цих термінів покращення на цільових кліпах приховує регресію на решті трафіку.
why.en: A strong boost pulls the decoder toward the terms, and on similar-sounding words the model starts inserting names nobody said. Without a control set lacking these terms, the gain on target clips hides a regression on the rest of the traffic.

#### 8

uk: Команда хоче live-субтитри на self-hosted Whisper large: кожні 500 ms наново декодувати весь накопичений буфер фрази. Яка головна проблема?
en: The team wants live captions on self-hosted Whisper large: every 500 ms re-decode the whole accumulated phrase buffer. What is the main problem?

- [ ] uk: Whisper повертає текст лише після 30 секунд аудіо, тож затримка завжди 30 секунд
  en: Whisper returns text only after 30 s of audio, so latency is always 30 s
- [ ] uk: Whisper не підтримує українську мову в режимі реального часу
  en: Whisper does not support the Ukrainian language in real time
- [ ] uk: GPU не може обробляти більше ніж один запит одночасно
  en: A GPU cannot process more than one request at the same time
- [x] uk: Обчислення ростуть разом із буфером, а partial постійно «стрибає»
  en: Compute grows with the buffer, and partials keep jumping

why.uk: Кожне повторне декодування обробляє весь буфер, тож вартість на потік швидко росте, а текст змінюється між проходами. Короткі вікна з фіксацією стабільного префікса або нативно streaming-модель (CTC, transducer) роблять живі субтитри дешевшими й стабільнішими; короткий вхід Whisper просто доповнює тишею до 30 секунд.
why.en: Every re-decode processes the whole buffer, so cost per stream grows fast and the text changes between passes. Short windows that commit a stable prefix, or a natively streaming model (CTC, transducer), make live captions cheaper and steadier; Whisper simply pads short input with silence to 30 seconds.

#### 9

uk: Дзвінки записано в mono, і в кожному завжди два учасники, але pyannote часто знаходить 3–4 мовців. Що зробити насамперед?
en: Calls are recorded in mono and always have two participants, yet pyannote often finds 3–4 speakers. What should you do first?

- [ ] uk: Обʼєднати всіх зайвих мовців із тим, хто говорить найдовше
  en: Merge all the extra speakers into the one who talks the longest
- [x] uk: Передати `num_speakers=2` у pipeline, бо кількість відома
  en: Pass `num_speakers=2` to the pipeline, since the count is known
- [ ] uk: Перейти на 8 kHz, щоб зменшити кількість голосів у записі
  en: Switch to 8 kHz to reduce the number of voices in the recording
- [ ] uk: Відмовитися від diarization і розставити мовців через LLM
  en: Drop diarization and let an LLM assign the speakers by text

why.uk: Без обмеження кластеризація може розщепити одного мовця на кількох через зміну тону чи шум. Pipeline pyannote приймає `num_speakers` або `min_speakers`/`max_speakers`, а коли є запис по каналах, ще надійніше розділити мовців за каналами.
why.en: Without a constraint, clustering can split one speaker into several because of tone changes or noise. The pyannote pipeline accepts `num_speakers` or `min_speakers`/`max_speakers`, and when per-channel recordings exist, splitting speakers by channel is even more reliable.

#### 10

uk: На 20 кліпах нова модель має WER 9.5% проти 10.0% у старої. Менеджер хоче оголосити покращення. Що правильно?
en: On 20 clips the new model has 9.5% WER against 10.0% for the old one. The manager wants to announce an improvement. What is right?

- [ ] uk: Покращення доведено, бо будь-яке зниження WER статистично значуще
  en: The gain is proven, since any drop in WER is statistically significant
- [ ] uk: Перерахувати WER ще кілька разів на тих самих кліпах і взяти середнє
  en: Recompute WER a few more times on the same clips and take the mean
- [ ] uk: Перейти на CER, бо на малих наборах він значно точніший за WER
  en: Switch to CER, because on small sets it is much more precise than WER
- [x] uk: 20 кліпів замало: розширити набір і порахувати bootstrap-інтервал
  en: 20 clips are too few: grow the set and use a bootstrap interval

why.uk: Різниця 0.5 п. п. на 20 кліпах легко виникає випадково, бо кілька складних кліпів визначають результат. Bootstrap по кліпах або парний тест показує, чи різниця стійка; повторний підрахунок на тих самих даних дає той самий детермінований результат.
why.en: A 0.5 pp gap on 20 clips easily arises by chance, as a few hard clips drive the result. A bootstrap over clips or a paired test shows whether the gap holds; recomputing on the same data gives the same deterministic result.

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

- uk: Синтезувати той самий англійський абзац (~80 слів) через один API TTS (наприклад, OpenAI `gpt-4o-mini-tts`, частки цента, або безкоштовний tier ElevenLabs) і через Kokoro (потрібен `brew install espeak-ng`) чи Piper на CPU. Записати таблицю: рушій | time to first audio | загальний час | тривалість аудіо | RTF (час синтезу / тривалість).
  en: Synthesise the same English paragraph (about 80 words) with one TTS API (e.g. OpenAI `gpt-4o-mini-tts`, a fraction of a cent, or the ElevenLabs free tier) and with Kokoro (needs `brew install espeak-ng`) or Piper on CPU. Record a table: engine | time to first audio | total time | audio duration | RTF (synthesis time / duration).
- uk: Отримувати TTS з API з Task 1 як потік PCM (наприклад, `response_format="pcm"`, 24 kHz int16) і відтворювати шматки через `sounddevice` одразу після надходження. Порівняти з варіантом, де клієнт завантажує повний MP3 і лише тоді відтворює. Для 5 абзаців записати таблицю: абзац | час до першого звуку (stream) | час до першого звуку (MP3).
  en: Receive TTS from the Task 1 API as a PCM stream (e.g. `response_format="pcm"`, 24 kHz int16) and play chunks with `sounddevice` as soon as they arrive. Compare with a variant where the client downloads the whole MP3 before playing. For 5 paragraphs, record a table: paragraph | time to first sound (stream) | time to first sound (MP3).
- uk: Написати нормалізатор тексту для TTS вашою мовою: числа, суми з валютою, дати, номери телефонів, скорочення; покрити його 30 unit-тестами.
  en: Write a TTS text normaliser for your language: numbers, amounts with currency, dates, phone numbers, abbreviations; cover it with 30 unit tests.
- uk: Через SSML у провайдера з повною підтримкою SSML (Azure AI Speech, безкоштовний tier F0, або Google Cloud TTS) додати `<break time="1s"/>`, прочитати номер телефону по цифрах (`<say-as interpret-as="telephone">` або `characters`) і задати вимову назви бренду через `<phoneme>`. ElevenLabs не підтримує `<say-as>`, а `<phoneme>` там працює лише на Flash v2/Turbo v2. Зберегти пари аудіо "простий текст / SSML" і записати таблицю: прийом | простий текст звучить правильно (так/ні) | SSML звучить правильно (так/ні).
  en: Using SSML with a provider that fully supports it (Azure AI Speech free F0 tier, or Google Cloud TTS), add `<break time="1s"/>`, read a phone number digit by digit (`<say-as interpret-as="telephone">` or `characters`) and set a brand name's pronunciation with `<phoneme>`. ElevenLabs has no `<say-as>`, and its `<phoneme>` works only on Flash v2/Turbo v2. Save "plain text / SSML" audio pairs and record a table: technique | plain text correct (yes/no) | SSML correct (yes/no).
- uk: Стрімити відповідь LLM (будь-яке API зі streaming, наприклад `gpt-4o-mini`; потрібен API-ключ, центи на завдання), різати її на речення і відправляти в TTS з Task 1 перше речення, щойно воно завершилося. Для 5 запитів записати таблицю: запит | time to first audio (по реченнях) | time to first audio (уся відповідь) | виграш, ms.
  en: Stream an LLM reply (any streaming API, e.g. `gpt-4o-mini`; needs an API key, cents for the task), split it into sentences and send the first sentence to the Task 1 TTS as soon as it is complete. For 5 prompts, record a table: prompt | time to first audio (per sentence) | time to first audio (whole reply) | gain, ms.
- uk: (Опційно) Клонувати лише власний голос у провайдера з перевіркою згоди (наприклад, ElevenLabs Professional Voice Cloning із voice verification, план Creator, ~$22/міс., можна скасувати після завдання). Зберігати запис згоди разом із voice ID у JSON (voice ID, дата, файл згоди, власник). Написати документ на 1 сторінку з трьома розділами: хто може створювати голоси, як повідомляти слухачів, як видалити голос на вимогу; виконати видалення через API.
  en: (Optional) Clone only your own voice with a provider that verifies consent (e.g. ElevenLabs Professional Voice Cloning with voice verification, Creator plan, about $22/month, cancel after the task). Store the consent recording with the voice ID in a JSON record (voice ID, date, consent file, owner). Write a one-page document with three sections: who may create voices, how listeners are informed, how a voice is deleted on request; then perform the deletion through the API.

### Project

uk: Сервіс озвучення відповідей: (1) HTTP endpoint стримить аудіо (PCM або Opus), а time to first audio логуються, і p50/p95 за 20+ запитами видно в метриках; (2) нормалізація тексту (task 3) і словник вимови 10+ доменних термінів покриті тестами, зокрема STT round-trip: 20 тестових відповідей із цими термінами, озвучені й розпізнані назад STT (API провайдера або локальний `faster-whisper` `small`), мають WER ≤ 0.1, і кожен термін розпізнано правильно; (3) API-провайдер і локальна модель (Kokoro або Piper) перемикаються конфігом, при помилці провайдера спрацьовує fallback; (4) повторювані фрази кешуються за ключем «текст + голос + налаштування», а hit rate видно в метриках. (Платні TTS/STT API, < $0.5.)
en: A reply narration service: (1) an HTTP endpoint streams audio (PCM or Opus), and time to first audio is logged, with p50/p95 over 20+ requests visible in metrics; (2) text normalisation (task 3) and a pronunciation dictionary of 10+ domain terms are covered by tests, including an STT round-trip: 20 test replies containing those terms, synthesised and transcribed back by STT (a provider API or local `faster-whisper` `small`), have WER ≤ 0.1 and every term recognised correctly; (3) an API provider and a local model (Kokoro or Piper) are switched by config, with a fallback on provider errors; (4) repeated phrases are cached by a "text + voice + settings" key, and the hit rate is visible in metrics. (Paid TTS/STT APIs, < $0.5.)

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

#### 7

uk: У класичному нейронному TTS-пайплайні акустична модель видає mel-спектрограму. Що робить vocoder?
en: In a classic neural TTS pipeline the acoustic model outputs a mel spectrogram. What does the vocoder do?

- [x] uk: Перетворює спектрограму на звуковий сигнал (waveform)
  en: Turns the spectrogram into an audio waveform
- [ ] uk: Перетворює текст на фонеми перед акустичною моделлю
  en: Converts text into phonemes before the acoustic model
- [ ] uk: Стискає готове аудіо в MP3 чи Opus для передачі мережею
  en: Compresses the finished audio into MP3 or Opus for the network
- [ ] uk: Обирає тембр голосу за ID диктора з каталогу
  en: Picks the voice timbre from a speaker ID in the catalogue

why.uk: Класичний ланцюжок: нормалізація тексту → фонеми (G2P) → акустична модель (mel) → vocoder (наприклад, HiFi-GAN) → waveform. Текст у фонеми перетворює front-end, а стиснення в MP3 чи Opus — окремий крок кодування.
why.en: The classic chain is text normalisation → phonemes (G2P) → acoustic model (mel) → vocoder (for example, HiFi-GAN) → waveform. The front-end turns text into phonemes, and compressing to MP3 or Opus is a separate encoding step.

#### 8

uk: Багато сучасних TTS-моделей побудовані як мовна модель над нейронним аудіокодеком і генерують мовлення авторегресійно. Що саме передбачає така модель?
en: Many modern TTS models are built as a language model over a neural audio codec and generate speech autoregressively. What exactly does such a model predict?

- [ ] uk: Значення семплів PCM одне за одним, з частотою 24 kHz
  en: PCM sample values one by one, at a rate of 24 kHz
- [ ] uk: Текстові токени, які потім озвучує rule-based синтезатор
  en: Text tokens that a rule-based synthesiser then voices
- [x] uk: Дискретні токени кодека, які декодер перетворює на звук
  en: Discrete codec tokens that a decoder turns into sound
- [ ] uk: Готові кадри MP3, які клієнт відтворює без жодного декодування
  en: Ready MP3 frames that the client plays without any decoding

why.uk: Нейронний кодек стискає аудіо в короткі послідовності дискретних токенів, тож модель передбачає їх так само, як LLM передбачає текстові токени, а декодер кодека відновлює waveform. Передбачати сирі семпли означало б послідовність у десятки чи сотні разів довшу.
why.en: A neural codec compresses audio into short sequences of discrete tokens, so the model predicts them the way an LLM predicts text tokens, and the codec decoder reconstructs the waveform. Predicting raw samples would mean a sequence tens to hundreds of times longer.

#### 9

uk: У тексті стоїть «W3C», а синтез має вимовити «World Wide Web Consortium», хоча сам текст лишається зі скороченням. Який елемент SSML підставляє фразу для вимови?
en: The text contains "W3C", and synthesis must say "World Wide Web Consortium" while the text itself keeps the abbreviation. Which SSML element substitutes a phrase for pronunciation?

- [ ] `<say-as>`
- [ ] `<phoneme>`
- [ ] `<emphasis>`
- [x] `<sub>`

why.uk: `<sub alias="World Wide Web Consortium">W3C</sub>` вимовляє значення `alias` замість вмісту. `<say-as>` підказує, як інтерпретувати вміст (наприклад, по літерах), `<phoneme>` задає вимову того самого слова фонетичним записом, а `<emphasis>` — наголос.
why.en: `<sub alias="World Wide Web Consortium">W3C</sub>` speaks the `alias` value instead of the content. `<say-as>` hints how to interpret the content (for example, letter by letter), `<phoneme>` sets the pronunciation of the same word via a phonetic transcription, and `<emphasis>` sets stress.

#### 10

uk: Слухачі кажуть, що голос чіткий, але монотонний: питання звучать як твердження, а всі слова наголошено однаково. Яку властивість мовлення вони описують?
en: Listeners say the voice is clear but monotone: questions sound like statements and every word gets the same stress. Which property of speech are they describing?

- [ ] uk: Sample rate і частотний діапазон синтезованого голосу
  en: The sample rate and frequency range of the synthetic voice
- [x] uk: Просодію: інтонацію, ритм, наголос і темп мовлення
  en: Prosody: the intonation, rhythm, stress and pace of speech
- [ ] uk: Тембр, тобто впізнаване забарвлення голосу диктора
  en: Timbre, the recognisable colour of the speaker's voice
- [ ] uk: Розбірливість окремих звуків і слів у реченні
  en: Intelligibility of individual sounds and words in a sentence

why.uk: Просодія — це мелодика й ритм мовлення, і саме вона найбільше впливає на природність. Тембр визначає, хто говорить, а розбірливість слухачі вже оцінили як добру; на просодію впливають пунктуація, контекст і теги на кшталт `<prosody>` чи `<emphasis>`.
why.en: Prosody is the melody and rhythm of speech, and it affects naturalness most. Timbre defines who is speaking, and listeners already rated intelligibility as good; prosody is shaped by punctuation, context and tags such as `<prosody>` or `<emphasis>`.

#### 11

uk: У звіті про нову TTS-модель наведено MOS 4,3. Що вимірює ця метрика?
en: A report on a new TTS model gives a MOS of 4.3. What does this metric measure?

- [ ] uk: Частку слів, які STT правильно розпізнав у синтезованому аудіо
  en: The share of words STT recognised correctly in synthesised audio
- [ ] uk: Відношення часу синтезу до тривалості отриманого аудіо
  en: The ratio of synthesis time to the duration of the resulting audio
- [ ] uk: Відношення сигнал/шум у синтезованому аудіо в децибелах
  en: The signal-to-noise ratio of the synthesised audio in decibels
- [x] uk: Середню оцінку слухачів за шкалою 1–5 для якості звучання
  en: Listeners' average rating of audio quality on a 1–5 scale

why.uk: MOS (Mean Opinion Score) — субʼєктивна оцінка людей, тож її можна порівнювати лише в межах одного тесту з тими самими текстами й слухачами. Частка розпізнаних слів — це STT round-trip, а відношення часу синтезу до тривалості аудіо — RTF.
why.en: MOS (Mean Opinion Score) is a subjective human rating, so it is comparable only within one test with the same texts and listeners. The share of recognised words is an STT round-trip, and the ratio of synthesis time to audio duration is RTF.

#### 12

uk: Ви синтезуєте тестові речення, розпізнаєте їх через STT і рахуєте WER відносно вихідного тексту. Що перевіряє такий STT round-trip?
en: You synthesise test sentences, transcribe them with STT and compute WER against the source text. What does such an STT round-trip check?

- [ ] uk: Наскільки природно й приємно звучить голос для слухачів
  en: How natural and pleasant the voice sounds to listeners
- [ ] uk: Чи збігається тембр клонованого голосу з оригіналом
  en: Whether a cloned voice's timbre matches the original
- [x] uk: Розбірливість: чи впізнавані слова, числа й терміни
  en: Intelligibility: are words, numbers and terms recognisable
- [ ] uk: Time to first audio і стабільність streaming-синтезу
  en: Time to first audio and the stability of streaming synthesis

why.uk: Round-trip ловить пропущені чи спотворені слова й неправильно прочитані числа. Природності він не вимірює: монотонне мовлення може мати нульовий WER, тому для неї потрібні тести зі слухачами.
why.en: A round-trip catches skipped or garbled words and wrongly read numbers. It does not measure naturalness: monotone speech can have zero WER, so naturalness needs listening tests.

#### 13

uk: Відповідь LLM для голосового асистента містить `**жирний**` текст, маркований список і посилання `https://...`. Що станеться під час синтезу і що з цим робити?
en: An LLM reply for a voice assistant contains `**bold**` text, a bulleted list and a `https://...` link. What happens during synthesis and what should you do?

- [ ] uk: TTS сам прибере всю розмітку, тож нічого робити взагалі не треба
  en: TTS strips all markup by itself, so there is nothing to do at all
- [ ] uk: Markdown перетвориться на SSML і лише змінить інтонацію
  en: Markdown turns into SSML and only changes the intonation
- [ ] uk: Синтез впаде, бо TTS API відхиляють будь-які спецсимволи
  en: Synthesis fails, because TTS APIs reject any special characters
- [x] uk: Розмітку прочитають уголос: просити розмовний стиль, чистити текст
  en: It is read aloud: prompt for spoken style and clean the text

why.uk: Текст для екрана не підходить для слуху: зірочки, маркери списку й довгі URL читаються буквально або незграбно. У prompt варто просити короткі речення без розмітки, а перед TTS прибирати залишки фільтром.
why.en: Text written for a screen does not suit the ear: asterisks, list markers and long URLs are read literally or awkwardly. Ask in the prompt for short sentences without markup, and strip leftovers with a filter before TTS.

#### 14

uk: Синтез читає «SQL» і «FBI» як одне слово, а потрібно по літерах. Яке рішення типове для рушіїв із підтримкою SSML?
en: Synthesis reads "SQL" and "FBI" as single words, but they should be spelled out. Which fix is typical for engines that support SSML?

- [ ] uk: Записати скорочення малими літерами, щоб модель його не впізнала
  en: Write the abbreviation in lower case so the model does not recognise it
- [x] `<say-as interpret-as="characters">`
- [ ] `<prosody rate="x-slow">`
- [ ] `<emphasis level="strong">`

why.uk: `<say-as interpret-as="characters">` просить читати вміст по символах; конкретні значення `interpret-as` залежать від рушія, але `characters` підтримують основні SSML-рушії. Не всі TTS API приймають SSML, тоді те саме робить нормалізатор, наприклад заміною на «es-kju-el».
why.en: `<say-as interpret-as="characters">` asks to read the content character by character; the exact `interpret-as` values depend on the engine, but the major SSML engines support `characters`. Not every TTS API accepts SSML; then the normaliser does the same, for example by rewriting it as "ess cue ell".

#### 15

uk: Той самий текст, синтезований двічі тією самою моделлю й голосом, звучить трохи по-різному: інша інтонація, інші паузи. Чому так буває?
en: The same text, synthesised twice with the same model and voice, sounds slightly different: other intonation, other pauses. Why does this happen?

- [ ] uk: Провайдер щоразу випадково підставляє інший голос із каталогу
  en: The provider randomly substitutes another voice from the catalogue
- [x] uk: Багато нейронних моделей семплюють вихід, тож він недетермінований
  en: Many neural models sample their output, so it is not deterministic
- [ ] uk: Швидкість мережі змінює темп, з яким відтворюється аудіо
  en: Network speed changes the pace at which the audio is played
- [ ] uk: CDN провайдера кешує й повертає старі версії аудіофайлів
  en: The provider's CDN caches and returns old versions of audio files

why.uk: Авторегресійні моделі, як і LLM, семплюють токени, тож кожен запуск дає трохи інше прочитання. Фрази, що мають звучати однаково (наприклад, у IVR), краще синтезувати один раз і кешувати, а тести будувати на метриках, а не на побайтовому порівнянні.
why.en: Autoregressive models, like LLMs, sample tokens, so each run gives a slightly different reading. Phrases that must sound the same (for example, in an IVR) are better synthesised once and cached, and tests should rely on metrics rather than byte-for-byte comparison.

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

#### 5

uk: Після переходу на авторегресійну codec-based TTS-модель у довгих абзацах зрідка пропадають чи повторюються слова, а в кінці трапляється невиразне бурмотіння. Що робити в production?
en: After moving to an autoregressive codec-based TTS model, long paragraphs occasionally lose or repeat words and sometimes end in unintelligible babble. What do you do in production?

- [ ] uk: Повернутися з PCM на MP3, бо такі артефакти дає формат виводу
  en: Go back from PCM to MP3, because the output format causes such artefacts
- [x] uk: Синтезувати помірними шматками й перевіряти STT round-trip з повтором
  en: Synthesise moderate chunks and verify them via STT round-trip with retry
- [ ] uk: Подавати весь документ одним запитом, щоб модель бачила повний контекст
  en: Send the whole document in one request so the model sees the full context
- [ ] uk: Підвищити sample rate, щоб модель мала більше кадрів на кожне слово з тексту
  en: Raise the sample rate so the model has more frames for each word of the text

why.uk: На довгих входах авторегресійна модель може втратити вирівнювання з текстом, подібно до галюцинацій LLM. Коротші шматки зменшують ризик, а автоматична перевірка round-trip ловить збої, і повторний синтез через семплювання зазвичай дає інший результат; для realtime повтор додає latency, тож там збої краще логувати й аналізувати.
why.en: On long inputs an autoregressive model can lose alignment with the text, much like LLM hallucinations. Shorter chunks reduce the risk, an automatic round-trip check catches failures, and resynthesis usually gives a different result thanks to sampling; in realtime a retry adds latency, so there failures are better logged and analysed.

#### 6

uk: Ви озвучуєте відповідь LLM реченнями, кожне окремим HTTP-запитом. Між реченнями чути стрибки гучності й інтонації, і кожне звучить як початок нової розмови. Що найкраще це виправить, не погіршивши time to first audio?
en: You voice an LLM reply sentence by sentence, each in a separate HTTP request. Loudness and intonation jump between sentences, and each sounds like the start of a new conversation. What fixes this best without hurting time to first audio?

- [ ] uk: Чекати на повну відповідь LLM і синтезувати її одним запитом
  en: Wait for the full LLM reply and synthesise it in one request
- [ ] uk: Нормалізувати гучність кожного шматка, а інтонацію лишити такою, як є
  en: Normalise each chunk's loudness and leave the intonation exactly as it is
- [ ] uk: Різати відповідь на шматки фіксованої довжини замість речень
  en: Cut the reply into fixed-length pieces instead of sentences
- [x] uk: Streaming-сесія з контекстом між шматками чи сусідній текст у запиті
  en: A streaming session with context across chunks, or passing nearby text

why.uk: Незалежний запит не знає, що прозвучало до нього, тож модель синтезує кожне речення як початок. Streaming-сесія з контекстом (наприклад, WebSocket з input streaming) або параметри з попереднім і наступним текстом, які пропонують деякі провайдери, зберігають безперервну просодію; нормалізація гучності виправляє лише гучність.
why.en: An independent request does not know what was said before it, so the model synthesises each sentence as a beginning. A streaming session with context (for example, a WebSocket with input streaming) or the previous/next text parameters some providers offer keep prosody continuous; loudness normalisation fixes only loudness.

#### 7

uk: Основний TTS-провайдер іноді повертає помилку посеред довгої відповіді, і сервіс перемикається на локальну модель з іншим голосом. Як правильно організувати fallback?
en: The main TTS provider sometimes fails in the middle of a long reply, and the service switches to a local model with a different voice. How should the fallback work?

- [ ] uk: Перемикатися посеред речення, щойно прийшла помилка, щоб не було паузи
  en: Switch mid-sentence as soon as the error arrives, so there is no pause
- [x] uk: Перемикатися на межі речення й лишатися на fallback-голосі до кінця сесії
  en: Switch at a sentence boundary and keep the fallback voice for the session
- [ ] uk: Не робити fallback, бо тиша для користувача краща, ніж інший голос
  en: Skip the fallback, because silence is better for the user than another voice
- [ ] uk: Чергувати провайдерів на кожному реченні, щоб розподілити навантаження
  en: Alternate providers on every sentence to spread the load between them

why.uk: Зміна голосу посеред речення звучить як збій, а перемикання туди й назад — як дві різні людини. Невдале речення варто синтезувати fallback-голосом від початку, а повернення до основного провайдера відкласти до нової сесії; довга тиша ламає діалог сильніше, ніж зміна голосу.
why.en: A voice change mid-sentence sounds like a glitch, and switching back and forth sounds like two different people. Resynthesise the failed sentence from its start with the fallback voice and defer the return to the main provider until a new session; long silence breaks the dialogue more than a voice change does.

#### 8

uk: Треба обрати між двома TTS-провайдерами для україномовного продукту. Обидва публікують високий MOS. Як порівняти їх чесно?
en: You must choose between two TTS providers for a Ukrainian-language product. Both publish a high MOS. How do you compare them fairly?

- [ ] uk: Порівняти опубліковані MOS: вища цифра означає кращу якість
  en: Compare the published MOS: the higher figure means better quality
- [x] uk: Сліпий попарний тест на ваших текстах із багатьма слухачами плюс round-trip
  en: A blind pairwise test on your texts with many listeners, plus a round-trip
- [ ] uk: Порахувати лише WER round-trip: нижчий WER означає природніший голос
  en: Compute only the round-trip WER: lower WER means a more natural voice
- [ ] uk: Інженер команди слухає по кілька демо на сайтах обох провайдерів і обирає кращий
  en: A team engineer listens to a few demos on both providers' sites and picks the best

why.uk: MOS із різних досліджень непорівнянні: інші слухачі, тексти й мови. Сліпе попарне порівняння тих самих речень надійніше виявляє різницю, доменні тексти з числами й іменами показують проблеми нормалізації, а round-trip додає розбірливість; демо провайдерів завжди відібрані.
why.en: MOS figures from different studies are not comparable: other listeners, texts and languages. A blind pairwise comparison of the same sentences detects differences more reliably, domain texts with numbers and names expose normalisation issues, and the round-trip adds intelligibility; provider demos are always cherry-picked.

#### 9

uk: Голосовий асистент банку українською читає суми й дати: «1 250,50 грн», «до 3 березня». Вбудована нормалізація провайдера часто помиляється з відмінками числівників. Яке рішення надійніше?
en: A bank's Ukrainian voice assistant reads amounts and dates: "1 250,50 грн", "до 3 березня". The provider's built-in normalisation often gets the numeral case endings wrong. Which fix is more reliable?

- [ ] uk: Покладатися на нормалізацію провайдера, бо вона однаково працює для всіх мов
  en: Rely on the provider's normalisation, because it works equally for all languages
- [ ] uk: Прибрати числа з голосових відповідей і казати «сума на вашому рахунку»
  en: Remove numbers from voice replies and say "the amount in your account"
- [ ] uk: Обгорнути кожне число в `<phoneme>` з IPA-записом усіх можливих цифр
  en: Wrap every number in `<phoneme>` with an IPA transcription of the digits
- [x] uk: Власний нормалізатор сум, дат і телефонів із тестами, текст для екрана окремо
  en: Own tested normaliser for amounts, dates and phones; screen text kept apart

why.uk: Українські числівники змінюються за відмінками й родами («до третього березня», «пʼятдесят копійок»), і загальні нормалізатори тут часто помиляються. Детермінований нормалізатор для структурованих сутностей дає передбачуваний результат, який можна покрити тестами; `<phoneme>` для кожного числа неможливо підтримувати, і не всі API приймають SSML.
why.en: Ukrainian numerals change by case and gender ("до третього березня", "пʼятдесят копійок"), and generic normalisers often get them wrong. A deterministic normaliser for structured entities gives predictable output that tests can cover; `<phoneme>` for every number is unmaintainable, and not every API accepts SSML.

#### 10

uk: Сервіс будує SSML конкатенацією рядків і вставляє імʼя клієнта з CRM. На клієнті «Johnson & Johnson» запит падає, а хтось вписав у поле імені `<break time="10s"/>`. Що виправити?
en: A service builds SSML by string concatenation and inserts the customer name from the CRM. The request fails for "Johnson & Johnson", and someone typed `<break time="10s"/>` into the name field. What do you fix?

- [ ] uk: Видаляти з імен усі неалфавітні символи, зокрема апострофи й дефіси
  en: Strip every non-letter character from names, apostrophes and hyphens included
- [ ] uk: Обгорнути імʼя в `<say-as interpret-as="characters">`, щоб теги не діяли
  en: Wrap the name in `<say-as interpret-as="characters">` so tags have no effect
- [x] uk: Екранувати спецсимволи XML у даних користувача перед вставкою в SSML
  en: Escape XML special characters in user data before inserting it into SSML
- [ ] uk: Перейти на простий текст лише для клієнтів із незвичними іменами
  en: Switch to plain text only for customers with unusual names

why.uk: SSML — це XML: неекрановані `&` і `<` ламають розбір, а розмітка з даних користувача виконується як інʼєкція, як у SQL. Треба екранувати (`&amp;`, `&lt;`) або будувати документ XML-бібліотекою; видалення символів псує справжні імена, а `<say-as>` не допомагає, бо вкладені теги однаково розбираються.
why.en: SSML is XML: unescaped `&` and `<` break parsing, and markup from user data is executed as an injection, like in SQL. Escape it (`&amp;`, `&lt;`) or build the document with an XML library; stripping characters breaks real names, and `<say-as>` does not help because nested tags are still parsed.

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

- uk: Зібрати chained голосового бота (STT → LLM → TTS) на Pipecat (`SmallWebRTCTransport`, без акаунта) або LiveKit Agents (локальний `livekit-server --dev` чи безкоштовний tier LiveKit Cloud), що працює в браузері через WebRTC. Потрібні ключі STT/LLM/TTS (наприклад, Deepgram, OpenAI, Cartesia, менше $1 на завдання). Для кожного ходу логувати таймкоди: кінець мовлення користувача, final STT, перший токен LLM, перший аудіо-фрейм TTS. Вивести таблицю за 5 ходів.
  en: Build a chained voice bot (STT → LLM → TTS) on Pipecat (`SmallWebRTCTransport`, no account) or LiveKit Agents (local `livekit-server --dev` or the LiveKit Cloud free tier) that runs in the browser over WebRTC. It needs STT/LLM/TTS keys (e.g. Deepgram, OpenAI, Cartesia, under $1 for the task). For every turn, log timestamps: end of user speech, final STT, first LLM token, first TTS audio frame. Print a table for 5 turns.
- uk: Зробити того самого бота на OpenAI Realtime API (`gpt-realtime` або `gpt-realtime-mini`; поставити ліміт витрат, кілька доларів на завдання) через WebRTC. Backend видає браузеру ephemeral client secret (`POST /v1/realtime/client_secrets`), а постійний API-ключ ніколи не потрапляє в браузер.
  en: Build the same bot on the OpenAI Realtime API (`gpt-realtime` or `gpt-realtime-mini`; set a spending limit, a few dollars for the task) over WebRTC. The backend gives the browser an ephemeral client secret (`POST /v1/realtime/client_secrets`), and the permanent API key never reaches the browser.
- uk: Написати 10 сценаріїв (репліка користувача + очікувана дія чи факт у відповіді) і прогнати їх через chained- і realtime-версію. Записати таблицю: сценарій | latency chained (кінець мовлення → перший звук) | latency realtime | відповідь коректна chained (так/ні) | realtime (так/ні), і медіани. (Платний API, ~$1–2.)
  en: Write 10 scenarios (a user line plus the expected action or fact in the reply) and run them through the chained and realtime versions. Record a table: scenario | chained latency (end of speech → first audio) | realtime latency | chained reply correct (yes/no) | realtime correct (yes/no), plus the medians. (Paid API, ~$1–2.)
- uk: Реалізувати barge-in для WebSocket-транспорту до OpenAI Realtime API з локальним відтворенням (у навушниках, щоб бот не перебивав сам себе). На `input_audio_buffer.speech_started` зупиняти відтворення і надсилати `conversation.item.truncate` з `audio_end_ms`, що дорівнює кількості відтворених мілісекунд. Перевірити через `conversation.item.retrieve` (або запитом "повтори останнє речення"), що транскрипт відповіді обрізано на місці переривання. (Платний API, ~$1.)
  en: Implement barge-in for a WebSocket transport to the OpenAI Realtime API with local playback (use headphones so the bot does not interrupt itself). On `input_audio_buffer.speech_started`, stop playback and send `conversation.item.truncate` with `audio_end_ms` equal to the milliseconds played. Check with `conversation.item.retrieve` (or by asking "repeat your last sentence") that the reply transcript is cut at the interruption point. (Paid API, ~$1.)
- uk: Синтезувати (`say` або TTS) 10 реплік із паузою 1–1.5 s посеред речення і 10 без пауз. Подати їх у реальному часі через WebSocket у Realtime API з `server_vad`, а потім із `semantic_vad` (або в turn detector LiveKit чи Pipecat). Записати таблицю: режим | хибні завершення ходу (з 10) | медіана затримки відповіді після справжнього кінця репліки. (Платний API, ~$1.)
  en: Synthesise (`say` or TTS) 10 utterances with a 1–1.5 s pause mid-sentence and 10 without pauses. Stream them in real time over WebSocket into the Realtime API with `server_vad`, then with `semantic_vad` (or into the LiveKit or Pipecat turn detector). Record a table: mode | false end-of-turn detections (out of 10) | median reply delay after the real end of the utterance. (Paid API, ~$1.)
- uk: (Опційно) Підключити номер Twilio (trial-акаунт із безкоштовним кредитом; дзвонити можна лише на верифіковані номери) через Media Streams (двонапрямний WebSocket, μ-law 8 kHz) до агента; backend відкрито назовні через `ngrok`. При barge-in надсилати `clear`, після кожного аудіо-шматка надсилати `mark` і логувати отримані `mark`, щоб знати, скільки мс уже прозвучало; передавати це значення в `truncate`.
  en: (Optional) Connect a Twilio number (a trial account with free credit; calls work only with verified numbers) to the agent through Media Streams (bidirectional WebSocket, 8 kHz μ-law), with the backend exposed through `ngrok`. Send `clear` on barge-in, send a `mark` after each audio chunk and log the received `mark` events to know how many ms have been played; pass this value to `truncate`.
- uk: Додати tool call, що триває 2–3 секунди (наприклад, перевірку вільних слотів): агент коротко повідомляє, що перевіряє, лишається перериваним під час виконання, а тиша без звуку вимірюється. (Платний API, кілька центів.)
  en: Add a tool call that takes 2–3 seconds (for example, a free-slot check): the agent briefly says it is checking, stays interruptible while it runs, and the silent gap is measured. (Paid API, a few cents.)

### Project

uk: Голосовий агент для запису на прийом над таблицею bookings у PostgreSQL (Docker), заповненою вільними слотами: (1) працює і в браузері (WebRTC), і по телефону (номер Twilio trial через Media Streams, як у task 6, або SIP) з однією бізнес-логікою; (2) для кожного ходу логується latency від кінця мовлення користувача до першого звуку агента, p50/p95 видно на дашборді (згенерована таблиця), а budget розписано по етапах (STT, перший токен LLM, перший аудіофрейм TTS); (3) при перебиванні відтворення зупиняється, а в історії розмови лишається лише прозвучена частина, що перевірено тестом; (4) 20+ сценаріїв, де репліки користувача синтезовані (`say` або TTS) і проходять через справжній STT, проганяються автоматично, а успіх перевіряється за фінальним станом записів у БД. (Платні STT/LLM/TTS і Realtime API, ~$5–10; Twilio trial credit і безплатний `ngrok`.)
en: A voice agent for booking appointments over a bookings table in PostgreSQL (Docker) seeded with free slots: (1) it works both in the browser (WebRTC) and over the phone (a Twilio trial number through Media Streams as in task 6, or SIP) with one set of business logic; (2) every turn logs the latency from the end of user speech to the agent's first audio, p50/p95 is shown on a dashboard (a generated table), and the budget is broken down by stage (STT, first LLM token, first TTS audio frame); (3) on interruption playback stops and the conversation history keeps only the part that was played, checked by a test; (4) 20+ scenarios, whose user lines are synthesised (`say` or TTS) and go through the real STT, run automatically, and success is checked by the final state of bookings in the DB. (Paid STT/LLM/TTS and Realtime APIs, ~$5–10; Twilio trial credit and free `ngrok`.)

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

#### 7

uk: Чим speech-to-speech модель (наприклад, через OpenAI Realtime API) принципово відрізняється від chained-пайплайна STT → LLM → TTS?
en: How does a speech-to-speech model (for example, via the OpenAI Realtime API) fundamentally differ from a chained STT → LLM → TTS pipeline?

- [ ] uk: Вона спершу транскрибує мову, а відповідь синтезує окремим TTS-сервісом
  en: It first transcribes speech and voices the reply with a separate TTS service
- [x] uk: Одна модель приймає аудіо й одразу генерує аудіо, чуючи інтонацію й тон
  en: One model takes audio in and generates audio out, hearing intonation and tone
- [ ] uk: Вона працює лише з текстом, а аудіо конвертує браузер користувача
  en: It works only with text, and the user's browser converts the audio
- [ ] uk: Вона не підтримує tool calls, тому годиться лише для балачок
  en: It does not support tool calls, so it suits only small talk

why.uk: Speech-to-speech прибирає окремі кроки STT і TTS, що зменшує latency, і зберігає паралінгвістику (емоцію, вагання), яка губиться в транскрипті. Realtime API підтримують function calling, а транскрипт вхідного аудіо, якщо ввімкнений, генерується окремо й не є тим, на чому міркує модель.
why.en: Speech-to-speech removes the separate STT and TTS steps, which lowers latency, and keeps paralinguistic cues (emotion, hesitation) that a transcript loses. Realtime APIs support function calling, and the input audio transcript, when enabled, is produced separately and is not what the model reasons over.

#### 8

uk: Яку затримку варто вимірювати як головну метрику швидкості голосового агента?
en: Which delay should be measured as the main speed metric of a voice agent?

- [ ] uk: Час LLM від запиту до останнього згенерованого токена
  en: The LLM's time from request to the last generated token
- [ ] uk: Від початку мовлення користувача до кінця відповіді агента
  en: From the start of user speech to the end of the agent's reply
- [ ] uk: Сумарний час обробки STT за всю розмову з користувачем
  en: The total STT processing time over the whole conversation
- [x] uk: Від кінця мовлення користувача до першого звуку агента
  en: From the end of user speech to the agent's first audio

why.uk: Саме цю паузу відчуває людина. Вона включає turn detection, фіналізацію STT, time to first token LLM, time to first audio TTS, мережу й буфер відтворення, тож вимірювання окремих компонентів не покаже очікування кінця ходу чи транспорт.
why.en: This is the pause a person actually feels. It includes turn detection, STT finalisation, LLM time to first token, TTS time to first audio, the network and the playout buffer, so measuring components alone misses the end-of-turn wait and transport.

#### 9

uk: Chained-агент працює послідовно: чекає повний транскрипт, потім повну відповідь LLM, потім повний синтез. Яка зміна зменшить затримку найбільше?
en: A chained agent works sequentially: it waits for the full transcript, then the full LLM reply, then the full synthesis. Which change reduces latency the most?

- [ ] uk: Замінити LLM на більшу модель, бо вона краще розуміє запит
  en: Replace the LLM with a larger model, as it understands requests better
- [x] uk: Стримити етапи: streaming STT, токени LLM і TTS з першого речення
  en: Stream stages: streaming STT, LLM tokens, TTS from the first sentence
- [ ] uk: Збільшити розмір аудіокадрів, щоб надсилати менше повідомлень мережею
  en: Use larger audio frames so fewer messages go over the network
- [ ] uk: Синтезувати відповідь у вищій якості, з частотою 48 kHz
  en: Synthesise the reply at higher quality, with a 48 kHz sample rate

why.uk: Коли етапи перекриваються, транскрипт готовий майже одразу після кінця мовлення, LLM стримить токени, а TTS озвучує перше речення, поки решта ще генерується. Більша модель зазвичай повільніша, а більші кадри й вищий sample rate затримку не зменшують.
why.en: When stages overlap, the transcript is ready almost right after speech ends, the LLM streams tokens, and TTS voices the first sentence while the rest is still being generated. A larger model is usually slower, and larger frames or a higher sample rate do not reduce latency.

#### 10

uk: Користувач каже «Я хочу записатися на…» і замовкає на 700 мс, згадуючи дату. Silence-based VAD із порогом 500 мс уже завершив хід. Як поведеться semantic turn detector?
en: A user says "I'd like to book for..." and goes quiet for 700 ms while recalling the date. A silence-based VAD with a 500 ms threshold has already ended the turn. How does a semantic turn detector behave?

- [ ] uk: Завершить хід ще раніше, бо реагує на гучність, а не на тишу
  en: It ends the turn even sooner, as it reacts to loudness, not silence
- [ ] uk: Перебʼє користувача підказкою з кількома можливими датами
  en: It interrupts the user with a hint listing a few possible dates
- [x] uk: Почекає довше, бо фраза за змістом ще незавершена
  en: It waits longer, because the phrase is unfinished in meaning
- [ ] uk: Вимкне VAD до кінця розмови, щоб більше не помилятися
  en: It turns VAD off for the rest of the call to avoid more errors

why.uk: Semantic turn detection оцінює моделлю, чи звучить сказане завершено, і підлаштовує очікування: коротке після завершеної фрази, довше після обірваної. VAD при цьому й далі визначає, чи є мовлення.
why.en: Semantic turn detection uses a model to judge whether what was said sounds complete and adapts the wait: short after a finished phrase, longer after a cut-off one. VAD still detects whether speech is present.

#### 11

uk: Агент сказав «Ваш запис у понеділок», і користувач перебив. Непрозвучений залишок «о 15:00 у філії на Подолі» лишився в історії розмови. Що піде не так?
en: The agent said "Your appointment is on Monday", and the user interrupted. The unplayed rest, "at 15:00 at the Podil branch", stayed in the conversation history. What goes wrong?

- [ ] uk: Нічого, бо модель не бачить своїх попередніх відповідей
  en: Nothing, because the model does not see its earlier replies
- [x] uk: Модель вважатиме, що користувач почув час і адресу
  en: The model assumes the user heard the time and address
- [ ] uk: Наступна відповідь агента прозвучить іншим голосом
  en: The agent's next reply will sound in a different voice
- [ ] uk: Сесія впаде з помилкою через неузгоджену історію
  en: The session fails with an error due to inconsistent history

why.uk: Історія має відповідати тому, що людина справді почула. Інакше модель спиратиметься на факти, яких користувач не чув («як я казав, о 15:00»), і може їх не повторити, тому історію обрізають до відтворених мілісекунд.
why.en: The history must match what the person actually heard. Otherwise the model relies on facts the user never heard ("as I said, at 15:00") and may not repeat them, which is why history is truncated to the milliseconds played.

#### 12

uk: Яку роль відіграє SIP, коли голосового агента підключають до телефонії?
en: What role does SIP play when a voice agent is connected to telephony?

- [ ] uk: Кодує голос у μ-law для передачі телефонною мережею
  en: It encodes voice into μ-law for the telephone network
- [ ] uk: Розпізнає мовлення абонента на боці оператора звʼязку під час дзвінка
  en: It recognises the caller's speech on the carrier's side of the call
- [ ] uk: Замінює WebRTC у браузері, щоб зменшити затримку
  en: It replaces WebRTC in the browser to reduce latency
- [x] uk: Встановлює й завершує дзвінки, а аудіо йде окремо по RTP
  en: It sets up and ends calls; audio flows separately over RTP

why.uk: SIP — протокол сигналізації: `INVITE`, `BYE`, переведення дзвінка. Медіа передається по RTP з кодеком, узгодженим через SDP (наприклад, G.711), а SIP trunk зʼєднує вашу систему з PSTN.
why.en: SIP is a signalling protocol: `INVITE`, `BYE`, call transfer. Media flows over RTP with a codec negotiated via SDP (for example, G.711), and a SIP trunk connects your system to the PSTN.

#### 13

uk: В OpenAI Realtime API модель викликала функцію, ваш код виконав її і додав результат у розмову як `function_call_output`. Агент мовчить. Чого бракує?
en: In the OpenAI Realtime API the model called a function, your code ran it and added the result to the conversation as `function_call_output`. The agent stays silent. What is missing?

- [ ] uk: Повторно надіслати аудіо користувача, щоб модель почула запит
  en: Resend the user's audio so the model hears the request again
- [ ] uk: Перезапустити сесію, бо tool call назавжди завершує відповідь
  en: Restart the session, because a tool call ends the reply for good
- [x] uk: Надіслати `response.create`, щоб модель відповіла з результатом
  en: Send `response.create` so the model replies using the result
- [ ] uk: Вимкнути VAD, бо він блокує відповіді після виклику функції
  en: Turn off VAD, because it blocks replies after a function call

why.uk: Додавання елемента в розмову саме по собі не запускає відповідь: клієнт явно просить її через `response.create`. Так можна спершу додати результати кількох викликів, а потім отримати одну відповідь.
why.en: Adding an item to the conversation does not trigger a reply by itself: the client explicitly asks for one with `response.create`. This lets you add the results of several calls first and then get a single reply.

#### 14

uk: Телефонний агент має прийняти PIN-код клієнта. Чому краще попросити ввести його з клавіатури (DTMF), а не продиктувати?
en: A phone agent must collect a customer's PIN. Why is it better to ask for keypad entry (DTMF) rather than dictation?

- [x] uk: DTMF розпізнається однозначно, а секрет не звучить уголос
  en: DTMF is read unambiguously, and the secret is never spoken
- [ ] uk: DTMF завжди наскрізно зашифрований, на відміну від голосу
  en: DTMF is always end-to-end encrypted, unlike voice
- [ ] uk: STT зовсім не вміє розпізнавати цифри в аудіо 8 kHz
  en: STT cannot recognise spoken digits in 8 kHz audio at all
- [ ] uk: DTMF здешевлює дзвінок, бо аудіо тоді не передається
  en: DTMF makes the call cheaper, because no audio is sent

why.uk: Продиктовані цифри STT може розпізнати неправильно через шум чи акцент, а PIN потрапить у транскрипти, записи й контекст LLM. Тони DTMF детерміновані, але їх теж треба маскувати в логах.
why.en: STT can misrecognise dictated digits because of noise or accent, and the PIN ends up in transcripts, recordings and the LLM context. DTMF tones are deterministic, but they must still be masked in logs.

#### 15

uk: Навіщо брати Pipecat чи LiveKit Agents замість того, щоб самому зʼєднати STT, LLM і TTS через їхні SDK?
en: Why use Pipecat or LiveKit Agents instead of wiring STT, LLM and TTS together yourself through their SDKs?

- [ ] uk: Вони містять власні моделі STT, LLM і TTS, тож провайдери не потрібні
  en: They ship their own STT, LLM and TTS models, so providers are not needed
- [ ] uk: Вони працюють лише зі speech-to-speech API, тож STT стає зайвим
  en: They work only with speech-to-speech APIs, so STT becomes unnecessary
- [ ] uk: Вони гарантують нижчу latency, ніж будь-який власний пайплайн
  en: They guarantee lower latency than any custom pipeline could have
- [x] uk: Вони дають готові транспорт, VAD, turn detection і перебивання
  en: They provide ready transport, VAD, turn detection and interruptions

why.uk: Найскладніше в голосовому агенті — оркестрація: стримінг між етапами, скасування при barge-in, синхронізація історії й транспорти. Фреймворки підключають різних провайдерів і speech-to-speech моделі, але latency однаково залежить від провайдерів і розгортання.
why.en: The hardest part of a voice agent is orchestration: streaming between stages, cancelling on barge-in, syncing history and transports. Frameworks plug in various providers and speech-to-speech models, but latency still depends on the providers and deployment.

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

#### 5

uk: Поки агент пояснює умови, користувачі підтакують «ага», «так-так», і агент щоразу обриває пояснення на півслові. Що зробити?
en: While the agent explains the terms, users say "uh-huh" or "yeah, yeah", and the agent cuts off its explanation mid-word every time. What should you do?

- [ ] uk: Повністю вимкнути barge-in, щоб агент завжди договорював до кінця
  en: Turn off barge-in completely so the agent always finishes speaking
- [ ] uk: Знизити поріг VAD, щоб точніше відрізняти підтакування від мовлення
  en: Lower the VAD threshold to tell backchannels from speech more precisely
- [x] uk: Вимагати мінімальну тривалість чи кількість слів для перебивання
  en: Require a minimum duration or word count before an interruption counts
- [ ] uk: Відтворювати агента гучніше, щоб мікрофон не чув користувача
  en: Play the agent louder so the microphone does not pick up the user

why.uk: Підтакування означає «я слухаю», а не бажання взяти слово. Фреймворки мають налаштування мінімальної тривалості чи кількості слів для перебивання або ставлять відтворення на паузу й продовжують, якщо справжнього перебивання не було; вимкнений barge-in ламає справжні перебивання, а нижчий поріг VAD дає ще більше спрацювань.
why.en: A backchannel means "I am listening", not a wish to take the turn. Frameworks offer a minimum interruption duration or word count, or pause playback and resume if no real interruption followed; disabling barge-in breaks real interruptions, and a lower VAD threshold causes even more triggers.

#### 6

uk: Логи сервера показують 600 мс від кінця мовлення до першого аудіо, але користувачі в мобільних мережах скаржаться на довгі паузи. Що не так із вимірюванням?
en: Server logs show 600 ms from the end of speech to the first audio, but users on mobile networks complain about long pauses. What is wrong with the measurement?

- [ ] uk: Нічого: серверні таймкоди точні, а скарги користувачів просто субʼєктивні
  en: Nothing: server timestamps are accurate, and user complaints are merely subjective
- [x] uk: Сервер не бачить мережі й буферів відтворення: міряти треба й на клієнті
  en: The server misses the network and playout buffers: measure on the client too
- [ ] uk: Міряти треба до останнього токена LLM, а не до першого звуку агента
  en: You should measure to the last LLM token, not to the agent's first audio
- [ ] uk: Серверні таймкоди треба усереднювати, а не дивитися на p95
  en: Server timestamps should be averaged instead of looking at p95

why.uk: Відчутна пауза починається, коли людина замовкла на своєму пристрої, і закінчується, коли звук пролунав. Передача аудіо вгору, мережа вниз і jitter buffer на поганій мережі додають сотні мілісекунд, тому потрібні клієнтські таймкоди (або запис обох сторін) і p95 за типом мережі.
why.en: The perceived pause starts when the person stops speaking on their device and ends when the sound plays. Uplink audio, the downlink and the jitter buffer on a poor network add hundreds of milliseconds, so you need client-side timestamps (or a recording of both sides) and p95 per network type.

#### 7

uk: Той самий агент у браузері має p50 близько 800 мс, а по телефону через SIP-провайдера — помітно більше. Агент розгорнуто в іншому регіоні, ніж медіасервери провайдера, а аудіо дорогою перекодовується двічі. Що дасть найбільший виграш?
en: The same agent has a p50 of about 800 ms in the browser but noticeably more over the phone via a SIP provider. The agent is deployed in a different region from the provider's media servers, and the audio is transcoded twice on the way. What gives the biggest gain?

- [ ] uk: Перейти з μ-law на MP3, бо MP3 краще стискає голос у дзвінку
  en: Switch from μ-law to MP3, because MP3 compresses call voice better
- [ ] uk: Підняти частоту дискретизації дзвінка до 48 kHz для кращого STT
  en: Raise the call's sample rate to 48 kHz for better STT accuracy
- [ ] uk: Збільшити тишу для VAD, щоб компенсувати джитер телефонної мережі
  en: Lengthen the VAD silence to make up for jitter in the phone network
- [x] uk: Розгорнути агента поруч із медіасервером і прибрати зайві перекодування
  en: Deploy the agent near the media server and remove extra transcoding

why.uk: Аудіо йде в обидва боки на кожному ході, тож кожна міжрегіональна ділянка додається до кожної відповіді, а кожне перекодування — це ще буфер і CPU. PSTN однаково вузькосмуговий (8 kHz), тож вищий sample rate нічого не дасть, а довша тиша VAD лише збільшить паузу.
why.en: Audio travels both ways on every turn, so each cross-region hop adds to every reply, and each transcode adds another buffer and CPU. The PSTN is narrowband (8 kHz) anyway, so a higher sample rate gains nothing, and a longer VAD silence only lengthens the pause.

#### 8

uk: У chained-пайплайні без realtime API користувач перебив агента на 2,4 с відтворення. Як визначити, який текст лишити в історії LLM?
en: In a chained pipeline without a realtime API, the user interrupted the agent 2.4 s into playback. How do you decide which text to keep in the LLM history?

- [ ] uk: Лишити всю відповідь, бо модель сама зрозуміє, що її перебили
  en: Keep the whole reply, since the model will realise it was interrupted
- [x] uk: Зіставити відтворені мілісекунди з таймкодами слів від TTS
  en: Map the milliseconds played to the word timestamps from TTS
- [ ] uk: Видалити всю відповідь агента, ніби її взагалі не було
  en: Delete the agent's whole reply as if it had never happened
- [ ] uk: Обрізати пропорційно: частка часу дорівнює частці символів
  en: Cut proportionally: the share of time equals the share of characters

why.uk: Багато TTS API повертають таймкоди слів чи символів, і разом із позицією відтворення вони показують останнє почуте слово. Пропорційна оцінка дрейфує через паузи й нерівний темп, а видалення всієї відповіді губить те, що людина справді почула; позицію відтворення треба брати з боку програвання (клієнт чи `mark` у телефонії), а не з моменту відправки байтів.
why.en: Many TTS APIs return word or character timestamps, and together with the playback position they show the last word heard. A proportional estimate drifts because of pauses and uneven pace, and deleting the whole reply loses what the person did hear; the playback position must come from the playout side (the client or a telephony `mark`), not from when bytes were sent.

#### 9

uk: Агент робить вихідні дзвінки й починає говорити, щойно зʼєднання встановлено. У записах його фраза накладається на «Алло?» абонента, а на автовідповідачах повідомлення записується з середини. Що змінити?
en: An agent makes outbound calls and starts talking the moment the call connects. In recordings its phrase overlaps the callee's "Hello?", and on answering machines the message is recorded from the middle. What do you change?

- [x] uk: Дати абоненту заговорити першим і розпізнавати автовідповідач
  en: Let the callee speak first and detect answering machines
- [ ] uk: Вимкнути barge-in на перші 10 секунд кожного дзвінка
  en: Turn off barge-in for the first 10 seconds of each call
- [ ] uk: Скоротити привітання до одного слова, щоб воно не накладалося
  en: Shorten the greeting to one word so that it does not overlap
- [ ] uk: Повторювати привітання двічі, щоб абонент точно його почув
  en: Repeat the greeting twice so the callee is sure to hear it

why.uk: Зазвичай першим говорить той, хто відповів, тож агент має дочекатися привітання (з коротким таймаутом). Answering machine detection, який пропонують телефонні провайдери, дає змогу залишити повідомлення після сигналу або завершити дзвінок; вимкнений barge-in лише посилить накладання.
why.en: Usually the person who answers speaks first, so the agent should wait for their greeting (with a short timeout). Answering machine detection, offered by telephony providers, lets you leave a message after the beep or hang up; disabling barge-in only makes the overlap worse.

#### 10

uk: На speech-to-speech API вартість дзвінка росте швидше за тривалість: 20-хвилинний дзвінок коштує помітно більше, ніж чотири 5-хвилинні. Чому і що робити?
en: On a speech-to-speech API call cost grows faster than duration: a 20-minute call costs noticeably more than four 5-minute ones. Why, and what do you do?

- [ ] uk: Ціна за хвилину аудіо зростає з тривалістю, тож дзвінки треба ділити
  en: The per-minute audio price rises with duration, so calls must be split
- [ ] uk: Довгі сесії автоматично перемикаються на дорожчу модель провайдера
  en: Long sessions switch to the provider's pricier model automatically
- [x] uk: Кожна відповідь обробляє всю історію як вхід: обрізати старі ходи
  en: Every reply processes the whole history as input: trim old turns
- [ ] uk: VAD у довгих дзвінках спрацьовує частіше й генерує зайві відповіді
  en: VAD fires more often in long calls and generates extra replies

why.uk: Історія сесії є вхідним контекстом для кожної відповіді, тож сумарний обсяг вхідних токенів росте приблизно квадратично з довжиною дзвінка. Кешування зменшує, але не прибирає цей ефект, тому старі елементи розмови видаляють або підсумовують (лишаючи текст замість аудіо), а інструкції тримають компактними.
why.en: The session history is input context for every reply, so total input tokens grow roughly quadratically with call length. Caching reduces but does not remove this, so old conversation items are deleted or summarised (keeping text instead of audio), and instructions are kept compact.
