# Советский двор — Android-проект

Проект подготовлен для сборки APK через Buildozer / python-for-android.

## Автоматическая сборка через GitHub Actions

1. Создайте новый репозиторий GitHub и загрузите в него всё содержимое этой папки.
2. Откройте вкладку **Actions**.
3. Выберите workflow **Build Android APK** и нажмите **Run workflow** (или сделайте push в ветку `main`).
4. После успешной сборки откройте запуск workflow и скачайте artifact `soviet-yard-debug-apk`.
5. Внутри архива будет APK для установки на Android.

## Локальная сборка (Linux)

Установите зависимости Buildozer и Android SDK/NDK, затем выполните:

```bash
python3 -m pip install --user buildozer cython==0.29.36
buildozer android debug
```

Готовый APK появится в папке `bin/`.

## Важно

Исходный Python-код игры находится в `main.py`. APK не входит в этот архив: для его создания требуется полноценная Android-среда сборки с загрузкой Android SDK/NDK. В текущей изолированной среде такой SDK/NDK нет и доступ к сети для установки Buildozer закрыт.
