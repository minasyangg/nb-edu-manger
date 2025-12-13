## Как оставить только отслеживание ветки main из upstream и удалить остальные

1. Оставить отслеживание только ветки main:

```bash
git remote set-branches upstream main
```

2. Удалить все ссылки на другие удалённые ветки upstream:

```bash
git fetch upstream --prune
```

3. (Опционально) Если хотите полностью пересоздать remote и быть уверенным, что только main отслеживается:

```bash
git remote remove upstream
git remote add upstream https://github.com/nocobase/nocobase.git
git remote set-branches upstream main
git fetch upstream --prune
```

Теперь при команде `git remote show upstream` в секции Tracked remote branches будет только main.
# Команды для работы с upstream (nocobase) и ветками

Ниже — набор полезных команд для поддержки `upstream` (https://github.com/nocobase/nocobase.git), обновления `main` и работы с веткой `dev`.

> Предположение: ваш origin — `https://github.com/minasyangg/nb-edu-manger.git`, локальная активная ветка — `dev`.

## Установка upstream (один раз)

```bash
git remote add upstream https://github.com/nocobase/nocobase.git
# если upstream уже настроен и нужно изменить URL:
# git remote set-url upstream https://github.com/nocobase/nocobase.git
```

## Получить все ветки и теги из upstream

```bash
git fetch upstream --tags --prune
```

## Обновить локальную `main` содержимым `upstream/main`

Если ваш локальный `main` пустой или вы хотите заменить его полностью содержимым upstream (внимание: перезапись истории):

```bash
# безопасно, если нет локальных коммитов на main
git checkout -B main upstream/main
# либо (если уже на main):
# git reset --hard upstream/main
```

## Запушить `main` в origin

```bash
git push -u origin main
# если нужно принудительно перезаписать origin/main (только при уверенности):
# git push -u origin main --force
```

## Создать `dev` от `main` и запушить

```bash
git checkout -b dev main
git push -u origin dev
```

## Еженедельное/периодическое обновление из upstream

Опции:

1) Fast-forward (без изменения истории):

```bash
git fetch upstream
git checkout main
git merge --ff-only upstream/main
git push origin main
```

2) Если нужно точно соответствовать upstream (перезапись):

```bash
git fetch upstream
git checkout main
git reset --hard upstream/main
git push -f origin main
```

3) Обновить `dev` после обновления `main`:

```bash
git checkout dev
git merge main        # или: git rebase main
git push origin dev
```

## Безопасность и примечания

- Всегда делайте резервную ветку перед жесткой перезаписью:

```bash
git branch backup-main-before-upstream main
```

- Используйте `merge --ff-only` когда хотите избежать изменения истории.
- `reset --hard` и `push --force` перезаписывают историю — используйте осторожно.

## Быстрый список команд (копировать/вставить)

```bash
# добавить upstream
git remote add upstream https://github.com/nocobase/nocobase.git
# получить ветки и теги
git fetch upstream --tags --prune
# установить локальную main из upstream/main
git checkout -B main upstream/main
# запушить main в origin
git push -u origin main
# создать dev и запушить
git checkout -b dev main
git push -u origin dev
```

---

Если хотите, могу дополнить этот файл GitHub Action, который будет автоматически открывать PR в origin при обновлении upstream/main (еженедельно).# Команды для работы с upstream (nocobase) и ветками

Ниже — набор полезных команд для поддержки `upstream` (https://github.com/nocobase/nocobase.git), обновления `main` и работы с веткой `dev`.

> Предположение: ваш origin — `https://github.com/minasyangg/nb-edu-manger.git`, локальная активная ветка — `dev`.

## Установка upstream (один раз)

```bash
git remote add upstream https://github.com/nocobase/nocobase.git
# если upstream уже настроен и нужно изменить URL:
# git remote set-url upstream https://github.com/nocobase/nocobase.git
```

## Получить все ветки и теги из upstream

```bash
git fetch upstream --tags --prune
```

## Обновить локальную `main` содержимым `upstream/main`

Если ваш локальный `main` пустой или вы хотите заменить его полностью содержимым upstream (внимание: перезапись истории):

```bash
# безопасно, если нет локальных коммитов на main
git checkout -B main upstream/main
# либо (если уже на main):
# git reset --hard upstream/main
```

## Запушить `main` в origin

```bash
git push -u origin main
# если нужно принудительно перезаписать origin/main (только при уверенности):
# git push -u origin main --force
```

## Создать `dev` от `main` и запушить

```bash
git checkout -b dev main
git push -u origin dev
```

## Еженедельное/периодическое обновление из upstream

Опции:

1) Fast-forward (без изменения истории):

```bash
git fetch upstream
git checkout main
git merge --ff-only upstream/main
git push origin main
```

2) Если нужно точно соответствовать upstream (перезапись):

```bash
git fetch upstream
git checkout main
git reset --hard upstream/main
git push -f origin main
```

3) Обновить `dev` после обновления `main`:

```bash
git checkout dev
git merge main        # или: git rebase main
git push origin dev
```

## Безопасность и примечания

- Всегда делайте резервную ветку перед жесткой перезаписью:

```bash
git branch backup-main-before-upstream main
```

- Используйте `merge --ff-only` когда хотите избежать изменения истории.
- `reset --hard` и `push --force` перезаписывают историю — используйте осторожно.

## Быстрый список команд (копировать/вставить)

```bash
# добавить upstream
git remote add upstream https://github.com/nocobase/nocobase.git
# получить ветки и теги
git fetch upstream --tags --prune
# установить локальную main из upstream/main
git checkout -B main upstream/main
# запушить main в origin
git push -u origin main
# создать dev и запушить
git checkout -b dev main
git push -u origin dev
```

---

Если хотите, могу дополнить этот файл GitHub Action, который будет автоматически открывать PR в origin при обновлении upstream/main (еженедельно).# Команды для работы с upstream (nocobase) и ветками

Ниже — набор полезных команд для поддержки `upstream` (https://github.com/nocobase/nocobase.git), обновления `main` и работы с веткой `dev`.

> Предположение: ваш origin — `https://github.com/minasyangg/nb-edu-manger.git`, локальная активная ветка — `dev`.

## Установка upstream (один раз)

```bash
git remote add upstream https://github.com/nocobase/nocobase.git
# если upstream уже настроен и нужно изменить URL:
# git remote set-url upstream https://github.com/nocobase/nocobase.git
```

## Получить все ветки и теги из upstream

```bash
git fetch upstream --tags --prune
```

## Обновить локальную `main` содержимым `upstream/main`

Если ваш локальный `main` пустой или вы хотите заменить его полностью содержимым upstream (внимание: перезапись истории):

```bash
# безопасно, если нет локальных коммитов на main
git checkout -B main upstream/main
# либо (если уже на main):
# git reset --hard upstream/main
```

## Запушить `main` в origin

```bash
git push -u origin main
# если нужно принудительно перезаписать origin/main (только при уверенности):
# git push -u origin main --force
```

## Создать `dev` от `main` и запушить

```bash
git checkout -b dev main
git push -u origin dev
```

## Еженедельное/периодическое обновление из upstream

Опции:

1) Fast-forward (без изменения истории):

```bash
git fetch upstream
git checkout main
git merge --ff-only upstream/main
git push origin main
```

2) Если нужно точно соответствовать upstream (перезапись):

```bash
git fetch upstream
git checkout main
git reset --hard upstream/main
git push -f origin main
```

3) Обновить `dev` после обновления `main`:

```bash
git checkout dev
git merge main        # или: git rebase main
git push origin dev
```

## Безопасность и примечания

- Всегда делайте резервную ветку перед жесткой перезаписью:

```bash
git branch backup-main-before-upstream main
```

- Используйте `merge --ff-only` когда хотите избежать изменения истории.
- `reset --hard` и `push --force` перезаписывают историю — используйте осторожно.

## Быстрый список команд (копировать/вставить)

```bash
# добавить upstream
git remote add upstream https://github.com/nocobase/nocobase.git
# получить ветки и теги
git fetch upstream --tags --prune
# установить локальную main из upstream/main
git checkout -B main upstream/main
# запушить main в origin
git push -u origin main
# создать dev и запушить
git checkout -b dev main
git push -u origin dev
```

---

Если хотите, могу дополнить этот файл GitHub Action, который будет автоматически открывать PR в origin при обновлении upstream/main (еженедельно).