# Звіт з лабораторної роботи 02

## Налаштування середовища розробки та Git workflow

- **Виконав:** Данилюк Павло, група ІПЗ-21
- **GitHub:** [@diablozero](https://github.com/diablozero)
- **Репозиторій:** https://github.com/diablozero/opi-lab02-python-utils
- **Форма виконання:** індивідуально (за погодженням з викладачем); усі ролі — team lead, developer, QA — виконував сам
- **Рівень:** 3

### Опис проєкту

- **Тема проєкту:** набір Python-утиліт
- **Розроблені модулі:** `calculator.py`, `unit_converter.py`, `password_generator.py`, `text_tools.py`, `main.py`
- **Функціональність модулів:**
  - `calculator.py` — арифметичні дії `+ - * / ^`, обробка ділення на нуль і невідомої дії;
  - `unit_converter.py` — довжина (мм, см, м, км, дюйми, фути, милі), температура (Цельсій ↔ Фаренгейт);
  - `password_generator.py` — генерація пароля модулем `secrets`, оцінка надійності;
  - `text_tools.py` — кількість слів і символів, перевірка на паліндром;
  - `main.py` — меню, що запускає утиліти.

### Виконані завдання

- [x] Налаштування Git (`user.name`, `user.email`, `init.defaultBranch main`, `pull.rebase false`)
- [x] Акаунт GitHub з двофакторною автентифікацією та SSH-ключем (`ssh -T git@github.com` → «Hi diablozero!»)
- [x] Створення публічного репозиторію, початковий коміт і `git push`
- [x] Створення Python-модулів
- [x] Робота з гілками (`feature/...`, `docs/...`)
- [x] Використання Pull Request (PR #6–#10)
- [x] Вирішення конфлікту злиття (PR #9)
- [x] Робота з Git у VS Code: гілка, коміт, публікація й перемикання гілок через панель Source Control (PR #12, див. нижче)
- [x] Файл `.gitignore`
- [x] Issues (#1–#5) і реліз `v1.0.0`

### Робота з Git у VS Code

Частину роботи виконано без термінала, вбудованими засобами Git у VS Code (панель **Source Control**):

1. створено гілку `docs/vscode` (назва гілки в рядку стану → **Create new branch**);
2. змінено `README.md`, у полі **Message** введено повідомлення `docs: note VS Code Git workflow` → **Commit**;
3. гілку опубліковано на GitHub кнопкою **Publish Branch**;
4. виконано перемикання назад на `main` через список гілок у рядку стану;
5. зміни злито в `main` через [Pull Request #12](https://github.com/diablozero/opi-lab02-python-utils/pull/12).

Підготовка коміту: повідомлення, змінений файл і граф історії гілок у панелі Source Control:

![Коміт у VS Code](img/vscode-commit.webp)

Після коміту в графі з'явився новий коміт на гілці `docs/vscode`, кнопка змінилася на **Publish Branch**:

![Після коміту](img/vscode-committed.webp)

Після перемикання на `main`: у рядку стану `main`, зміни з гілки `docs/vscode` ще не злиті:

![Перемикання на main](img/vscode-main.webp)

### Особистий внесок: гілки, Pull Request і коміти

| Issue | Гілка | Pull Request |
|---|---|---|
| [#1 Калькулятор](https://github.com/diablozero/opi-lab02-python-utils/issues/1) | `feature/calculator` | [#6](https://github.com/diablozero/opi-lab02-python-utils/pull/6) |
| [#2 Конвертер одиниць](https://github.com/diablozero/opi-lab02-python-utils/issues/2) | `feature/unit-converter` | [#7](https://github.com/diablozero/opi-lab02-python-utils/pull/7) |
| [#3 Генератор паролів](https://github.com/diablozero/opi-lab02-python-utils/issues/3) | `feature/password-generator` | [#8](https://github.com/diablozero/opi-lab02-python-utils/pull/8) |
| [#4 Аналіз тексту](https://github.com/diablozero/opi-lab02-python-utils/issues/4) | `feature/text-tools` | [#9](https://github.com/diablozero/opi-lab02-python-utils/pull/9) — з конфліктом |
| [#5 Документація](https://github.com/diablozero/opi-lab02-python-utils/issues/5) | `docs/readme-usage` | [#10](https://github.com/diablozero/opi-lab02-python-utils/pull/10) |

Кожен Pull Request містить у описі `Closes #N`, тому після злиття відповідне Issue закрилося автоматично. Після злиття гілки видалено, локальну `main` оновлено командою `git pull`.

Коміти у гілці `main` (повідомлення за Conventional Commits):

| Коміт | Повідомлення |
|---|---|
| [`2c73a1a`](https://github.com/diablozero/opi-lab02-python-utils/commit/2c73a1af77781af32fac06382a94046bd7ab17f0) | docs: initial commit |
| [`75bac98`](https://github.com/diablozero/opi-lab02-python-utils/commit/75bac984e2cb9ba25c8e15a3d1c56b1020402553) | chore: add .gitignore for Python |
| [`3a4c583`](https://github.com/diablozero/opi-lab02-python-utils/commit/3a4c583720668c1b63543dfb2e7f5f522d663481) | feat: add main menu skeleton |
| [`4e68fd4`](https://github.com/diablozero/opi-lab02-python-utils/commit/4e68fd48374d3c27b59c8cb1c78b10a854260693) | feat: add calculator with basic operations |
| [`5bc847c`](https://github.com/diablozero/opi-lab02-python-utils/commit/5bc847c6e5575ea5764cbe1c7608c5ae06043adf) | feat: add calculator to main menu |
| [`25065cb`](https://github.com/diablozero/opi-lab02-python-utils/commit/25065cb4f641d67fd2ff48903a4bdcc0d86b8f98) | Merge pull request #6 from diablozero/feature/calculator |
| [`89107f2`](https://github.com/diablozero/opi-lab02-python-utils/commit/89107f23c59cdc8f49faa7b5c5757316f626dac3) | feat: add length and temperature converter |
| [`604d138`](https://github.com/diablozero/opi-lab02-python-utils/commit/604d13824268fcd5f953e078f605d4eb4022ac04) | feat: add unit converter to main menu |
| [`9a7de19`](https://github.com/diablozero/opi-lab02-python-utils/commit/9a7de19fae399b34e72bd5daed867b5598ba0cab) | Merge pull request #7 from diablozero/feature/unit-converter |
| [`1306964`](https://github.com/diablozero/opi-lab02-python-utils/commit/130696498fa9b19d12d6c230f2fa311da6d2565e) | feat: add secure password generator |
| [`d304bda`](https://github.com/diablozero/opi-lab02-python-utils/commit/d304bdabe7a81c89c3040f1399225636f49f7ea8) | feat: add password generator to main menu |
| [`ca3f6a9`](https://github.com/diablozero/opi-lab02-python-utils/commit/ca3f6a9f74ead3322fae6e7cfabbea05b80660a0) | feat: add text analysis tools |
| [`0f7b53d`](https://github.com/diablozero/opi-lab02-python-utils/commit/0f7b53d8f16a9285bbf6974b9c95412277c083e8) | feat: add text tools to main menu |
| [`3b5a549`](https://github.com/diablozero/opi-lab02-python-utils/commit/3b5a54984b6e5a1ae3cb47a3f4af070a1d4756d8) | Merge pull request #8 from diablozero/feature/password-generator |
| [`0459b43`](https://github.com/diablozero/opi-lab02-python-utils/commit/0459b439c4f4cbca7e8c883c23a7e999cc8cb74f) | fix: resolve merge conflict in main.py |
| [`539a0ca`](https://github.com/diablozero/opi-lab02-python-utils/commit/539a0cad58fd22be2a9e9fb4ebcb5d4e1c97e21d) | Merge pull request #9 from diablozero/feature/text-tools |
| [`8ad5145`](https://github.com/diablozero/opi-lab02-python-utils/commit/8ad514565f5bbd00fb33f72529cd373a456dc660) | docs: describe utilities and usage in README |
| [`6510e71`](https://github.com/diablozero/opi-lab02-python-utils/commit/6510e71f7a8765e85fb6118557d1e33437248c2c) | docs: add CHANGELOG for v1.0.0 |
| [`eaebc68`](https://github.com/diablozero/opi-lab02-python-utils/commit/eaebc68995f2fa6d991aaeaf2cbbb1d4db348e43) | Merge pull request #10 from diablozero/docs/readme-usage |

### Вирішений конфлікт злиття

**Як виник.** Гілки `feature/password-generator` і `feature/text-tools` створено від однієї версії `main`. Обидві додали рядок імпорту та пункт меню в те саме місце файлу `main.py`. Після злиття PR #8 у `main` GitHub показав у PR #9 конфлікт:

![Конфлікт у PR #9](img/conflict-pr9.jpg)

**Як вирішено** (локально, як у методичних вказівках):

```bash
git switch feature/text-tools
git fetch origin
git merge origin/main        # CONFLICT (content): Merge conflict in main.py
git status                   # UU main.py
```

Вміст конфліктних місць:

```python
<<<<<<< HEAD
import text_tools
=======
import password_generator
>>>>>>> origin/main
...
<<<<<<< HEAD
    "4": ("Аналіз тексту", text_tools.run),
=======
    "3": ("Генератор паролів", password_generator.run),
>>>>>>> origin/main
```

Обидві зміни потрібні, тому залишено обидва імпорти (за абеткою) і обидва пункти меню (за номерами), маркери `<<<<<<<`, `=======`, `>>>>>>>` видалено. Після перевірки меню:

```bash
git add main.py
git commit -m "fix: resolve merge conflict in main.py"
git push origin feature/text-tools
```

Після цього PR #9 злито без конфліктів.

### Issues і реліз

- Issues: [#1–#5](https://github.com/diablozero/opi-lab02-python-utils/issues?q=is%3Aissue) — усі закриті через Pull Request.
- Реліз: [v1.0.0](https://github.com/diablozero/opi-lab02-python-utils/releases/tag/v1.0.0) — анотований тег `v1.0.0` на коміті злиття PR #10 і GitHub Release з описом змін.
- Історія змін: [CHANGELOG.md](../CHANGELOG.md).

### Висновки

Налаштовано Git і безпечний доступ до GitHub (2FA, SSH). Відпрацьовано повний цикл: Issue → гілка → коміти → Pull Request → злиття → автоматичне закриття Issue. На практиці отримано і вирішено конфлікт злиття, коли дві гілки змінили ті самі рядки. Версію позначено тегом і опубліковано як реліз.

Очікувана оцінка: 10–12 балів.

Обґрунтування: виконано завдання всіх трьох рівнів (за умови виконання пункту про VS Code).
