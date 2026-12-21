# linkedin2md

[![Buy Me a Coffee](site/buy-me-a-coffee.svg)](https://buymeacoffee.com/osintech)

[Быстрый старт](https://bormaxi8080.github.io/linkedin2md/#ru) · OSINTech
![Диана на обложке linkedin2md — из JSON Resume в Markdown](assets/promo/banner.webp)

Конвертер локальных резюме JSON Resume в Markdown для Obsidian. Хранит оригиналы PDF, фотографии и визитки VCF рядом с карточкой, создаёт общий индекс и по запросу формирует новый PDF.

[Примеры](examples/output/profiles.md) · [English](README.md) · [История изменений](CHANGELOG.md)

## Быстрый запуск

Понадобятся Python 3.10 или новее и Bash. Из корня свежей копии репозитория выполните команды без sudo.

```bash
bash install.sh
./linkedin2md convert --input examples/input --dry-run
./linkedin2md convert --input examples/input
```

Откройте `workspace/output` как хранилище Obsidian. В `profiles.md` появятся три вымышленных профиля. Свои записи ведите в `notes.md`. Повторная обработка сохраняет их.

### Один профиль в трёх форматах

Посмотрите, как вымышленное резюме Alex Example превращается из [JSON](examples/input/Alex_Example.resume.json) в [карточку Markdown](examples/output/resume/Alex_Example/Alex_Example.md). Если добавить флаг `--pdf` после установки модуля PDF, получится и версия для печати.

<details>
<summary>Посмотреть фрагмент PDF с опытом работы и навыками</summary>

![Фрагмент PDF с вымышленными данными Alex Example](assets/promo/example.webp)

</details>

## Работа со своими файлами

Используйте отдельные папки для исходных файлов, результатов и резервных копий. Имя файла задаёт идентификатор профиля. Для `Alex.resume.json` можно приложить `Alex.pdf`, `Alex.vcf` и `Alex.jpeg`. Обязательное поле JSON — `basics.name`.

```bash
./linkedin2md convert --input "$HOME/resumes" --output workspace/vault --backup workspace/private-backup
./linkedin2md index --output workspace/vault
```

Для создания PDF установите дополнительные пакеты командой `bash install.sh --pdf` и выполните `./linkedin2md doctor --pdf`. При конвертации добавьте `--pdf`. При необходимости укажите `--font` и путь к TTF с поддержкой кириллицы.

## Конфиденциальность

Используйте только данные, которые вам разрешено обрабатывать. Режим `--no-contacts` исключает стандартные контактные поля и вложения. В свободном тексте могут остаться контакты. Режим `--redact` сохраняет псевдонимы и число записей по разделам. Для каждого режима используйте отдельную пустую папку результатов.

**С версии 0.8.0 в режимах `--no-contacts` и `--redact` резервирование отключено по умолчанию.** Ключ `--with-backup` сохраняет исходный JSON. В обычном режиме для отключения резервирования используйте `--no-backup`. Строгий режим `--strict-privacy` создаёт новые псевдонимы, выводит только сводные количества и исключает резервирование и журналы конвертации. Для воспроизводимых псевдонимов используйте `--redact --alias-key` с закрытым файлом из 32 случайных байтов за пределами проекта. Для проверки срока хранения копий см. [инструкцию](PRIVACY.md). Не публикуйте рабочее хранилище и резервные копии. Перед переходом со старых версий прочитайте [правила хранения](PRIVACY.md) и [инструкцию по переносу](docs/examples.md).

[MIT](LICENSE) распространяется на авторский код и вымышленные примеры. Портрет Дианы опубликован с разрешения. На [обложку](assets/promo/RIGHTS.md) действуют отдельные условия. Подробнее о [правах на материалы](RIGHTS.md).

## Проверка перед публикацией

Для PDF нужны Python 3.11+ и готовые пакеты wheel. Для Markdown достаточно Python 3.10+. В свежей копии включите локальные проверки командой `git config --local core.hooksPath .githooks`. Если уже используете Git-хуки, объедините их вручную. Проверяйте изменения до отправки. [Подробнее](CONTRIBUTING.md).

## PDF · OSINTech

Выберите оформление через `--pdf --pdf-theme osintech` или `--pdf --pdf-theme minimal`. По умолчанию сохраняется прежняя палитра.
