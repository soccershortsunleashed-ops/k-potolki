
    (function (api) {
        VueScript2.install(Vue);

        var application;
        var models = {
            'container': {
                'conditions': {}
            },
            'elements': {},
            'layout': {},
            'preset': {},
            'widget': {}
        };

        var classes = {
            'gallery': {}
        };

        var components = {};
        var helpers;
        var data = {'id': 4, 'code': 'universelite_s1', 'name': 'Universe LITE (s1)', 'path': '/bitrix/templates/universelite_s1', 'template': {'id': 9, 'name': 'Внутренняя (С левой колонкой)', 'layout': {'code': 'narrow.left', 'name': 'Узкая (Колонка слева)', 'picture': '/bitrix/templates/universelite_s1/layouts/narrow.left/icon.png', 'zones': [{'code': 'header', 'name': 'Шапка'}, {'code': 'column', 'name': 'Колонка'}, {'code': 'default', 'name': 'Контент'}, {'code': 'footer', 'name': 'Подвал'}]}, 'settings': {'containersHiddenShow': false, 'containersStructureShow': true, 'developmentMode': false, 'siteId': 's1'}}, 'settings': {'requestQueriesCount': 3, 'requestQueriesInterval': 250}, 'localization': {'title': 'Конструктор шаблона страницы - #template#', 'application.overlay.save': 'Пожалуйста подождите, идёт сохранение', 'panel.buttons.buffer': 'Очистить буфер обмена', 'panel.buttons.save': 'Сохранить', 'container.panel.buttons.settings': 'Настройки', 'container.panel.buttons.edit': 'Редактировать', 'container.panel.buttons.editor': 'Редактор', 'container.panel.buttons.addElementInside': 'Добавить элемент', 'container.panel.buttons.paste': 'Вставить из буфера', 'container.panel.buttons.paste.before': 'Вставить выше', 'container.panel.buttons.paste.after': 'Вставить ниже', 'container.panel.buttons.copy': 'Копировать', 'container.panel.buttons.cut': 'Вырезать', 'container.panel.buttons.refresh': 'Обновить', 'container.panel.buttons.remove': 'Удалить', 'container.panel.buttons.toggleDisplay': 'Скрыть/Показать', 'container.panel.buttons.displayShow': 'Показать', 'container.panel.buttons.displayHide': 'Скрыть', 'container.panel.buttons.orderUp': 'Переместить выше', 'container.panel.buttons.orderDown': 'Переместить ниже', 'container.panel.buttons.variant.empty': 'Выберите вариант', 'container.panel.buttons.control': 'Управление контейнером', 'menu.items.container.name': 'Параметры контейнера', 'menu.items.container.groups.container': 'Настройки контейнера', 'menu.items.container.groups.container.field.code': 'Код', 'menu.items.container.groups.container.field.convert': 'Конвертация в', 'menu.items.container.groups.container.field.convert.area': 'Зону синхронизации', 'menu.items.container.groups.container.field.convert.area.warning': 'Вы действительно хотите совершить конвертацию в зону синхронизации?', 'menu.items.container.groups.container.field.convert.variator': 'Вариативный контейнер', 'menu.items.container.groups.container.field.convert.variator.warning': 'Вы действительно хотите совершить конвертацию в вариативный контейнер?', 'menu.items.container.groups.container.field.convert.simple': 'Обычный контейнер', 'menu.items.container.groups.container.field.convert.simple.warning': 'Вы действительно хотите совершить конвертацию в обычный контейнер?', 'menu.items.container.groups.container.field.type': 'Тип контейнера', 'menu.items.container.groups.container.field.type.normal': 'Обычный', 'menu.items.container.groups.container.field.type.absolute': 'Свободный', 'menu.items.container.groups.container.field.grid.show': 'Отображать сетку', 'menu.items.container.groups.container.field.grid.type': 'Тип сетки', 'menu.items.container.groups.container.field.grid.type.none': 'Не выбрано', 'menu.items.container.groups.container.field.grid.type.adaptive': 'Адаптивная', 'menu.items.container.groups.container.field.grid.type.fixed': 'Фиксированная', 'menu.items.container.groups.container.field.grid.width.adaptive': 'Количество колонок сетки', 'menu.items.container.groups.container.field.grid.width.fixed': 'Ширина клетки, px', 'menu.items.container.groups.container.field.grid.height.adaptive': 'Количество строк сетки', 'menu.items.container.groups.container.field.grid.height.fixed': 'Высота клетки, px', 'menu.items.container.groups.container.field.float': 'Обтекание', 'menu.items.container.groups.container.field.float.null': 'Не выбрано', 'menu.items.container.groups.container.field.float.none': 'Нет', 'menu.items.container.groups.container.field.float.left': 'Слева', 'menu.items.container.groups.container.field.float.right': 'Справа', 'menu.items.container.groups.container.field.opacity': 'Прозрачность', 'menu.items.container.groups.container.field.display': 'Отображать контейнер', 'menu.items.container.groups.container.field.condition': 'Условия отображения', 'menu.items.container.groups.container.field.script': 'Сценарий контейнера', 'menu.items.container.groups.container.field.structure': 'Структура контейнера', 'menu.items.container.groups.side': 'Координаты', 'menu.items.container.groups.side.field.top': 'Сверху', 'menu.items.container.groups.side.field.bottom': 'Снизу', 'menu.items.container.groups.side.field.left': 'Слева', 'menu.items.container.groups.side.field.right': 'Справа', 'menu.items.container.groups.attributes': 'Атрибуты', 'menu.items.container.groups.attributes.field.id': 'Идентификатор', 'menu.items.container.groups.attributes.field.class': 'Класс', 'menu.items.container.groups.size': 'Размеры контейнера', 'menu.items.container.groups.size.advanced': 'Размеры контейнера (расширенные)', 'menu.items.container.groups.size.field.width': 'Ширина', 'menu.items.container.groups.size.field.width.min': 'Мин. ширина', 'menu.items.container.groups.size.field.width.max': 'Макс. ширина', 'menu.items.container.groups.size.field.height': 'Высота', 'menu.items.container.groups.size.field.height.min': 'Мин. высота', 'menu.items.container.groups.size.field.height.max': 'Макс. высота', 'menu.items.container.groups.indent': 'Отступы', 'menu.items.container.groups.indent.advanced': 'Отступы (расширенные)', 'menu.items.container.groups.indent.child.margin': 'Внешние', 'menu.items.container.groups.indent.child.padding': 'Внутренние', 'menu.items.container.groups.indent.child.field.margin.auto': 'Автоматические внешние отступы', 'menu.items.container.groups.indent.child.field.top': 'Сверху', 'menu.items.container.groups.indent.child.field.bottom': 'Снизу', 'menu.items.container.groups.indent.child.field.left': 'Слева', 'menu.items.container.groups.indent.child.field.right': 'Справа', 'menu.items.container.groups.background': 'Фон', 'menu.items.container.groups.background.advanced': 'Фон (расширенные)', 'menu.items.container.groups.background.field.color': 'Цвет', 'menu.items.container.groups.background.field.image': 'Изображение', 'menu.items.container.groups.background.field.image.preview.empty': 'Нажмите, чтобы выбрать или загрузить файл', 'menu.items.container.groups.background.field.image.preview.change': 'Изменить', 'menu.items.container.groups.background.field.image.preview.clear': 'Очистить', 'menu.items.container.groups.background.field.image.button.gallery': 'Библиотека изображений', 'menu.items.container.groups.background.field.image.url': 'Url изображения', 'menu.items.container.groups.background.field.repeat': 'Повторение изображения', 'menu.items.container.groups.background.field.repeat.null': 'Не выбрано', 'menu.items.container.groups.background.field.repeat.no-repeat': 'Не повторять', 'menu.items.container.groups.background.field.repeat.repeat': 'Повторять', 'menu.items.container.groups.background.field.repeat.repeat-x': 'Повторять по горизонтали', 'menu.items.container.groups.background.field.repeat.repeat-y': 'Повторять по вертикали', 'menu.items.container.groups.background.field.repeat.inherit': 'Как у родителя', 'menu.items.container.groups.background.field.size.type': 'Масштабирование изображения', 'menu.items.container.groups.background.field.size.type.null': 'Не выбрано', 'menu.items.container.groups.background.field.size.type.auto': 'Автоматически', 'menu.items.container.groups.background.field.size.type.cover': 'Заполнить контейнер', 'menu.items.container.groups.background.field.size.type.contain': 'По контейнеру', 'menu.items.container.groups.background.field.size.type.custom': 'Вручную', 'menu.items.container.groups.background.field.size.width': 'Ширина', 'menu.items.container.groups.background.field.size.height': 'Высота', 'menu.items.container.groups.background.field.position.top': 'Смещение сверху', 'menu.items.container.groups.background.field.position.left': 'Смещение слева', 'menu.items.container.groups.border': 'Границы', 'menu.items.container.groups.border.advanced': 'Границы (расширенные)', 'menu.items.container.groups.border.child.top': 'Верхняя', 'menu.items.container.groups.border.child.bottom': 'Нижняя', 'menu.items.container.groups.border.child.left': 'Левая', 'menu.items.container.groups.border.child.right': 'Правая', 'menu.items.container.groups.border.radius.advanced': 'Скругление (расширенные)', 'menu.items.container.groups.border.field.width': 'Ширина', 'menu.items.container.groups.border.field.color': 'Цвет', 'menu.items.container.groups.border.field.style': 'Вид', 'menu.items.container.groups.border.field.style.null': 'Не выбрано', 'menu.items.container.groups.border.field.style.solid': 'Сплошная', 'menu.items.container.groups.border.field.style.dotted': 'Точечная', 'menu.items.container.groups.border.field.style.dashed': 'Пунктирная', 'menu.items.container.groups.border.field.style.double': 'Двойная сплошная', 'menu.items.container.groups.border.field.style.groove': 'С границей', 'menu.items.container.groups.border.field.style.ridge': 'С ребром', 'menu.items.container.groups.border.field.style.inset': 'С верхним ребром', 'menu.items.container.groups.border.field.style.outset': 'С нижним ребром', 'menu.items.container.groups.border.field.radius': 'Скругление', 'menu.items.container.groups.border.field.radius.top': 'Верхний левый', 'menu.items.container.groups.border.field.radius.right': 'Верхний правый', 'menu.items.container.groups.border.field.radius.left': 'Нижний левый', 'menu.items.container.groups.border.field.radius.bottom': 'Нижний правый', 'menu.items.container.groups.overflow': 'Переполнение', 'menu.items.container.groups.overflow.advanced': 'Переполнение (расширенные)', 'menu.items.container.groups.overflow.field.overall': 'Общее', 'menu.items.container.groups.overflow.field.horizontal': 'По горизонтали', 'menu.items.container.groups.overflow.field.vertical': 'По вертикали', 'menu.items.container.groups.overflow.value.null': 'Не выбрано', 'menu.items.container.groups.overflow.value.visible': 'Видимое', 'menu.items.container.groups.overflow.value.hidden': 'Скрытое', 'menu.items.container.groups.overflow.value.scroll': 'С прокруткой', 'menu.items.container.groups.overflow.value.auto': 'Автоматически', 'menu.items.container.groups.overflow.value.inherit': 'Как у родителя', 'menu.items.container.groups.text': 'Текст', 'menu.items.container.groups.text.field.font': 'Шрифт', 'menu.items.container.groups.text.field.font.value.null': 'Не выбран', 'menu.items.container.groups.text.field.size': 'Размер', 'menu.items.container.groups.text.field.color': 'Цвет', 'menu.items.container.groups.text.field.uppercase': 'Все буквы заглавные', 'menu.items.container.groups.text.field.letterSpacing': 'Кернинг', 'menu.items.container.groups.text.field.lineHeight': 'Высота строки', 'menu.items.block.name': 'Параметры блока', 'menu.items.block.groups.settings': 'Настройки', 'menu.items.block.groups.settings.field.name': 'Наименование блока', 'menu.items.block.groups.settings.field.convert': 'Конвертировать в шаблон', 'menu.items.variator.name': 'Параметры вариативного контейнера', 'menu.items.variator.groups.settings': 'Настройки', 'menu.items.variator.groups.settings.field.variantName': 'Наименование варианта', 'menu.items.variator.groups.settings.field.variantCode': 'Код варианта', 'menu.items.variator.groups.settings.field.variants': 'Варианты', 'menu.items.variator.groups.settings.field.variants.add': 'Добавить вариант', 'menu.items.variator.groups.settings.field.variants.new': 'Новый вариант', 'menu.items.widget.name': 'Виджет', 'menu.items.widget.groups.settings': 'Настройки', 'menu.items.widget.fields.template.name': 'Шаблон', 'menu.items.widgets.name': 'Виджеты', 'menu.items.widgets.search': 'Поиск', 'menu.items.tree.name': 'Структура', 'menu.items.settings.name': 'Настройки', 'menu.items.settings.fields.site.name': 'Сайт', 'menu.items.settings.fields.containersHiddenShow.name': 'Отображать скрытые контейнеры', 'menu.items.settings.fields.containersStructureShow.name': 'Отображать структуру контейнеров', 'menu.items.settings.fields.developmentMode.name': 'Режим разработчика', 'menu.items.settings.fields.layout': 'Разметка страницы', 'menu.items.settings.fields.layout.confirm.title': 'Сменить разметку страницы', 'menu.items.settings.fields.layout.confirm.description': 'Все не сохраненные изменения будут утеряны. Вы действительно хотите сменить разметку страницы на \"#layout#\"?', 'menu.items.hiding.name': 'Показать или скрыть отключенные контейнеры', 'menu.items.structure.show': 'Отображать структуру контейнеров', 'menu.items.development.mode': 'Режим разработчика', 'menu.items.exit.name': 'Выход', 'widgets.buffer.name': 'Вставить из буфера обмена', 'widgets.code.name': 'Вставить из кода', 'widgets.container.name': 'Контейнер', 'widgets.area.name': 'Зона синхронизации', 'widgets.variator.name': 'Вариативный контейнер', 'widgets.component.name': 'Компонент', 'widgets.presets.group.system': 'Системные', 'widgets.presets.group.widgets': 'Элементы', 'widgets.presets.group.other': 'Остальные', 'widgets.presets.type.area': 'Зона синхронизации', 'widgets.presets.type.block': 'Блок', 'widgets.presets.type.container': 'Контейнер', 'widgets.presets.type.component': 'Компонент', 'widgets.presets.type.custom': 'Другое', 'widgets.presets.type.variator': 'Вариативный контейнер', 'widgets.presets.type.widget': 'Виджет', 'dialogs.areaSelect.title': 'Выбор зоны синхронизации', 'dialogs.areaSelect.data.unavailable': 'Нет доступных зон синхронизации', 'dialogs.areaSelect.buttons.select': 'Выбрать', 'dialogs.blockConvert.title': 'Конвертация блока в шаблон', 'dialogs.blockConvert.fields.code.name': 'Код', 'dialogs.blockConvert.fields.name.name': 'Наименование', 'dialogs.blockConvert.buttons.convert': 'Конвертировать', 'dialogs.componentList.title': 'Список компонентов', 'dialogs.componentList.search.placeholder': 'Поиск компонента', 'dialogs.componentList.search.empty': 'По вашему запросу \"#query#\" ничего не найдено', 'dialogs.componentList.empty': 'Компонентов не найдено', 'dialogs.componentSettings.search.placeholder': 'Поиск', 'dialogs.componentSettings.groups.template.name': 'Шаблон компонента', 'dialogs.componentSettings.groups.additionalSettings.name': 'Дополнительные настройки', 'dialogs.componentSettings.parameters.template.name': 'Шаблон компонента', 'dialogs.componentSettings.values.other': '(Другое)', 'dialogs.componentSettings.values.unset': '(Не выбрано)', 'dialogs.componentSettings.buttons.apply': 'Сохранить настройки', 'dialogs.componentSettings.buttons.close': 'Отмена', 'dialogs.confirm.message': 'Подтвердить действие?', 'dialogs.confirm.buttons.confirm': 'Да', 'dialogs.confirm.buttons.reject': 'Нет', 'dialogs.gallery.title': 'Галерея', 'dialogs.gallery.control.back': 'В галерею', 'dialogs.gallery.search': 'Поиск изображений', 'dialogs.gallery.search.not.found': 'По вашему запросу \"#query#\" ничего не найдено', 'dialogs.gallery.search.empty': 'В галерее пусто', 'dialogs.gallery.tabs.add.file': 'Добавить изображение', 'dialogs.gallery.tabs.add.url': 'Загрузка по ссылке', 'dialogs.gallery.upload.url': 'Файл по ссылке', 'dialogs.gallery.upload.url.description': 'Загрузите любой файл из сети. Просто укажите ссылку.', 'dialogs.gallery.upload.url.field': 'Введите URL файла', 'dialogs.gallery.upload.url.button': 'Загрузить', 'dialogs.gallery.upload.file': 'Добавить изображение', 'dialogs.gallery.upload.file.input': 'Перетащите сюда файлы для загрузки', 'dialogs.gallery.upload.file.button.upload': 'Загрузить', 'dialogs.gallery.upload.file.button.clear': 'Очистить выбранные', 'dialogs.gallery.delete.confirm.title': 'Вы действительно хотите удалить этот файл?', 'dialogs.gallery.delete.confirm.description': 'После удаления файл будет невозможно восстановить', 'dialogs.container.conditions.title': 'Условия отображения', 'dialogs.container.conditions.property.logic': 'Логика', 'dialogs.container.conditions.property.result.title': 'Результат', 'dialogs.container.conditions.property.result.caption': 'Выполнено', 'dialogs.container.conditions.property.group.title': 'Группа', 'dialogs.container.conditions.property.group.text.root': 'Корень', 'dialogs.container.conditions.property.group.text.inner': 'Группа', 'dialogs.container.conditions.property.condition.title': 'Условие', 'dialogs.container.conditions.result.and': 'Все условия', 'dialogs.container.conditions.result.or': 'Одно из условий', 'dialogs.container.conditions.groups.caption': 'Группа', 'dialogs.container.conditions.groups.group': 'Группа', 'dialogs.container.conditions.groups.path': 'Путь', 'dialogs.container.conditions.groups.match': 'Регулярное выражение', 'dialogs.container.conditions.groups.match.type': 'Сопоставление', 'dialogs.container.conditions.groups.match.url': 'Полный адрес (URL)', 'dialogs.container.conditions.groups.match.scheme': 'Схема', 'dialogs.container.conditions.groups.match.host': 'Хост', 'dialogs.container.conditions.groups.match.path': 'Путь', 'dialogs.container.conditions.groups.match.query': 'Запрос', 'dialogs.container.conditions.groups.expression': 'Выражение PHP', 'dialogs.container.conditions.groups.parameter.get': 'Параметр GET', 'dialogs.container.conditions.groups.parameter.page': 'Параметр страницы', 'dialogs.container.conditions.groups.parameter.template': 'Параметр шаблона', 'dialogs.container.conditions.groups.parameter.logic.=': 'Равно', 'dialogs.container.conditions.groups.parameter.logic.!': 'Не равно', 'dialogs.container.conditions.groups.parameter.logic.>': 'Больше', 'dialogs.container.conditions.groups.parameter.logic.>=': 'Больше или равно', 'dialogs.container.conditions.groups.parameter.logic.<': 'Меньше', 'dialogs.container.conditions.groups.parameter.logic.<=': 'Меньше или равно', 'dialogs.container.conditions.groups.site': 'Сайт', 'dialogs.container.conditions.groups.value': 'Значение', 'dialogs.container.conditions.groups.condition': 'Условие', 'dialogs.container.conditions.select.add': '+ Добавить', 'dialogs.containerPaste.title': 'Вставить из кода', 'dialogs.containerPaste.buttons.paste': 'Вставить', 'dialogs.containerStructure.title': 'Структура контейнера', 'dialogs.containerScript.title': 'Сценарий контейнера'}, 'links': {'builds': '/bitrix/admin/constructor_builds.php?lang=ru', 'builds.add': '/bitrix/admin/constructor_builds_edit.php?lang=ru', 'builds.edit': '/bitrix/admin/constructor_builds_edit.php?build=#build#&lang=ru', 'builds.areas': '/bitrix/admin/constructor_builds_areas.php?build=#build#&lang=ru', 'builds.areas.add': '/bitrix/admin/constructor_builds_areas_edit.php?build=#build#&lang=ru', 'builds.areas.edit': '/bitrix/admin/constructor_builds_areas_edit.php?build=#build#&area=#area#&lang=ru', 'builds.properties': '/bitrix/admin/constructor_builds_properties.php?build=#build#&lang=ru', 'builds.properties.add': '/bitrix/admin/constructor_builds_properties_edit.php?build=#build#&lang=ru', 'builds.properties.edit': '/bitrix/admin/constructor_builds_properties_edit.php?build=#build#&property=#property#&lang=ru', 'builds.properties.export': '/bitrix/admin/constructor_builds_properties_export.php?build=#build#&lang=ru', 'builds.properties.import': '/bitrix/admin/constructor_builds_properties_import.php?build=#build#&lang=ru', 'builds.themes': '/bitrix/admin/constructor_builds_themes.php?build=#build#&lang=ru', 'builds.themes.add': '/bitrix/admin/constructor_builds_themes_edit.php?build=#build#&lang=ru', 'builds.themes.edit': '/bitrix/admin/constructor_builds_themes_edit.php?build=#build#&theme=#theme#&lang=ru', 'builds.export': '/bitrix/admin/constructor_builds_export.php?build=#build#&lang=ru', 'builds.import': '/bitrix/admin/constructor_builds_import.php?lang=ru', 'builds.templates': '/bitrix/admin/constructor_builds_templates.php?build=#build#&lang=ru', 'builds.templates.add': '/bitrix/admin/constructor_builds_templates_edit.php?build=#build#&lang=ru', 'builds.templates.edit': '/bitrix/admin/constructor_builds_templates_edit.php?build=#build#&template=#template#&lang=ru', 'builds.templates.editor': '/bitrix/admin/constructor_builds_templates_editor.php?build=#build#&template=#template#&lang=ru', 'builds.templates.copy': '/bitrix/admin/constructor_builds_templates_copy.php?build=#build#&template=#template#&lang=ru', 'builds.templates.blocks.editor': '/bitrix/admin/constructor_blocks_editor.php?block=#block#&lang=ru', 'blocks.categories': '/bitrix/admin/constructor_blocks_categories.php?lang=ru', 'blocks.categories.add': '/bitrix/admin/constructor_blocks_categories_edit.php?lang=ru', 'blocks.categories.edit': '/bitrix/admin/constructor_blocks_categories_edit.php?category=#category#&lang=ru', 'blocks.categories.export': '/bitrix/admin/constructor_blocks_categories_export.php?category=#category#&lang=ru', 'blocks.categories.import': '/bitrix/admin/constructor_blocks_categories_import.php?lang=ru', 'blocks.categories.export.all': '/bitrix/admin/constructor_blocks_categories_export_all.php?lang=ru', 'blocks.categories.import.all': '/bitrix/admin/constructor_blocks_categories_import_all.php?lang=ru', 'blocks.editor': '/bitrix/admin/constructor_blocks_editor.php?lang=ru', 'blocks.templates': '/bitrix/admin/constructor_blocks_templates.php?lang=ru', 'blocks.templates.add': '/bitrix/admin/constructor_blocks_templates_edit.php?lang=ru', 'blocks.templates.edit': '/bitrix/admin/constructor_blocks_templates_edit.php?template=#template#&lang=ru', 'blocks.templates.editor': '/bitrix/admin/constructor_blocks_editor.php?template=#template#&lang=ru', 'blocks.templates.copy': '/bitrix/admin/constructor_blocks_templates_copy.php?template=#template#&lang=ru', 'blocks.templates.export': '/bitrix/admin/constructor_blocks_templates_export.php?template=#template#&lang=ru', 'blocks.templates.import': '/bitrix/admin/constructor_blocks_templates_import.php?lang=ru', 'blocks.templates.export.all': '/bitrix/admin/constructor_blocks_templates_export_all.php?lang=ru', 'blocks.templates.import.all': '/bitrix/admin/constructor_blocks_templates_import_all.php?lang=ru', 'fonts': '/bitrix/admin/constructor_fonts.php?lang=ru', 'fonts.add': '/bitrix/admin/constructor_fonts_edit.php?lang=ru', 'fonts.edit': '/bitrix/admin/constructor_fonts_edit.php?font=#font#&lang=ru'}};

        helpers = (function () {
    var helpers = {};

    helpers.DOM = {};

    /**
     * helpers.DOM.evaluateScripts
     * @param scripts
     */
    helpers.DOM.evaluateScripts = (function (scripts) {
        var handler;

        handler = function (scripts) {
            api.each(scripts, function (index, script) {
                var parent = script.parentNode;
                var element = document.createElement('script');

                index = api.toInteger(index);
                element.async = false;
                element.defer = false;

                api.each(script.attributes, function (index, attribute) {
                    element.setAttribute(attribute.name, attribute.value);
                });

                element.textContent = script.textContent;
                parent.insertBefore(element, script);
                parent.removeChild(script);

                if (element.src) {
                    var stack = Array.prototype.slice.call(scripts, index + 1);
                    var elementLoad = element.onload;
                    var elementError = element.onerror;

                    element.onload = function () {
                        try {
                            if (api.isFunction(elementLoad))
                                elementLoad.apply(this, arguments);
                        } catch (e) {
                            console.error(e);
                        } finally {
                            handler(stack);
                        }
                    };

                    element.onerror = function () {
                        try {
                            if (api.isFunction(elementError))
                                elementError.apply(this, arguments);
                        } catch (e) {
                            console.error(e);
                        } finally {
                            handler(stack);
                        }
                    };

                    return false;
                }
            });
        };

        return function (scripts) {
            handler(scripts);
        };
    })();

    return helpers;
})();        (function () {
    var prototype;
    var constructor;

    classes.Gallery = function (application) {
        var self = this;

        Object.defineProperty(self, 'application', {
            'configurable': false,
            'enumerable': true,
            'get': function () {
                return application;
            }
        });
    };

    constructor = classes.Gallery;
    prototype = constructor.prototype;

    prototype.requestItems = function () {
        var self = this;

        return self.application.request('gallery.getItems').then(function (response) {
            return api.array.rebuild(response.data, function (index, data) {
                return new classes.gallery.Item(data);
            });
        });
    };

    prototype.sendFile = function (file) {
        var self = this;

        return new Promise(function (resolve, reject) {
            var data = new FormData();

            if (!File || !(file instanceof File)) {
                reject();
                return;
            }

            data.append('file', file);

            self.application.request('gallery.uploadFile', data).then(function (response) {
                response = new classes.gallery.Item(response.data);

                resolve(response);
            }, reject);
        });
    };

    prototype.sendFiles = function (files) {
        var self = this;

        return new Promise(function (resolve, reject) {
            var promises = [];
            var index;

            if (!FileList || !(files instanceof FileList) || files.length === 0) {
                reject();
                return;
            }

            for (index = 0; index < files.length; index++)
                promises.push(self.sendFile(files[index]));

            Promise.all(promises).then(resolve, reject);
        });
    };

    prototype.sendFileByLink = function (link) {
        var self = this;

        return new Promise(function (resolve, reject) {
            if (!api.isString(link) || link.length === 0)
                reject();

            self.application.request('gallery.uploadFileByLink', {
                'link': link
            }).then(function (response) {
                response = new classes.gallery.Item(response.data);

                resolve(response);
            }, reject);
        });
    };

    prototype.sendFilesByLinks = function (links) {
        var self = this;

        return new Promise(function (resolve, reject) {
            var promises = [];

            api.each(links, function (index, link) {
                promises.push(self.sendFileByLink(link));
            });

            Promise.all(promises).then(resolve, reject);
        });
    };

    prototype.deleteItem = function (item) {
        var self = this;

        return new Promise(function (resolve, reject) {
            if (!(item instanceof classes.gallery.Item))
                reject();

            self.application.request('gallery.deleteFile', {
                'name': item.name
            }).then(function (response) {
                resolve();
            }, reject);
        });
    }
})();        (function () {
    var prototype;
    var constructor;

    classes.gallery.Item = function (data) {
        var self = this;

        Object.defineProperty(self, 'name', {
            'configurable': false,
            'enumerable': true,
            'get': function () {
                return data.name;
            }
        });

        Object.defineProperty(self, 'path', {
            'configurable': false,
            'enumerable': true,
            'get': function () {
                return data.path;
            }
        });

        Object.defineProperty(self, 'value', {
            'configurable': false,
            'enumerable': true,
            'get': function () {
                return data.value;
            }
        })
    };

    constructor = classes.gallery.Item;
    prototype = constructor.prototype;
})();        (function () {
    var prototype;
    var constructor;

    classes.Localization = function (messages) {
        var self = this;
        var items = {};

        self.getMessage = function (key, macros) {
            var message = null;

            if (items.hasOwnProperty(key)) {
                message = items[key];

                api.each(macros, function (key, macro) {
                    message = message.split('#' + key + '#').join(macro);
                });
            }

            return message;
        };

        self.setMessages = function (messages) {
            api.each(messages, function (key, message) {
                if (api.isDeclared(message)) {
                    items[key] = api.toString(message);
                } else {
                    items[key] = undefined;
                }
            });
        };

        self.setMessages(messages);
    };

    constructor = classes.Localization;
    prototype = constructor.prototype;

    prototype.setMessage = function (key, message) {
        var self = this;

        self.setMessages({
            key: message
        });
    };
})();        (function () {
    var prototype;
    var constructor;

    classes.Links = function (templates) {
        var self = this;
        var items = {};

        self.get = function (key, macros) {
            var message = null;

            if (items.hasOwnProperty(key)) {
                message = items[key];

                api.each(macros, function (key, macro) {
                    message = message.split('#' + key + '#').join(macro);
                });
            }

            return message;
        };

        api.each(templates, function (key, value) {
            items[key] = value;
        });
    };

    constructor = classes.Links;
    prototype = constructor.prototype;
})();        (function () {
    var prototype;
    var constructor;

    classes.Resources = function (document) {
        var self = this;

        Object.defineProperty(self, 'document', {
            'configurable': false,
            'enumerable': true,
            'get': function () {
                return document;
            }
        });
    };

    constructor = classes.Resources;
    prototype = constructor.prototype;

    prototype.createScript = function (value, external, properties, attributes) {
        var node = this.document.createElement('script');

        if (external) {
            node.async = false;

            api.each(attributes, function (name, value) {
                node.setAttribute(name, value);
            });

            api.extend(node, properties);

            node.type = 'text/javascript';
            node.src = value;
        } else {
            api.each(attributes, function (name, value) {
                node.setAttribute(name, value);
            });

            api.extend(node, properties);

            node.type = 'text/javascript';
            node.textContent = value;
            node.removeAttribute('src');
        }

        return node;
    };

    prototype.loadScript = function (value, external, properties, attributes, parent) {
        var self = this;

        return new Promise(function (resolve, reject) {
            var node = self.createScript(link, external, properties, attributes);
            var nodeOnError;
            var nodeOnLoad;

            if (!parent)
                parent = self.document.head;

            if (node.src && !node.async) {
                nodeOnError = script.onerror;
                nodeOnLoad = script.onload;

                node.onload = function () {
                    try {
                        if (api.isFunction(nodeOnLoad))
                            nodeOnLoad.apply(this, arguments);
                    } catch (e) {
                        console.error(e);
                    } finally {
                        resolve(node);
                    }
                };

                node.onerror = function () {
                    try {
                        if (api.isFunction(scriptOnError))
                            nodeOnError.apply(this, arguments);
                    } catch (e) {
                        console.error(e);
                    } finally {
                        reject();
                    }
                };

                parent.appendChild(script);
            } else {
                parent.appendChild(node);
                resolve(node);
            }
        });
    };

    prototype.createStyle = function (value, external, properties, attributes) {
        var node;

        if (external) {
            node = this.document.createElement('link');

            api.each(attributes, function (name, value) {
                node.setAttribute(name, value);
            });

            api.extend(node, properties);

            node.rel = 'stylesheet';
            node.href = value;
        } else {
            node = this.document.createElement('style');

            api.each(attributes, function (name, value) {
                node.setAttribute(name, value);
            });

            api.extend(node, properties);

            node.type = 'text/css';
            node.textContent = value;
        }

        return node;
    };

    prototype.getNodesFromText = function (value) {
        var container = document.createElement('div');

        container.innerHTML = value;

        return container.querySelectorAll('script, style, link');
    };

    prototype.getObjectsFromNodes = function (nodes) {
        var objects = [];

        api.each(nodes, function (index, node) {
            if (!api.isObject(node))
                return;

            var attributes = {};
            var object;

            if (node.tagName !== 'SCRIPT' && node.tagName !== 'LINK' && node.tagName !== 'STYLE')
                return;

            api.each(node.attributes, function (index, attribute) {
                attributes[attribute.name] = attribute.value;
            });

            if (node.tagName === 'SCRIPT') {
                object = {
                    'type': 'script',
                    'value': null,
                    'external': false,
                    'properties': {},
                    'attributes': attributes
                };

                if (node.src) {
                    object.value = node.src;
                    object.external = true;
                } else {
                    object.value = node.textContent;
                }
            } else {
                object = {
                    'type': 'style',
                    'value': null,
                    'external': false,
                    'properties': {},
                    'attributes': attributes
                };

                if (node.tagName === 'LINK') {
                    object.value = node.href;
                    object.external = true;
                } else {
                    object.value = node.textContent;
                }
            }

            objects.push(object);
        });

        return objects;
    };

    prototype.getObjectsFromText = function (value) {
        return this.getObjectsFromNodes(this.getNodesFromText(value));
    };

    prototype.loadStyle = function (value, external, properties, attributes, parent) {
        var self = this;

        return new Promise(function (resolve) {
            var node = self.createStyle(value, external, properties, attributes);

            if (!parent)
                parent = self.document.head;

            parent.appendChild(node);
            resolve(node);
        });
    };

    prototype.loadFromObjects = function (objects, parent, rejectOnError) {
        var self = this;
        var handler;
        var promise;
        var promiseResolve;
        var promiseReject;
        var scripts = [];
        var result = [];

        if (!parent)
            parent = self.document.head;

        handler = function (scripts) {
            var await = false;

            api.each(scripts, function (index, script) {
                var scriptsStack;
                var scriptOnError;
                var scriptOnLoad;

                if (script.src && !script.async) {
                    await = true;
                    scriptsStack = Array.prototype.slice.call(scripts, index + 1);
                    scriptOnError = script.onerror;
                    scriptOnLoad = script.onload;

                    script.onload = function () {
                        try {
                            if (api.isFunction(scriptOnLoad))
                                scriptOnLoad.apply(this, arguments);
                        } catch (e) {
                            console.error(e);
                        } finally {
                            handler(scriptsStack);
                        }
                    };

                    script.onerror = function () {
                        try {
                            if (api.isFunction(scriptOnError))
                                scriptOnError.apply(this, arguments);
                        } catch (e) {
                            console.error(e);
                        } finally {
                            if (rejectOnError) {
                                promiseReject();
                            } else {
                                handler(scriptsStack);
                            }
                        }
                    };

                    parent.appendChild(script);
                    return false;
                } else {
                    parent.appendChild(script);
                }
            });

            if (!await)
                promiseResolve(result);
        };

        promise = new Promise(function (resolve, reject) {
            promiseResolve = resolve;
            promiseReject = reject;
        });

        api.each(objects, function (index, object) {
            if (!api.isObject(object) || !api.isDeclared(object.type) || !api.isDeclared(object.value))
                return;

            var node = null;

            if (object.type === 'script') {
                node = self.createScript(object.value, object.external, object.properties, object.attributes);
                scripts.push(node);
            } else if (object.type === 'style') {
                node = self.createStyle(object.value, object.external, object.properties, object.attributes);
                parent.appendChild(node);
            }

            if (node !== null)
                result.push(node);
        });

        handler(scripts);

        return promise;
    };

    prototype.loadFromNodes = function (nodes, parent, rejectOnError) {
        return this.loadFromObjects(this.getObjectsFromNodes(nodes), parent, rejectOnError);
    };

    prototype.loadFromNode = function (node, parent, rejectOnError) {
        return this.loadFromNodes([node], parent, rejectOnError);
    };

    prototype.loadFromText = function (value, parent, rejectOnError) {
        return this.loadFromNodes(this.getNodesFromText(value), parent, rejectOnError);
    }
})();

        (function () {
            var uid = 0;

            (function () {
    var prototype;
    var model;

    models.Area = function (data) {
        var self = this;

        self.uid = uid++;
        self.id = null;
        self.code = null;
        self.name = null;
        self.sort = null;

        api.object.configure(self, data);
    };

    model = models.Area;
    prototype = model.prototype;
})();            (function () {
    var prototype;
    var model;

    models.Font = function (data) {
        var self = this;

        self.uid = uid++;
        self.code = null;
        self.name = null;
        self.sort = null;
        self.family = null;
        self.style = null;

        api.object.configure(self, data);
    };

    model = models.Font;
    prototype = model.prototype;
})();            (function () {
    var prototype;
    var model;

    models.Layout = function (data) {
        var self = this;

        self.uid = uid++;
        self.code = null;
        self.name = null;
        self.picture = null;
        self.zones = [];

        api.object.configure(self, data, function (event) {
            var path = event.pathString;

            if (path === 'zones') {
                event.value = api.array.rebuild(event.value, function (index, data) {
                    return new models.layout.Zone(data);
                });
            }
        });
    };

    model = models.Layout;
    prototype = model.prototype;

    /**
     * Определяет, является ли компановка виртуальной
     * @returns {boolean}
     */
    prototype.isVirtual = function () {
        return this.code === null;
    };

    /**
     * Возвращает зону по коду или объекту.
     * @param code
     * @returns {Object}
     */
    prototype.getZone = function (code) {
        return api.array.find(code, this.zones, function (index, item, code) {
            return item.code === code;
        });
    }
})();            (function () {
    var prototype;
    var model;

    models.layout.Zone = function (data) {
        var self = this;

        self.uid = uid++;
        self.code = null;
        self.name = null;

        api.object.configure(self, data);
    };

    model = models.layout.Zone;
    prototype = model.prototype;
})();            (function () {
    var prototype;
    var model;

    models.Site = function (data) {
        var self = this;

        self.id = null;
        self.uid = uid++;
        self.active = null;
        self.name = null;
        self.directory = null;
        self.sort = null;

        api.object.configure(self, data);
    };

    model = models.Site;
    prototype = model.prototype;
})();            (function () {
    var prototype;
    var model;

    models.Template = function (data) {
        var self = this;

        self.id = null;
        self.uid = uid++;
        self.name = null;
        self.settings = {
            'containersHiddenShow': false,
            'containersStructureShow': true,
            'developmentMode': false,
            'siteId': null
        };

        self.layout = null;

        api.object.configure(self, data, function (event) {
            var path = event.pathString;

            if (path === 'layout') {
                if (api.isDeclared(event.value))
                    event.value = new models.Layout(event.value);
            }
        });
    };

    model = models.Template;
    prototype = model.prototype;
})();            (function () {
    var prototype;
    var model;

    models.Preset = function (data, group) {
        var self = this;

        self.uid = uid++;
        self.type = null;
        self.name = null;
        self.picture = null;
        self.sort = null;
        self.handler = null;
        self.configuration = null;

        Object.defineProperty(self, 'group', {
            'configurable': true,
            'enumerable': true,
            'get': function () {
                return group;
            },
            'set': function (value) {
                if (!(value instanceof models.preset.Group))
                    value = null;

                var index;

                if (group instanceof models.preset.Group) {
                    index = group.presets.indexOf(self);

                    if (index >= 0)
                        group.presets.splice(index, 1);
                }

                if (value instanceof models.preset.Group)
                    value.presets.push(self);

                group = value;
            }
        });

        api.object.configure(self, data, function (event) {
            if (event.path[0] === 'group')
                event.cancel();
        });

        self.group = group;
    };

    model = models.Preset;
    prototype = model.prototype;

    prototype.getConstructors = function () {
        return {
            'custom': null,
            'container': models.Container,
            'variator': models.elements.Variator,
            'component': models.elements.Component,
            'block': null,
            'widget': models.elements.Widget
        };
    };

    prototype.getConstructor = function () {
        var constructors = this.getConstructors();
        var constructor = constructors[this.getType()];

        if (api.isDeclared(constructor))
            return constructor;

        return null;
    };

    prototype.getTypes = function () {
        var types = [];

        api.each(this.getConstructors(), function (type, constructor) {
            types.push(type);
        });

        return types;
    };
    
    prototype.getType = function () {
        var types = this.getTypes();

        if (types.indexOf(this.type) === -1)
            return types[0];

        return this.type;
    };

    prototype.hasGroup = function () {
        return this.group !== null;
    };

    prototype.hasHandler = function () {
        return api.isFunction(this.handler);
    };

    prototype.handle = function (context, arguments) {
        if (this.hasHandler())
            this.handler.apply(context, arguments);
    };

    prototype.createElement = function (configuration) {
        var type = this.getType();
        var constructor;
        var model = null;
        var promiseResolve;
        var promiseReject;
        var promise = new Promise(function (resolve, reject) {
            promiseResolve = function () { resolve(model, configuration); };
            promiseReject = reject;
        });

        configuration = api.extend({}, this.configuration, configuration);

        if (type !== 'custom') {
            constructor = this.getConstructor();

            if (constructor) {
                model = new constructor(configuration);

                if (this.hasHandler()) {
                    this.handle(this, [
                        model,
                        configuration,
                        promiseResolve,
                        promiseReject
                    ]);
                } else {
                    promiseResolve();
                }
            } else if (this.hasHandler()) {
                this.handle(this, [
                    configuration,
                    function (result) { model = result; promiseResolve(); },
                    promiseReject
                ]);
            } else {
                promiseReject();
            }
        } else if (this.hasHandler()) {
            this.handle(this, [
                configuration,
                function (result) { model = result; promiseResolve(); },
                promiseReject
            ]);
        } else {
            promiseReject();
        }

        return promise;
    };
})();            (function () {
    var prototype;
    var model;

    models.preset.Group = function (data) {
        var self = this;

        self.uid = uid++;
        self.code = null;
        self.name = null;
        self.sort = null;
        self.presets = [];

        api.object.configure(self, data);
    };

    model = models.preset.Group;
    prototype = model.prototype;
})();            (function () {
    var prototype;
    var model;
    var build;
    var compile;

    build = function (script, arguments) {
        if (!api.isArray(arguments))
            arguments = [];

        if (api.isString(script) && script.length > 0)
            script = 'return ' + script;

        return eval('(function (' + arguments.join(', ') + ') {' + script + '})');
    };

    compile = function (widget, type) {
        var self = this;
        var mixins = [];
        var builder;
        var object;
        var template;
        var properties;

        if (!(widget instanceof models.elements.Widget))
            return null;

        template = self.getTemplate(widget.template);

        if (!template)
            return null;

        mixins.push({
            'created': function () {
                this.loadProperties();
                this.emitInitializeProperties();

                this.$nextTick(function () {
                    this.isInitialized = true;
                });
            }
        });

        properties = function () {
            return api.extend({}, properties.component(), properties.template());
        };

        builder = build(this.script, ['meta', 'template']);
        object = builder.call(self, {
            'type': type,
            'messages': api.extend({}, self.messages)
        }, template);

        if (api.isObject(object))
            mixins.push(object);

        object = builder.call(self, {
            'type': 'properties',
            'messages': api.extend({}, self.messages)
        }, template);

        if (api.isFunction(object)) {
            properties.component = object;
        } else {
            properties.component = function () {};
        }

        builder = build(template.script, ['meta']);
        object = builder.call(template, {
            'type': type,
            'messages': api.extend({}, template.messages)
        });

        if (api.isObject(object))
            mixins.push(object);

        object = builder.call(template, {
            'type': 'properties',
            'messages': api.extend({}, template.messages)
        });

        if (api.isFunction(object)) {
            properties.template = object;
        } else {
            properties.template = function () {};
        }

        mixins.push({
            'data': function () {
                return {
                    'data': null,
                    'isDataRefreshing': false,
                    'isInitialized': false,
                    'isPropertiesUpdating': false,
                    'properties': properties()
                };
            },
            'props': {
                'model': {
                    'type': models.elements.Widget,
                    'required': true
                }
            },
            'methods': {
                'emitInitializeProperties': function () {
                    this.$emit('initialize-properties', api.extend({}, this.properties));
                },
                'emitSaveProperties': function () {
                    this.$emit('save-properties', api.extend({}, this.properties));
                },
                'loadProperties': function () {
                    api.object.configure(
                        this.properties,
                        this.model.properties
                    );

                    this.properties = api.extend({}, this.properties);
                },
                'request': function (parameters, templated) {
                    return this.$root.request('widget.request', {
                        'code': self.getCode(),
                        'template': templated ? template.code : null,
                        'parameters': parameters,
                        'properties': this.properties
                    }, {
                        'environment': true
                    }).then(function (response) {
                        return response.data;
                    });
                },
                'requestData': function () {
                    return this.$root.request('widget.getData', {
                        'code': self.getCode(),
                        'template':template.code,
                        'properties': this.properties
                    }, {
                        'environment': true
                    }).then(function (response) {
                        return response.data;
                    });
                },
                'refreshData': function () {
                    var self = this;

                    self.isDataRefreshing = true;

                    return this.requestData().then(function (data) {
                        self.data = data;
                        self.isDataRefreshing = false;

                        return data;
                    }, function (reason) {
                        self.isDataRefreshing = false;

                        return reason;
                    });
                }
            },
            'watch': {
                'model.properties': {
                    'deep': true,
                    'handler': function () {
                        this.isPropertiesUpdating = true;
                        this.loadProperties();

                        this.$nextTick(function () {
                            this.isPropertiesUpdating = false;
                        });
                    }
                },
                'properties': {
                    'deep': true,
                    'handler': function () {
                        if (this.isInitialized && !this.isPropertiesUpdating)
                            this.emitSaveProperties();
                    }
                }
            }
        });

        mixins.push(Vue.compile(template[type]));

        return Vue.extend({
            'mixins': mixins
        });
    };

    models.Widget = function (data) {
        var self = this;

        self.namespace = null;
        self.id = null;
        self.uid = uid++;
        self.icon = null;
        self.name = null;
        self.script = null;
        self.messages = null;
        self.templates = [];

        api.object.configure(self, data, function (event) {
            if (event.path[0] === 'templates')
                event.cancel();
        });

        api.each(data.templates, function (index, data) {
            new models.widget.Template(data, self);
        });
    };

    model = models.Widget;
    prototype = model.prototype;

    prototype.getCode = function () {
        if (!this.namespace || !this.id)
            return null;

        return this.namespace + ':' + this.id;
    };

    prototype.getTemplate = function (code) {
        return api.array.find(code, this.templates, function (index, template) {
            return template.code === code;
        });
    };

    prototype.compileViewComponent = function (widget) {
        return compile.call(this, widget, 'view');
    };

    prototype.compileSettingsComponent = function (widget) {
        return compile.call(this, widget, 'settings');
    };
})();            (function () {
    var prototype;
    var model;

    models.widget.Template = function (data, widget) {
        var self = this;

        self.code = null;
        self.script = null;
        self.view = null;
        self.settings = null;
        self.messages = null;

        Object.defineProperty(self, 'widget', {
            'configurable': true,
            'enumerable': true,
            'get': function () {
                return widget;
            },
            'set': function (value) {
                if (!(value instanceof models.Widget))
                    value = null;

                var index;

                if (widget instanceof models.Widget) {
                    index = widget.templates.indexOf(self);

                    if (index >= 0)
                        widget.templates.splice(index, 1);
                }

                if (value instanceof models.Widget)
                    value.templates.push(self);

                widget = value;
            }
        });

        api.object.configure(self, data, function (event) {
            if (event.path[0] === 'widget')
                event.cancel();
        });

        self.widget = widget;
    };

    model = models.widget.Template;
    prototype = model.prototype;
})();            (function () {
    var prototype;
    var model;
    var properties = {};

    properties.color = function (self, name, property) {
        Object.defineProperty(self, name, {
            'configurable': true,
            'enumerable': true,
            'get': function () {
                var value = api.object.getValue(self, property);

                if (!api.isDeclared(value))
                    return '#000000';

                return value;
            },
            'set': function (value) {
                if (api.isEmpty(value) || !api.isString(value))
                    api.object.setValue(this, property, null);

                api.object.setValue(this, property, value);
            }
        });
    };

    properties.number = function (self, name, property) {
        Object.defineProperty(self, name, {
            'configurable': true,
            'enumerable': true,
            'get': function () {
                var value = api.object.getValue(self, property);

                if (!api.isDeclared(value))
                    return 0;

                return value;
            },
            'set': function (value) {
                if (!api.isNumber(value))
                    api.object.setValue(this, property, null);

                api.object.setValue(this, property, value);
            }
        });
    };

    models.Container = function (data, parent) {
        var self = this;

        if (!api.isObject(data))
            data = {};

        self.id = null;
        self.uid = uid++;
        self.code = null;
        self.type = 'normal';
        self.display = true;
        self.order = null;
        self.script = null;
        self.properties = {};
        self.element = null;
        self.containers = [];
        self.condition = null;
        self.zone = null;

        Object.defineProperty(self, 'parent', {
            'configurable': true,
            'enumerable': true,
            'get': function () {
                return parent;
            },
            'set': function (value) {
                if (
                    !(value instanceof models.Container) &&
                    !(value instanceof models.Element)
                ) value = null;

                var index;

                if (parent instanceof models.Container) {
                    index = parent.containers.indexOf(self);

                    if (index >= 0)
                        parent.containers.splice(index, 1);
                } else if (parent instanceof models.Element) {
                    if (parent.canStoreContainer())
                        parent.container = null;
                }

                if (value instanceof models.Container) {
                    value.containers.push(self);
                } else if (value instanceof models.Element) {
                    if (value.canStoreContainer()) {
                        value.container = self;
                    } else {
                        value = null;
                    }
                }

                parent = value;
            }
        });

        self.parent = parent;
        self.properties.id = null;
        self.properties.class = null;
        self.properties.grid = {
            'show': false,
            'type': 'none',
            'width': 0,
            'height': 0
        };

        api.each(self.getStyleProperties(), function (code, property) {
            if (
                property.type === 'float' ||
                property.type === 'opacity'
            ) {
                self.properties[code] = null;
            } else if (property.type === 'background') {
                self.properties[code] = {
                    'color': null,
                    'image': {
                        'url': null
                    },
                    'repeat': null,
                    'size': {
                        'type': null,
                        'width': {
                            'value': null,
                            'measure': property.measures[0]
                        },
                        'height': {
                            'value': null,
                            'measure': property.measures[0]
                        }
                    },
                    'position': {
                        'top': {
                            'value': null,
                            'measure': property.measures[0]
                        },
                        'left': {
                            'value': null,
                            'measure': property.measures[0]
                        }
                    }
                };
            } else if (
                property.type === 'side' ||
                property.type === 'size'
            ) {
                self.properties[code] = {
                    'value': null,
                    'measure': property.measures[0]
                };

                if (property.type === 'size')
                    api.each(['min', 'max'], function (index, part) {
                        self.properties[code][part] = {
                            'value': null,
                            'measure': property.measures[0]
                        };
                    });
            } else if (property.type === 'indent') {
                self.properties[code] = {
                    'value': null,
                    'measure': property.measures[0]
                };

                if (code === 'margin')
                    self.properties[code].isAuto = false;

                api.each(['top', 'right', 'bottom', 'left'], function (index, part) {
                    self.properties[code][part] = {
                        'value': null,
                        'measure': property.measures[0]
                    };

                    if (code === 'margin')
                        self.properties[code][part].isAuto = false;
                });
            } else if (property.type === 'border') {
                self.properties[code] = {
                    'width': {
                        'value': null,
                        'measure': property.width.measures[0]
                    },
                    'color': null,
                    'style': null,
                    'radius': {
                        'value': null,
                        'measure': property.radius.measures[0]
                    }
                };

                api.each(['top', 'right', 'bottom', 'left'], function (index, part) {
                    self.properties[code][part] = {
                        'width': {
                            'value': null,
                            'measure': property.width.measures[0]
                        },
                        'color': {
                            'value': null
                        },
                        'style': {
                            'value': null
                        },
                        'radius': {
                            'value': null,
                            'measure': property.radius.measures[0]
                        }
                    };
                });
            } else if (property.type === 'overflow') {
                self.properties[code] = {
                    'value': null,
                    'x': {
                        'value': null
                    },
                    'y': {
                        'value': null
                    }
                }
            } else if (property.type === 'text') {
                self.properties[code] = {
                    'font': null,
                    'size': {
                        'value': null,
                        'measure': property.size.measures[0]
                    },
                    'color': null,
                    'letterSpacing': {
                        'value': null,
                        'measure': property.letterSpacing.measures[0]
                    },
                    'lineHeight': {
                        'value': null,
                        'measure': property.lineHeight.measures[0]
                    },
                    'uppercase': false
                };
            }
        });

        api.object.configure(self, data, function (event) {
            if (['element', 'containers', 'parent'].indexOf(event.path[0]) >= 0) {
                event.cancel();
            } else if (event.path[0] === 'condition') {
                event.value = new models.container.conditions.Group(event.value);
            } else if (event.path[0] === 'properties') {
                if (
                    api.isObject(event.value) ||
                    api.isString(event.value) && event.value.length === 0
                ) event.cancel();
            }
        });

        Object.defineProperty(self, 'propertyOpacity', {
            'configurable': true,
            'enumerable': true,
            'get': function () {
                var value = self.properties.opacity;

                if (!api.isDeclared(value))
                    return 0;

                return api.toInteger((100 - (value * 100)).toFixed(0));
            },
            'set': function (value) {
                if (api.isDeclared(value) && value !== 0) {
                    if (value < 1)
                        value = 1;

                    if (value > 100)
                        value = 100;

                    self.properties.opacity = api.toFloat(((100 - value) / 100).toFixed(2));
                } else {
                    self.properties.opacity = null;
                }
            }
        });

        properties.color(self, 'propertyBackgroundColor', ['properties', 'background', 'color']);
        properties.color(self, 'propertyBorderColor', ['properties', 'border', 'color']);
        properties.color(self, 'propertyTextColor', ['properties', 'text', 'color']);
        properties.number(self, 'propertyBorderRadiusValue', ['properties', 'border', 'radius', 'value']);
        properties.number(self, 'propertyBorderTopRadiusValue', ['properties', 'border', 'top', 'radius', 'value']);
        properties.number(self, 'propertyBorderRightRadiusValue', ['properties', 'border', 'right', 'radius', 'value']);
        properties.number(self, 'propertyBorderBottomRadiusValue', ['properties', 'border', 'bottom', 'radius', 'value']);
        properties.number(self, 'propertyBorderLeftRadiusValue', ['properties', 'border', 'left', 'radius', 'value']);

        if (api.isObject(data.area)) {
            new models.elements.Area(data.area, self);
        } else if (api.isObject(data.block)) {
            new models.elements.Block(data.block, self);
        } else if (api.isObject(data.component)) {
            new models.elements.Component(data.component, self);
        } else if (api.isObject(data.variator)) {
            new models.elements.Variator(data.variator, self);
        } else if (api.isObject(data.widget)) {
            new models.elements.Widget(data.widget, self);
        } else {
            api.each(data.containers, function (index, data) {
                new model(data, self);
            });
        }
    };

    model = models.Container;
    prototype = model.prototype;

    /** Сохраняет контейнер */
    prototype.save = function (identified) {
        var self = this;
        var element;
        var result = {};

        result.id = null;
        result.code = null;

        if (identified) {
            result.id = self.id;
            result.code = self.code;
        }

        result.type = self.type;
        result.display = self.display;
        result.order = self.order;
        result.condition = null;
        result.script = self.script;
        result.properties = self.getNormalizedProperties();
        result.area = null;
        result.component = null;
        result.widget = null;
        result.block = null;
        result.variator = null;
        result.containers = [];
        result.zone = self.zone;

        if (self.condition instanceof models.container.conditions.Group)
            result.condition = self.condition.save();

        if (self.hasElement()) {
            element = self.element.save(identified);

            if (self.hasArea()) {
                result.area = element;
            } else if (self.hasBlock()) {
                result.block = element;
            } else if (self.hasComponent()) {
                result.component = element;
            } else if (self.hasVariator()) {
                result.variator = element;
            } else if (self.hasWidget()) {
                result.widget = element;
            }
        } else {
            api.each(self.containers, function (index, container) {
                result.containers.push(container.save(identified));
            });
        }

        return result;
    };

    /** Клонирует контейнер */
    prototype.clone = function () {
        return new model(this.save(false));
    };

    /** Проверяет возможность вставки контейнера */
    prototype.canPasteContainer = function (container) {
        var self = this;
        var result = false;

        if (!(container instanceof model))
            return result;

        result = self.hasArea() || self.hasVariator() || !self.hasElement();

        if (result)
            result = self !== container;

        if (result)
            this.eachParent(function (index, parent) {
                result = parent !== container;

                if (!result)
                    return false;
            });

        if (result && (self.hasArea() || self.isInAreaRoot())) {
            result = !container.hasArea();

            if (result)
                container.eachContainer(function (index, container) {
                    result = !container.hasArea();

                    if (!result)
                        return false;
                });
        }

        return result;
    };

    /** Осущевствляет вставку контейнера */
    prototype.pasteContainer = function (container, order) {
        var parent;

        if (!this.canPasteContainer(container))
            return false;

        if (this.hasArea()) {
            if (!this.element.hasContainer())
                return false;

            parent = this.element.container;
        } else if (this.hasVariator()) {
            if (!this.element.hasVariant() || !this.element.getVariant().hasContainer())
                return false;

            parent = this.element.getVariant().container;
        } else if (this.hasElement()) {
            return false;
        } else {
            parent = this;
        }

        container.parent = parent;
        container.order = order;
        container.parent.updateContainersOrder();

        return true;
    };

    /** Идет по всем контейнерам рекурсивно */
    (function () {
        var handler;

        handler = function (parent, containers, callback) {
            var result;

            api.each(containers, function (index, container) {
                var containers = null;

                result = callback(index, container, parent);

                if (result === false)
                    return false;

                if (container.hasElement()) {
                    if (container.hasArea()) {
                        if (container.element.hasContainer())
                            containers = [container.element.container];
                    } else if (container.hasVariator()) {
                        containers = [];

                        api.each(container.element.getSortedVariants(), function (index, variant) {
                            if (variant.hasContainer())
                                containers.push(variant.container);
                        });

                        if (containers.left === 0)
                            containers = null;
                    }
                } else if (container.hasContainers()) {
                    containers = container.getSortedContainers();
                }

                if (containers !== null)
                    result = handler(container, containers, callback);

                return result;
            });

            return result;
        };

        prototype.eachContainer = function (callback) {
            if (api.isFunction(callback))
                handler(this, this.getChildContainers(), callback)
        };
    })();

    /** Делает контейнер выше по порядку */
    prototype.orderUp = function () {
        if (this.isInContainer()) {
            this.order = this.order - 1.5;
            this.parent.updateContainersOrder();
            return true;
        }

        return false;
    };

    /** Делает контейнер ниже по порядку */
    prototype.orderDown = function () {
        if (this.isInContainer()) {
            this.order = this.order + 1.5;
            this.parent.updateContainersOrder();
            return true;
        }

        return false;
    };

    /** Обновляет порядок следования контейнеров */
    prototype.updateContainersOrder = function () {
        if (this.hasContainers()) {
            api.each(this.getSortedContainers(), function (index, container) {
                container.order = index;
            });
        }
    };

    /** Возвращает типы контейнеров */
    prototype.getTypes = function () {
        return [
            'normal',
            'absolute'
        ];
    };

    /** Возвращает тип контейнера */
    prototype.getType = function () {
        var types = this.getTypes();

        if (types.indexOf(this.type) === -1)
            return types[0];

        return this.type;
    };

    /** Возвращает нормализованные свойства */
    prototype.getNormalizedProperties = function () {
        var result = api.extend({}, this.properties);

        api.object.scan(result, function (event) {
            if (api.isString(event.value) && event.value.length === 0)
                event.value = null;
        });

        return result;
    };

    /** Возвращает список контейнеров в порядке сортировки */
    prototype.getSortedContainers = function () {
        var result = [];

        api.each(this.containers, function (index, container) {
            result.push(container);
        });

        result.sort(function (left, right) {
            if (!api.isDeclared(left.order) && !api.isDeclared(right.order)) {
                return 0;
            } else if (!api.isDeclared(left.order)) {
                return 1;
            } else if (!api.isDeclared(right.order)) {
                return -1;
            }

            return left.order - right.order;
        });

        return result;
    };

    /** Возвращает мета-информацию о свойствах стиля */
    prototype.getStyleProperties = function () {
        return {
            'float': {
                'type': 'float'
            },
            'opacity': {
                'type': 'opacity'
            },
            'background': {
                'type': 'background',
                'measures': ['px', 'cm', 'em', '%']
            },
            'text': {
                'type': 'text',
                'size': {
                    'measures': ['px', 'pt', '%', 'em']
                },
                'letterSpacing': {
                    'measures': ['px', 'pt', '%', 'em']
                },
                'lineHeight': {
                    'measures': ['px', 'pt', '%', 'em']
                }
            },
            'top': {
                'type': 'side',
                'measures': ['px', '%']
            },
            'right': {
                'type': 'side',
                'measures': ['px', '%']
            },
            'bottom': {
                'type': 'side',
                'measures': ['px', '%']
            },
            'left': {
                'type': 'side',
                'measures': ['px', '%']
            },
            'width': {
                'type': 'size',
                'measures': ['px', '%']
            },
            'height': {
                'type': 'size',
                'measures': ['px', '%']
            },
            'margin': {
                'type': 'indent',
                'measures': ['px', '%']
            },
            'padding': {
                'type': 'indent',
                'measures': ['px', '%']
            },
            'border': {
                'type': 'border',
                'width': {
                    'measures': ['px', 'em', 'cm']
                },
                'radius': {
                    'measures': ['px', '%']
                }
            },
            'overflow': {
                'type': 'overflow'
            }
        };
    };

    /** Возвращает мета-информацию о свойстве стиля */
    prototype.getStyleProperty = function (name) {
        return this.getStyleProperties()[name];
    };

    /** Возвращает список групп условий отображения контейнера */
    prototype.getConditionTypes = function () {
        return [
            'group',
            'path',
            'match',
            'expression',
            'parameter.get',
            'parameter.page',
            'parameter.template',
            'site'
        ];
    };

    /** Возможность конвертации контейнера */
    prototype.isConvertable = function () {
        if (!this.hasElement())
            return true;

        return this.hasArea() || this.hasVariator();
    };

    /** Преобразует контейнер в зону синхронизации */
    prototype.convertToArea = function (area) {
        var self = this;

        if (!(area instanceof models.elements.Area))
            return false;

        if (self.hasElement() && !self.convertToSimple())
            return false;

        api.each(self.getSortedContainers(), function (index, container) {
            container.parent = null;
        });

        area.parent = self;

        return true;
    };

    /** Преобразует контейнер в вариативный контейнер */
    prototype.convertToVariator = function () {
        var self = this;
        var element;

        if (self.hasElement() && !self.convertToSimple())
            return false;

        element = new models.elements.Variator(null, self);

        api.each(self.getSortedContainers(), function (index, container) {
            var variant = new models.elements.Variant(null, element);
            var parent = new models.Container();

            variant.order = index;
            parent.parent = variant;
            container.parent = parent;
        });

        element.updateVariantsOrder();

        if (element.variants.length > 0)
            element.setVariant(element.variants[0]);

        element.parent = self;

        return true;
    };

    /** Преобразует контейнер в обычный */
    prototype.convertToSimple = function () {
        var self = this;
        var element;
        var order;

        if (!self.hasElement())
            return true;

        if (self.hasArea()) {
            element = self.element;
            element.parent = null;

            if (element.hasContainer()) {
                api.each(element.container.containers, function (index, container) {
                    container = container.clone();
                    container.order = index;
                    container.parent = self;
                });
            }

            self.updateContainersOrder();

            return true;
        } else if (self.hasVariator()) {
            element = self.element;
            element.parent = null;
            order = 0;

            api.each(element.getSortedVariants(), function (index, variant) {
                if (variant.hasContainer()) {
                    api.each(variant.container.containers, function (index, container) {
                        container.order = order;
                        container.parent = self;
                        order++;
                    });
                }
            });

            self.updateContainersOrder();

            return true;
        }

        return false;
    };

    /** Идет по всем родителям рекурсивно */
    prototype.eachParent = function (callback) {
        var parent = this.parent;
        var index = 0;

        if (!api.isFunction(callback))
            return;

        while (parent !== null) {
            if (callback.call(this, index, parent) === false)
                break;

            index++;
            parent = parent.parent;
        }
    };

    /** Возвращает всех родителей */
    prototype.getParents = function () {
        var result = [];

        this.eachParent(function (index, parent) {
            result.push(parent);
        });

        return result;
    };

    /** Возвращает привязанность к родителю */
    prototype.hasParent = function (value) {
        var result = false;

        this.eachParent(function (index, parent) {
            result = parent === value;

            if (result)
                return false;
        });

        return result;
    };

    /** Возвращает родительский контейнер */
    prototype.getParentContainer = function () {
        var parent = this.parent;

        while (parent !== null) {
            if (parent instanceof model)
                return parent;

            parent = parent.parent;
        }

        return null;
    };

    /** Возвращает наличие родительского контейнера */
    prototype.hasParentContainer = function () {
        return this.getParentContainer() !== null;
    };

    prototype.getChildContainers = function () {
        var result = [];

        if (this.hasElement()) {
            if (this.element instanceof models.elements.Area && this.element.hasContainer())
                result = this.element.container.getSortedContainers();
            else if (this.element instanceof models.elements.Variator && this.element.hasVariant() && this.element.getVariant().hasContainer())
                result = this.element.getVariant().container.getSortedContainers();
        } else {
            result = this.getSortedContainers();
        }

        return result;
    };

    /** Возвращает наличие элемента в контейнере */
    prototype.hasElement = function () {
        return this.element instanceof models.Element;
    };

    /** Возвращает наличие зоны синхронизации в контейнере */
    prototype.hasArea = function () {
        return this.element instanceof models.elements.Area;
    };

    /** Возвращает наличие блока в контейнере */
    prototype.hasBlock = function () {
        return this.element instanceof models.elements.Block;
    };

    /** Возвращает наличие компонента в контейнере */
    prototype.hasComponent = function () {
        return this.element instanceof models.elements.Component;
    };

    /** Возвращает наличие вариатора в контейнере */
    prototype.hasVariator = function () {
        return this.element instanceof models.elements.Variator;
    };

    /** Возвращает наличие виджета в контейнере */
    prototype.hasWidget = function () {
        return this.element instanceof models.elements.Widget;
    };

    /** Возвращает наличие контейнеров в контейнере  */
    prototype.hasContainers = function () {
        return this.containers.length > 0;
    };

    /** Контейнер является корневым */
    prototype.isRoot = function () {
        return this.parent === null;
    };

    /** Контейнер находится в корневом контейнере */
    prototype.isInRoot = function () {
        return this.isInContainer() && this.parent.isRoot();
    };

    /** Контейнер находится в контейнере */
    prototype.isInContainer = function () {
        return this.parent !== null && this.parent instanceof models.Container;
    };

    /** Контейнер находится в элементе */
    prototype.isInElement = function () {
        return this.parent !== null && this.parent instanceof models.Element;
    };

    /** Контейнер находится в зоне синхронизации */
    prototype.isInArea = function () {
        return this.parent !== null && this.parent instanceof models.elements.Area;
    };

    /** Возвращает зону синхронизации в которую вложен контейнер */
    prototype.getAreaRoot = function () {
        var result = null;

        this.eachParent(function (index, parent) {
            if (parent instanceof models.elements.Area) {
                result = parent;
                return false;
            }
        });

        return result;
    };

    /** Контейнер вложен в зону синхронизации */
    prototype.isInAreaRoot = function () {
        return this.getAreaRoot() !== null;
    };

    /** Контейнер находится в варианте вариатора */
    prototype.isInVariatorVariant = function () {
        return this.parent !== null && this.parent instanceof models.elements.Variant;
    }
})();            (function () {
    var model;
    var prototype;

    models.container.Condition = function (data, parent) {
        var self = this;

        self.uid = uid++;

        Object.defineProperty(self, 'parent', {
            'configurable': true,
            'enumerable': true,
            'get': function () {
                return parent;
            },
            'set': function (value) {
                if (!(value instanceof models.container.conditions.Group))
                    value = null;

                var index;

                if (parent instanceof models.container.conditions.Group) {
                    index = parent.conditions.indexOf(self);

                    if (index >= 0)
                        parent.conditions.splice(index, 1);
                }

                if (value instanceof models.container.conditions.Group)
                    value.conditions.push(self);

                parent = value;
            }
        });

        self.parent = parent;
    };

    model = models.container.Condition;
    prototype = model.prototype;

    /** Возвращает всех родителей */
    prototype.getParents = function () {
        var result = [];
        var parent = this.parent;

        while (parent !== null) {
            result.push(parent);
            parent = parent.parent;
        }

        return result;
    };

    /** Возвращает привязанность к родителю */
    prototype.hasParent = function (value) {
        var parent = this.parent;

        while (parent !== null) {
            if (parent === value)
                return true;

            parent = parent.parent;
        }

        return false;
    };

    /** Возвращает уровень */
    prototype.getLevel = function () {
        return this.getParents().length;
    };
})();            (function () {
    var model;
    var prototype;
    var extend = models.container.Condition;

    models.container.conditions.Condition = function (data, parent) {
        var self = this;

        if (!api.isObject(data))
            data = {};

        self.type = null;
        self.result = true;
        self.value = null;

        if (data.type === 'match') {
            self.match = self.getMatch();
        } else if (
            data.type === 'parameter.get' ||
            data.type === 'parameter.page' ||
            data.type === 'parameter.template'
        ) {
            self.key = null;

            if (data.type === 'parameter.page' || data.type === 'parameter.template')
                self.logic = self.getLogic();
        }

        extend.call(self, data, parent);

        api.object.configure(self, data, function (event) {
            if (event.path[0] === 'parent')
                event.cancel();
        });
    };

    model = models.container.conditions.Condition;
    model.prototype = Object.create(extend.prototype);
    prototype = model.prototype;
    prototype.constructor = model;

    /** Сохраняет условие */
    prototype.save = function () {
        var self = this;
        var result = {};

        result.type = self.getType();
        result.result = self.result;
        result.value = self.value;

        if (self.type === 'match') {
            result.match = self.getMatch();
        } else if (
            self.type === 'parameter.get' ||
            self.type === 'parameter.page' ||
            self.type === 'parameter.template'
        ) {
            result.key = self.key;

            if (self.type === 'parameter.page' || self.type === 'parameter.template')
                result.logic = self.getLogic();
        }

        return result;
    };

    prototype.getTypes = function () {
        return [
            'path',
            'match',
            'parameter.get',
            'parameter.page',
            'parameter.template',
            'expression',
            'site'
        ];
    };

    prototype.getType = function () {
        var types = this.getTypes();

        if (types.indexOf(this.type) === -1)
            return types[0];

        return this.type;
    };

    prototype.getMatches = function () {
        return [
            'url',
            'scheme',
            'host',
            'path',
            'query'
        ];
    };

    prototype.getMatch = function () {
        var matches = this.getMatches();

        if (matches.indexOf(this.match) === -1)
            return matches[0];

        return this.match;
    };

    prototype.getLogics = function () {
        return [
            '=',
            '!',
            '>',
            '>=',
            '<',
            '<='
        ];
    };

    prototype.getLogic = function () {
        var logics = this.getLogics();

        if (logics.indexOf(this.logic) === -1)
            return logics[0];

        return this.logic;
    };
})();            (function () {
    var model;
    var prototype;
    var extend = models.container.Condition;

    models.container.conditions.Group = function (data, parent) {
        var self = this;

        if (!api.isObject(data))
            data = {};

        self.operator = 'and';
        self.result = true;
        self.conditions = [];
        extend.call(self, data, parent);

        api.object.configure(self, data, function (event) {
            if (event.path[0] === 'parent' || event.path[0] === 'conditions')
                event.cancel();
        });

        api.each(data.conditions, function (index, data) {
            if (data.type === 'group') {
                new model(data, self);
            } else {
                new models.container.conditions.Condition(data, self);
            }
        });
    };

    model = models.container.conditions.Group;
    model.prototype = Object.create(extend.prototype);
    prototype = model.prototype;
    prototype.constructor = model;

    /** Сохраняет группу условий */
    prototype.save = function () {
        var self = this;
        var result = {};

        result.type = 'group';
        result.operator = self.getOperator();
        result.result = self.result;
        result.conditions = [];

        api.each(self.conditions, function (index, condition) {
            result.conditions.push(condition.save());
        });

        return result;
    };

    /** Группа условий является корневой */
    prototype.isRoot = function () {
        return this.parent === null;
    };

    /** Идет по всем контейнерам рекурсивно */
    (function () {
        var handler;

        handler = function (parent, callback) {
            var result;

            api.each(parent.conditions, function (index, condition) {
                result = callback(index, condition, parent);

                if (result === false)
                    return false;

                if (condition instanceof model)
                    result = handler(condition, callback);

                return result;
            });

            return result;
        };

        prototype.eachCondition = function (callback) {
            if (api.isFunction(callback))
                handler(this, callback)
        };
    })();

    /** Возвращает порядковый номер группы в родителе */
    prototype.getOrder = function () {
        var self = this;
        var order = 0;

        if (self.parent !== null) {
            api.each(self.parent.conditions, function (index, condition) {
                if (condition instanceof model) {
                    if (condition === self)
                        return false;

                    order++;
                }
            });

            return order;
        }

        return null;
    };

    /** Возвращает список операторов */
    prototype.getOperators = function () {
        return [
            'and',
            'or'
        ];
    };

    /** Проверяет валидность оператора */
    prototype.getOperator = function () {
        var operators = this.getOperators();

        if (operators.indexOf(this.operator))
            return operators[0];

        return this.operator;
    }
})();            (function () {
    var prototype;
    var model;

    models.Element = function (data, parent) {
        var self = this;

        self.id = null;
        self.uid = uid++;

        if (!self.hasOwnProperty('parent')) {
            Object.defineProperty(self, 'parent', {
                'configurable': true,
                'enumerable': true,
                'get': function () {
                    return parent;
                },
                'set': function (value) {
                    if (!(value instanceof models.Container))
                        value = null;

                    if (parent)
                        parent.element = null;

                    if (value) {
                        if (value.hasElement())
                            value.element.parent = null;

                        value.element = self;
                    }

                    parent = value;
                }
            });
        }

        self.parent = parent;
    };

    model = models.Element;
    prototype = model.prototype;

    prototype.save = function (identified) {
        var self = this;
        var result = {};

        result.id = null;

        if (identified)
            result.id = self.id;

        return result;
    };

    prototype.canStoreContainer = function () {
        return false;
    };
})();            (function () {
    var prototype;
    var model;
    var extend = models.Element;

    models.elements.Area = function (data, parent) {
        var self = this;

        self.name = null;
        self.container = null;
        extend.call(self, data, parent);

        api.object.configure(self, data, function (event) {
            if (event.path[0] === 'parent') {
                event.cancel();
            } else if (event.path[0] === 'container') {
                event.cancel();
                new models.Container(event.value, self);
            }
        });
    };

    model = models.elements.Area;
    model.prototype = Object.create(extend.prototype);
    prototype = model.prototype;
    prototype.constructor = model;

    prototype.save = function (identified) {
        var self = this;
        var prototype = Object.getPrototypeOf(Object.getPrototypeOf(self));

        identified = true;

        var result = prototype.save.call(self, identified);

        result.name = self.name;
        result.container = null;

        if (self.hasContainer())
            result.container = self.container.save(identified);

        return result;
    };

    prototype.hasContainer = function () {
        return this.container instanceof models.Container;
    };

    prototype.canStoreContainer = function () {
        return true;
    }
})();            (function () {
    var prototype;
    var model;
    var extend = models.Element;

    models.elements.Block = function (data, parent) {
        var self = this;

        self.id = null;
        self.name = null;

        self.content = null;
        extend.call(self, data, parent);

        api.object.configure(self, data, function (event) {
            if (['parent', 'content'].indexOf(event.path[0]) >= 0)
                event.cancel();
        });
    };

    model = models.elements.Block;
    model.prototype = Object.create(extend.prototype);
    prototype = model.prototype;
    prototype.constructor = model;

    prototype.save = function (identified) {
        var self = this;
        var prototype = Object.getPrototypeOf(Object.getPrototypeOf(self));
        var result = prototype.save.call(self, true);

        result.name = self.name;

        return result;
    }
})();            (function () {
    var prototype;
    var model;
    var extend = models.Element;

    models.elements.Component = function (data, parent) {
        var self = this;

        self.code = null;
        self.template = null;
        self.properties = null;
        self.data = {
            'name': null,
            'sort': null
        };

        self.content = null;
        extend.call(self, data, parent);

        api.object.configure(self, data, function (event) {
            if (['parent', 'data', 'content'].indexOf(event.path[0]) >= 0) {
                event.cancel();
            } else if (event.path[0] === 'properties') {
                if (!api.isObject(event.value))
                    event.value = {};
            }
        });
    };

    model = models.elements.Component;
    model.prototype = Object.create(extend.prototype);
    prototype = model.prototype;
    prototype.constructor = model;

    prototype.save = function (identified) {
        var self = this;
        var prototype = Object.getPrototypeOf(Object.getPrototypeOf(self));
        var result = prototype.save.call(self, identified);

        result.code = self.code;
        result.template = self.template;
        result.properties = api.extend({}, self.properties);

        return result;
    }
})();            (function () {
    var prototype;
    var model;
    var extend = models.Element;

    models.elements.Variator = function (data, parent) {
        var self = this;

        self.variant = null;
        self.variants = [];
        extend.call(self, data, parent);

        api.object.configure(self, data, function (event) {
            if (event.path[0] === 'parent') {
                event.cancel();
            } else if (event.path[0] === 'variants') {
                event.cancel();

                api.each(event.value, function (index, data) {
                    new models.elements.Variant(data, self);
                });
            }
        });
    };

    model = models.elements.Variator;
    model.prototype = Object.create(extend.prototype);
    prototype = model.prototype;
    prototype.constructor = model;

    prototype.save = function (identified) {
        var self = this;
        var prototype = Object.getPrototypeOf(Object.getPrototypeOf(self));
        var result = prototype.save.call(self, identified);

        result.variant = self.variant;
        result.variants = [];

        api.each(self.variants, function (index, variant) {
            result.variants.push(variant.save(identified));
        });

        return result;
    };

    prototype.updateVariantsOrder = function () {
        api.each(this.getSortedVariants(), function (index, variant) {
            variant.order = index;
        });
    };

    prototype.getSortedVariants = function () {
        var result = [];

        api.each(this.variants, function (index, container) {
            result.push(container);
        });

        result.sort(function (left, right) {
            if (!api.isDeclared(left.order) && !api.isDeclared(right.order)) {
                return 0;
            } else if (!api.isDeclared(left.order)) {
                return 1;
            } else if (!api.isDeclared(right.order)) {
                return -1;
            }

            return left.order - right.order;
        });

        return result;
    };

    prototype.createVariant = function () {
        var self = this;
        var variant = new models.elements.Variant();

        variant.parent = self;

        return variant;
    };

    prototype.getVariant = function () {
        var self = this;

        if (self.variant < 0 || self.variants.length <= self.variant)
            return null;

        return self.variants[self.variant];
    };

    prototype.setVariant = function (variant) {
        var self = this;
        var index = self.variants.indexOf(variant);

        if (index >= 0) {
            self.variant = index;
        } else {
            self.variant = -1;
        }
    };

    prototype.hasVariant = function () {
        return this.getVariant() instanceof models.elements.Variant;
    }
})();            (function () {
    var prototype;
    var model;
    var extend = models.Element;

    models.elements.Variant = function (data, parent) {
        var self = this;

        Object.defineProperty(self, 'parent', {
            'configurable': true,
            'enumerable': true,
            'get': function () {
                return parent;
            },
            'set': function (value) {
                if (!(value instanceof models.elements.Variator))
                    value = null;

                var index;

                if (parent instanceof models.elements.Variator) {
                    index = parent.variants.indexOf(self);

                    if (index >= 0)
                        parent.variants.splice(index, 1);
                }

                if (value)
                    value.variants.push(self);

                parent = value;
            }
        });

        self.code = null;
        self.name = null;
        self.order = null;
        self.container = null;
        extend.call(self, data, parent);

        api.object.configure(self, data, function (event) {
            if (event.path[0] === 'parent') {
                event.cancel();
            } else if (event.path[0] === 'container') {
                event.cancel();
                new models.Container(event.value, self);
            }
        });
    };

    model = models.elements.Variant;
    model.prototype = Object.create(extend.prototype);
    prototype = model.prototype;
    prototype.constructor = model;

    prototype.save = function (identified) {
        var self = this;
        var prototype = Object.getPrototypeOf(Object.getPrototypeOf(self));
        var result = prototype.save.call(self, identified);

        result.code = null;

        if (identified)
            result.code = self.code;

        result.name = self.name;
        result.order = self.order;
        result.container = null;

        if (self.hasContainer())
            result.container = self.container.save(identified);

        return result;
    };

    prototype.hasContainer = function () {
        return this.container instanceof models.Container;
    };

    prototype.canStoreContainer = function () {
        return true;
    }
})();            (function () {
    var prototype;
    var model;
    var extend = models.Element;

    models.elements.Widget = function (data, parent) {
        var self = this;

        self.code = null;
        self.template = null;
        self.properties = null;

        self.component = null;
        extend.call(self, data, parent);

        api.object.configure(self, data, function (event) {
            if (['parent', 'component'].indexOf(event.path[0]) >= 0)
                event.cancel();
        });
    };

    model = models.elements.Widget;
    model.prototype = Object.create(extend.prototype);
    prototype = model.prototype;
    prototype.constructor = model;

    prototype.getModel = function () {
        return null;
    };

    prototype.save = function (identified) {
        var self = this;
        var prototype = Object.getPrototypeOf(Object.getPrototypeOf(self));
        var result = prototype.save.call(self, identified);

        result.code = self.code;
        result.template = self.template;
        result.properties = api.extend({}, self.properties);

        return result;
    }
})();
            models.elements.Block.prototype.clone = function () {
                var self = this;
                var id = self.id;

                self.id = null;
                self.name = null;
                self.content = null;

                application.requestBlockCloning(id).then(function (response) {
                    self.id = response.id;
                    self.name = response.name;
                }, function () {
                    self.parent = null;
                });
            };

            models.Container.prototype.clone = (function (method) {
                return function () {
                    var result = method.apply(this, arguments);

                    if (result.hasBlock() && !result.isInAreaRoot()) {
                        result.element.clone();
                    } else {
                        result.eachContainer(function (index, container) {
                            if (container.hasBlock() && !container.isInAreaRoot())
                                container.element.clone();
                        });
                    }

                    if (result.hasArea())
                        result.convertToSimple();

                    result.eachContainer(function (index, container) {
                        if (container.hasArea())
                            container.convertToSimple();
                    });

                    return result;
                }
            })(models.Container.prototype.clone);
        })();

        application = (function () {var components = {};var mixins = [];var loader = {'extend': function (part) { mixins.push(part); },'extendComponents': function (name, component) { component.name = name; component.components = components; components[name] = component; },'compose': function () {return {'components': components,'mixins': mixins};}};(function (loader) {var meta = {'name': 'actions', 'data': 1, 'properties': [], 'messages': []};var module = (function () {
    var requestQueries = [];

    return {
        'computed': {
            'environment': function () {
                return {
                    'site': this.site ? this.site.id : null,
                    'directory': this.site ? this.site.directory : null,
                    'template': this.code
                };
            }
        },
        'data': {
            'settings': {
                'requestQueriesCount': 0,
                'requestQueriesInterval': 0
            }
        },
        'methods': {
            'request': function (action, data, options) {
                var self = this;
                var query;
                var promise;
                var promiseResolve;
                var promiseReject;
                var send;

                if (!api.isDeclared(action))
                    return;

                promise = new Promise(function (resolve, reject) {
                    promiseResolve = resolve;
                    promiseReject = reject;
                }).then(function (data) {
                    requestQueries.splice(requestQueries.indexOf(promise), 1);

                    return data;
                }, function (reason) {
                    requestQueries.splice(requestQueries.indexOf(promise), 1);

                    return reason;
                });

                options = api.extend({
                    'responseType': 'json',
                    'environment': false
                }, options, {
                    'method': 'post',
                    'url': location.pathname,
                    'data': null,
                    'headers': {
                        'X-Requested-With': 'XMLHttpRequest',
                        'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8'
                    },
                    'transformResponse': [function (data) {

                        if (typeof data === 'string') {
                            var t = data.trim();

                            if (t.length > 0 && (t[0] === '{' || t[0] === '[')) {
                                try {
                                    data = JSON.parse(t);
                                } catch (e) {
                                    console.warn('JSON parse error', e);
                                }
                            }
                        }

                        if (options.responseType === 'json') {
                            data = api.extend({
                                'status': 'error'
                            }, data);

                            if (data.status === 'error') {
                                if (!api.isDeclared(data.code))
                                    data.code = 'badRequest';

                                if (!api.isDeclared(data.message))
                                    data.message = 'Bad request';
                            }

                            if (!api.isDeclared(data.data))
                                data.data = null;
                        }

                        return data;
                    }]
                });

                if (location.search.length > 0) {
                    query = Qs.parse(location.search.substr(1));
                } else {
                    query = {};
                }

                if (!FormData || !(data instanceof FormData)) {
                    data = api.extend({}, data, {
                        'action': action
                    });

                    if (options.environment)
                        data['environment'] = this.environment;

                    options.data = Qs.stringify(data);
                } else {
                    data.append('action', action);

                    api.each(this.environment, function (key, value) {
                        data.append('environment[' + key + ']', value);
                    });

                    options.data = data;
                }

                query = Qs.stringify(query);

                if (query.length > 0)
                    options.url += '?' + query;

                send = function () {
                    if (self.settings.requestQueriesCount === 0 || requestQueries.length < self.settings.requestQueriesCount) {
                        requestQueries.push(promise);

                        axios(options).then(function (response) {
                            var data = response.data;

                            if (options.responseType === 'json') {
                                if (data.status === 'success') {
                                    promiseResolve(data);
                                } else {
                                    if (api.isDeclared(data.code)) {
                                        console.error('Error occurred during request witch code "' + data.code + '"');
                                    } else {
                                        console.error('Error occurred during request');
                                    }

                                    if (api.isDeclared(data.message))
                                        console.error(data.message);

                                    promiseReject(data);
                                }
                            } else {
                                promiseResolve(data);
                            }
                        }).catch(function (error) {
                            console.error('Error occurred during request');
                            console.log(error);

                            promiseReject({
                                'status': 'error',
                                'code': 'networkError',
                                'message': 'Network error',
                                'data': error
                            });
                        });
                    } else {
                        Promise.race(requestQueries).then(function (data) {
                            setTimeout(function () {
                                send();
                            }, self.settings.requestQueriesInterval);

                            return data;
                        }, function (reason) {
                            setTimeout(function () {
                                send();
                            }, self.settings.requestQueriesInterval);

                            return reason;
                        });
                    }
                };

                send();

                return promise;
            }
        }
    }
})();;loader(module);})(loader.extend);(function (loader) {var meta = {'name': 'areas', 'data': 1, 'properties': [], 'messages': []};var module = (function () {
    return {
        'computed': {
            'availableAreas': function () {
                var self = this;
                var result = [];

                api.each(self.areas, function (index, area) {
                    if (self.isAreaAvailable(area))
                        result.push(area);
                });

                return result;
            }
        },
        'data': {
            'areas': []
        },
        'methods': {
            'isAreaAvailable': function (area) {
                var self = this;
                var found = false;

                if (!(area instanceof models.Area) && !(area instanceof models.elements.Area))
                    return false;

                api.each(self.containers, function (index, container) {
                    container.eachContainer(function (index, container, parent) {
                        if (container.hasArea()) {
                            found = container.element.id === area.id;

                            if (found)
                                return false;
                        }
                    });

                    if (found)
                        return false;
                });

                return !found;
            },
            'refreshAreas': function () {
                var self = this;

                return this.requestAreas().then(function (response) {
                    self.areas = response;
                });
            },
            'requestAreas': function () {
                return this.request('area.getList').then(function (response) {
                    return api.array.rebuild(response.data, function (index, data) {
                        return new models.Area(data);
                    });
                });
            }
        }
    }
})();
;loader(module);})(loader.extend);(function (loader) {var meta = {'name': 'blocks', 'data': 1, 'properties': [], 'messages': []};var module = (function () {
    return {
        'methods': {
            'requestBlockContent': function (id) {
                return this.request('block.getContent', {
                    'id': id
                }, {
                    'environment': true,
                    'responseType': 'text'
                });
            },
            'requestBlockCloning': function (id) {
                return this.request('block.clone', {
                    'id': id
                }).then(function (response) {
                    return new models.elements.Block(response.data);
                });
            },
            'requestBlockConverting': function (id, code, name) {
                return this.request('block.convert', {
                    'id': id,
                    'code': code,
                    'name': name
                }).then(function (response) {
                    return response.data;
                });
            },
            'requestBlockCreating': function (code) {
                return this.request('block.create', {
                    'code': code
                }).then(function (response) {
                    return new models.elements.Block(response.data);
                });
            }
        }
    }
})();
;loader(module);})(loader.extend);(function (loader) {var meta = {'name': 'buffer', 'data': null, 'properties': [], 'messages': []};var module = (function () {
    return {
        'computed': {
            'isBufferFilled': function () {
                return this.buffer instanceof models.Container;
            }
        },
        'data': {
            'buffer': null
        },
        'methods': {
            'isStoredInBuffer': function (container) {
                return this.buffer === container;
            },
            'storeInBuffer': function (container) {
                if (container instanceof models.Container) {
                    this.buffer = container;
                } else {
                    this.buffer = null;
                }
            },
            'restoreFromBuffer': function (forget) {
                var buffer = this.buffer;

                if (this.isBufferFilled)
                    if (forget) {
                        this.buffer = null;
                    } else {
                        this.buffer = buffer.clone();
                    }

                return buffer;
            },
            'clearBuffer': function () {
                this.buffer = null;
            }
        }
    }
})();
;loader(module);})(loader.extend);(function (loader) {var meta = {'name': 'containers', 'data': 1, 'properties': [], 'messages': []};var module = (function () {
    return {
        'data': {
            'containers': []
        },
        'methods': {
            'getContainer': function (zone) {
                return api.array.find(zone, this.containers, function (index, item, zone) {
                    return item.zone === zone;
                });
            },
            'refreshContainers': function () {
                var self = this;

                return this.requestContainers().then(function (response) {
                    self.containers = response;

                    return response;
                });
            },
            'requestContainers': function () {
                return this.request('container.getList').then(function (response) {
                    return api.array.rebuild(response.data, function (index, data) {
                        return new models.Container(data);
                    });
                });
            }
        }
    }
})();
;loader(module);})(loader.extend);(function (loader) {var meta = {'name': 'control', 'data': 1, 'properties': [], 'messages': []};var module = (function () {
    return {
        'computed': {
            'hasHovering': function () {
                return this.hovering instanceof models.Container;
            },
            'hasSelection': function () {
                return this.selection instanceof models.Container;
            }
        },
        'data': {
            'hovering': null,
            'selection': null
        },
        'methods': {
            'addElement': function (parent, order) {
                var self = this;
                var tab = self.interface.menu.getTab('widgets');
                var handler;

                if (!(parent instanceof models.Container))
                    return Promise.reject();

                return new Promise(function (resolve, reject) {
                    if (tab) {
                        handler = function (preset) {
                            tab.close();

                            if (preset instanceof models.Preset) {
                                preset.createElement().then(function (model) {
                                    var container;

                                    if (!(model instanceof models.Container)) {
                                        container = new models.Container();
                                        model.parent = container;
                                    } else {
                                        container = model;
                                    }

                                    if (!parent.pasteContainer(container, order))
                                        reject();

                                    resolve(container);
                                }, reject);
                            } else {
                                reject();
                            }
                        };

                        tab.$once('selected', handler);
                        tab.$once('close', function () {
                            self.presetsGroup = null;

                            tab.$off('selected', handler);
                        });

                        tab.open();
                    }
                });
            },
            'canOpenElementSettings': function (element) {
                return element instanceof models.Container ||
                    element instanceof models.elements.Block ||
                    element instanceof models.elements.Component ||
                    element instanceof models.elements.Variator ||
                    element instanceof models.elements.Widget;
            },
            'hoverContainer': function (container, toggle) {
                if (toggle && this.hovering === container) {
                    this.removeHovering();
                    return;
                }

                if (container instanceof models.Container) {
                    this.hovering = container;
                } else {
                    this.hovering = null;
                }
            },
            'isContainerHovered': function (container) {
                return this.hovering === container;
            },
            'isContainerSelected': function (container) {
                return this.selection === container;
            },
            'openElementSettings': function (element) {
                if (this.interface.menu && this.canOpenElementSettings(element)) {
                    if (element instanceof models.Container) {
                        this.selectContainer(element);
                        this.interface.menu.openTab('container');
                    } else if (element instanceof models.elements.Block) {
                        this.selectContainer(element.parent);
                        this.interface.menu.openTab('block');
                    } else if (element instanceof models.elements.Component) {
                        this.interface.dialogs.componentSettings.open(element);
                    } else if (element instanceof models.elements.Variator) {
                        this.selectContainer(element.parent);
                        this.interface.menu.openTab('variator');
                    } else if (element instanceof models.elements.Widget) {
                        this.selectContainer(element.parent);
                        this.interface.menu.openTab('widget');
                    }
                }
            },
            'orderDownContainer': function (container) {
                return container.orderDown();
            },
            'orderDownSelectedContainer': function () {
                if (this.hasSelection)
                    return this.orderDownContainer(this.selection);

                return false;
            },
            'orderUpContainer': function (container) {
                return container.orderUp();
            },
            'orderUpSelectedContainer': function () {
                if (this.hasSelection)
                    return this.orderUpContainer(this.selection);

                return false;
            },
            'pasteContainerFromBuffer': function (parent, order) {
                var container;
                var clear;

                if (!(parent instanceof models.Container))
                    return false;

                container = this.restoreFromBuffer();
                clear = container.parent !== null;

                if (parent.pasteContainer(container, order)) {
                    if (clear)
                        this.clearBuffer();

                    return true;
                }

                return false;
            },
            'pasteContainerToSelectionFromBuffer': function (order) {
                if (!api.isDeclared(order))
                    order = -0.5;

                if (this.hasSelection)
                    return this.pasteContainerFromBuffer(this.selection, order);

                return false;
            },
            'removeContainer': function (container) {
                if (container.isInContainer()) {
                    container.parent = null;

                    if (this.isContainerSelected(container))
                        this.removeSelection();

                    return true;
                }

                return false;
            },
            'removeHovering': function () {
                this.hovering = null;
            },
            'removeSelectedContainer': function () {
                if (this.hasSelection && this.removeContainer(this.selection))
                    return true;

                return false;
            },
            'removeSelection': function () {
                if (this.hasSelection) {
                    this.selection = null;
                    return true;
                }

                return false;
            },
            'selectContainer': function (container, toggle) {
                if (toggle && this.isContainerSelected(container)) {
                    this.removeSelection();
                    return;
                }

                if (container instanceof models.Container) {
                    this.selection = container;
                } else {
                    this.removeSelection();
                }
            },
            'selectNextContainer': function () {
                var containers;
                var index;

                if (this.hasSelection && !this.selection.isRoot()) {
                    containers = this.selection.parent.getSortedContainers();
                    index = containers.indexOf(this.selection);

                    if (index >= 0 && index < containers.length - 1) {
                        this.selection = containers[++index];
                        return true;
                    }
                }

                return false;
            },
            'selectNextLevelContainer': function () {
                var containers;

                if (this.hasSelection) {
                    containers = this.selection.getChildContainers();

                    if (containers.length > 0) {
                        this.selectContainer(containers[0]);
                        return true;
                    }
                }

                return false;
            },
            'selectPreviousContainer': function () {
                var containers;
                var index;

                if (this.hasSelection && !this.selection.isRoot()) {
                    containers = this.selection.parent.getSortedContainers();
                    index = containers.indexOf(this.selection);

                    if (index > 0) {
                        this.selection = containers[--index];
                        return true;
                    }
                }

                return false;
            },
            'selectPreviousLevelContainer': function () {
                if (this.hasSelection && this.selection.isInContainer()) {
                    if (this.selection.parent.isInElement()) {
                        this.selectContainer(this.selection.parent.getParentContainer());
                    } else {
                        this.selectContainer(this.selection.parent);
                    }

                    return true;
                }

                return false;
            },
            'storeContainerInBuffer': function (container, cut) {
                if (cut) {
                    if (container.isInContainer()) {
                        this.storeInBuffer(container);
                        return true;
                    }
                } else {
                    if (container.isRoot() || container.isInContainer()) {
                        this.storeInBuffer(container.clone());
                        return true;
                    }
                }

                return false;
            },
            'storeSelectedContainerInBuffer': function (cut) {
                if (this.hasSelection) {
                    this.storeContainerInBuffer(this.selection, cut);
                    return true;
                }

                return false;
            }
        }
    }
})();
;loader(module);})(loader.extend);(function (loader) {var meta = {'name': 'fonts', 'data': 1, 'properties': [], 'messages': []};var module = (function () {
    var registered = {};

    return {
        'data': {
            'fonts': []
        },
        'methods': {
            'getFont': function (family) {
                return api.array.find(family, this.fonts, function (index, font, family) {
                    return font.family === family;
                });
            },
            'isFontRegistered': function (font) {
                font = this.getFont(font);

                if (font === null)
                    return false;

                return api.isDeclared(registered[font.family]);
            },
            'refreshFonts': function () {
                var self = this;

                return this.requestFonts().then(function (response) {
                    self.fonts = response;

                    return response;
                });
            },
            'registerFont': function (font) {
                font = this.getFont(font);

                if (font === null || this.isFontRegistered(font))
                    return;

                registered[font.family] = this.$resources.loadStyle(font.style);
            },
            'requestFonts': function () {
                return this.request('font.getList').then(function (response) {
                    return api.array.rebuild(response.data, function (index, data) {
                        return new models.Font(data);
                    });
                });
            },
            'useFont': function (font) {
                font = this.getFont(font);

                if (font !== null) {
                    if (!this.isFontRegistered(font))
                        this.registerFont(font);

                    return font;
                }

                return null;
            }
        }
    }
})();
;loader(module);})(loader.extend);(function (loader) {var meta = {'name': 'interaction', 'data': 1, 'properties': [], 'messages': []};var module = (function () {
    return {
        'created': function () {
            window.addEventListener('keydown', this.keyPressed);
        },
        'destroyed': function () {
            window.removeEventListener('keydown', this.keyPresed);
        },
        'methods': {
            'keyPressed': function (event) {
                if (!this.hasSelection)
                    return;

                if (event.target && (
                    event.target.tagName === 'INPUT' ||
                    event.target.tagName === 'TEXTAREA'
                )) return;

                switch (event.keyCode) {
                    /** Escape */
                    case 27: {
                        this.removeSelection();
                        break;
                    }
                    /** Delete */
                    case 46: {
                        this.removeSelectedContainer();
                        break;
                    }
                    /** Arrow up */
                    case 38: {
                        if (event.ctrlKey) {
                            this.selectPreviousContainer();
                        } else if (event.shiftKey) {
                            this.orderUpSelectedContainer();
                        } else if (event.altKey) {
                            this.selectPreviousLevelContainer();
                        }

                        break;
                    }
                    /** Arrow down */
                    case 40: {
                        if (event.ctrlKey) {
                            this.selectNextContainer();
                        } else if (event.shiftKey) {
                            this.orderDownSelectedContainer();
                        } else if (event.altKey) {
                            this.selectNextLevelContainer();
                        }

                        break;
                    }
                    /** Button "x" */
                    case 88: {
                        if (event.ctrlKey)
                            this.storeSelectedContainerInBuffer(true);

                        break;
                    }
                    /** Button "c" */
                    case 67: {
                        if (event.ctrlKey)
                            this.storeSelectedContainerInBuffer(false);

                        break;
                    }
                    /** Button "v" */
                    case 86: {
                        if (event.ctrlKey)
                            this.pasteContainerToSelectionFromBuffer();

                        break;
                    }
                }
            }
        }
    }
})();
;loader(module);})(loader.extend);(function (loader) {var meta = {'name': 'layouts', 'data': 1, 'properties': [], 'messages': []};var module = (function () {
    return {
        'computed': {
            'hasLayouts': function () {
                return this.layouts.length > 0;
            }
        },
        'data': {
            'layouts': []
        },
        'methods': {
            'refreshLayouts': function () {
                var self = this;

                return this.requestLayouts().then(function (response) {
                    self.layouts = response;

                    return response;
                });
            },
            'requestLayouts': function () {
                return this.request('layout.getList').then(function (response) {
                    return api.array.rebuild(response.data, function (index, data) {
                        return new models.Layout(data);
                    });
                });
            },
            'isCurrentLayout': function (layout) {
                if (this.template.layout === null || this.template.layout.code === null)
                    return false;

                return layout.code === this.template.layout.code;
            },
            'setLayout': function (code) {
                return this.request('layout.set', {
                    'code': code
                });
            }
        }
    }
})();
;loader(module);})(loader.extend);(function (loader) {var meta = {'name': 'presets', 'data': 1, 'properties': [], 'messages': []};var module = (function () {
    return {
        'computed': {
            'isPresetsFiltered': function () {
                return this.presetsFilter !== null && this.presetsFilter.length > 0;
            },
            'presetsGroups': function () {
                var result = [];

                api.each(this.presets, function (index, preset) {
                    if (preset.hasGroup() && result.indexOf(preset.group) === -1)
                        result.push(preset.group);
                });

                return result;
            },
            'sortedPresets': function () {
                var result = api.array.rebuild(this.presets);

                result.sort(function (left, right) {
                    if (!api.isDeclared(left.sort) && !api.isDeclared(right.sort)) {
                        return 0;
                    } else if (!api.isDeclared(left.sort)) {
                        return 1;
                    } else if (!api.isDeclared(right.sort)) {
                        return -1;
                    }

                    return left.sort - right.sort;
                });

                return result;
            },
            'sortedPresetsGroups': function () {
                var result = api.array.rebuild(this.presetsGroups);

                result.sort(function (left, right) {
                    if (!api.isDeclared(left.sort) && !api.isDeclared(right.sort)) {
                        return 0;
                    } else if (!api.isDeclared(left.sort)) {
                        return 1;
                    } else if (!api.isDeclared(right.sort)) {
                        return -1;
                    }

                    return left.sort - right.sort;
                });

                return result;
            }
        },
        'data': {
            'presets': [],
            'presetsGroup': null,
            'presetsFilter': null
        },
        'methods': {
            'isPresetDisplay': function (preset) {
                if (!this.isPresetsFiltered)
                    return true;

                return preset.name && preset.name.toLowerCase().indexOf(this.presetsFilter.toLowerCase()) >= 0;
            },
            'isPresetsGroupSelected': function (group) {
                return this.presetsGroup === group;
            },
            'isPresetsGroupDisplay': function (group) {
                var self = this;
                var result = !this.isPresetsFiltered;

                if (!result)
                    api.each(group.presets, function (index, preset) {
                        if (self.isPresetDisplay(preset)) {
                            result = true;
                            return false;
                        }
                    });

                return result;
            },
            'refreshPresets': function () {
                var self = this;

                return this.requestPresets().then(function (response) {
                    self.presets = response;

                    return response;
                });
            },
            'requestPresets': function () {
                var self = this;

                return this.request('preset.getList').then(function (response) {
                    var groups = [];
                    var presets = [];
                    var handlers = {
                        'block': function (configuration, resolve, reject) {
                            self.requestBlockCreating(configuration.code).then(resolve, reject);
                        },
                        'component': function (model, configuration, resolve) {
                            self.openElementSettings(model);
                            resolve();
                        }
                    };

                    groups.push(new models.preset.Group({
                        'code': 'system',
                        'name': self.$localization.getMessage('widgets.presets.group.system'),
                        'sort': 0
                    }));

                    groups.push(new models.preset.Group({
                        'code': 'widgets',
                        'name': self.$localization.getMessage('widgets.presets.group.widgets'),
                        'sort': 1
                    }));

                    groups.push(new models.preset.Group({
                        'code': 'other',
                        'name': self.$localization.getMessage('widgets.presets.group.other')
                    }));

                    presets.push(new models.Preset({
                        'type': 'container',
                        'name': self.$localization.getMessage('widgets.container.name'),
                        'configuration': {
                            'type': 'normal',
                            'display': true
                        }
                    }, groups[0]));

                    presets.push(new models.Preset({
                        'type': 'area',
                        'name': self.$localization.getMessage('widgets.area.name'),
                        'handler': function (configuration, resolve) {
                            self.interface.dialogs.areaSelect.open(function (area) {
                                resolve(area);
                            });
                        }
                    }, groups[0]));

                    presets.push(new models.Preset({
                        'type': 'variator',
                        'name': self.$localization.getMessage('widgets.variator.name')
                    }, groups[0]));

                    presets.push(new models.Preset({
                        'type': 'component',
                        'name': self.$localization.getMessage('widgets.component.name'),
                        'handler': function (model, configuration, resolve) {
                            self.interface.dialogs.componentList.open(function (item) {
                                model.code = item.code;
                                self.openElementSettings(model);
                                resolve();
                            });
                        }
                    }, groups[0]));

                    presets.push(new models.Preset({
                        'type': 'custom',
                        'name': self.$localization.getMessage('widgets.code.name'),
                        'handler': function (configuration, resolve) {
                            self.interface.dialogs.containerPaste.open(function (container) {
                                resolve(container);
                            });
                        }
                    }, groups[0]));

                    api.each(response.data, function (index, data) {
                        var group = null;

                        if (data.type === 'widget') {
                            group = groups[1];
                        } else if (api.isDeclared(data.group) && api.isDeclared(data.group.code)) {
                            group = api.array.find(data.group, groups, function (index, group, object) {
                                return group.code === object.code;
                            });

                            if (!group) {
                                group = new models.preset.Group(data.group);
                                groups.push(group);
                            }
                        } else {
                            group = groups[2];
                        }

                        presets.push(new models.Preset(data, group));
                    });

                    api.each(presets, function (index, preset) {
                        if (preset.hasHandler())
                            return;

                        var handler = handlers[preset.getType()];

                        if (api.isDeclared(handler))
                            preset.handler = handler;
                    });

                    return presets;
                });
            }
        }
    }
})();
;loader(module);})(loader.extend);(function (loader) {var meta = {'name': 'sites', 'data': 1, 'properties': [], 'messages': []};var module = (function () {
    return {
        'computed': {
            'site': function () {
                return this.getSite(this.siteId);
            }
        },
        'data': {
            'siteId': null,
            'sites': []
        },
        'methods': {
            'getSite': function (id) {
                return api.array.find(id, this.sites, function (index, item, id) {
                    return item.id === id;
                });
            },
            'refreshSites': function () {
                var self = this;

                return this.requestSites().then(function (response) {
                    self.sites = response;

                    if (self.site === null && response.length > 0)
                        self.siteId = response[0].id;

                    return response;
                });
            },
            'requestSites': function () {
                return this.request('site.getList').then(function (response) {
                    return api.array.rebuild(response.data, function (index, data) {
                        return new models.Site(data);
                    });
                });
            }
        }
    }
})();
;loader(module);})(loader.extend);(function (loader) {var meta = {'name': 'widgets', 'data': 1, 'properties': [], 'messages': []};var module = (function () {
    return {
        'data': {
            'widgetsResources': {},
            'widgets': []
        },
        'methods': {
            'getWidget': function (code) {
                return api.array.find(code, this.widgets, function (index, item, code) {
                    return item.getCode() === code;
                });
            },
            'isWidgetRegistered': function (widget, template) {
                widget = this.getWidget(widget);

                if (widget === null)
                    return false;

                if (api.isDeclared(template)) {
                    template = widget.getTemplate(template);

                    if (template === null)
                        return false;

                    return api.isDeclared(this.widgetsResources[widget.getCode()]) && api.isDeclared(this.widgetsResources[widget.getCode() + ':' + template.code]);
                } else {
                    return api.isDeclared(this.widgetsResources[widget.getCode()]);
                }
            },
            'isWidgetResourcesLoaded': function (widget, template) {
                widget = this.getWidget(widget);

                if (widget === null)
                    return false;

                if (api.isDeclared(template)) {
                    template = widget.getTemplate(template);

                    if (template === null)
                        return false;

                    if (!this.isWidgetRegistered(widget, template))
                        return false;

                    return api.isArray(this.widgetsResources[widget.getCode()]) && api.isArray(this.widgetsResources[widget.getCode() + ':' + template.code]);
                } else {
                    if (!this.isWidgetRegistered(widget, template))
                        return false;

                    return api.isArray(this.widgetsResources[widget.getCode()]);
                }
            },
            'refreshWidgets': function () {
                var self = this;

                return this.requestWidgets().then(function (response) {
                    self.widgets = response;

                    return response;
                });
            },
            'registerWidget': function (widget, template) {
                var self = this;

                widget = self.getWidget(widget);

                if (widget === null)
                    return;

                if (!self.isWidgetRegistered(widget)) {
                    self.$set(self.widgetsResources, widget.getCode(), true);

                    self.requestWidgetHeaders(widget.getCode()).then(function (response) {
                        self.$resources.loadFromText(response).then(function (nodes) {
                            self.widgetsResources[widget.getCode()] = nodes;
                        });
                    });
                }

                if (api.isDeclared(template)) {
                    template = widget.getTemplate(template);

                    if (template === null)
                        return;

                    if (!self.isWidgetRegistered(widget, template)) {
                        self.$set(self.widgetsResources, widget.getCode() + ':' + template.code, true);

                        self.requestWidgetHeaders(widget.getCode(), template.code).then(function (response) {
                            self.$resources.loadFromText(response).then(function (nodes) {
                                self.widgetsResources[widget.getCode() + ':' + template.code] = nodes;
                            });
                        });
                    }
                }
            },
            'requestWidgetHeaders': function (code, template) {
                return this.request('widget.getHeaders', {
                    'code': code,
                    'template': template
                }, {
                    'environment': true,
                    'responseType': 'text'
                });
            },
            'requestWidgets': function () {
                return this.request('widget.getList').then(function (response) {
                    return api.array.rebuild(response.data, function (index, data) {
                        return new models.Widget(data);
                    });
                });
            },
            'useWidget': function (widget, template) {
                widget = this.getWidget(widget);

                if (widget !== null) {
                    if (api.isDeclared(template)) {
                        template = widget.getTemplate(template);

                        if (template === null)
                            return null;
                    }

                    if (!this.isWidgetRegistered(widget, template))
                        this.registerWidget(widget, template);

                    return widget;
                }

                return null;
            }
        }
    }
})();
;loader(module);})(loader.extend);(function (loader) {var meta = {'id': 'v-renderer', 'name': 'renderer', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-renderer'}};var component = (function () {
    return {
        'functional': true,
        'computed': {
            'compiledTemplate': function () {
                if (this.template)
                    return Vue.compile(this.template);

                return null;
            }
        },
        'props': {
            'context': {
                'required': false,
                'default': function () {
                    return null;
                }
            },
            'template': {
                'required': true,
                'default': function () {
                    return null;
                }
            }
        },
        'render': function (createElement) {
            var context = this.context;

            if (!context)
                context = this;

            if (this.compiledTemplate)
                return this.compiledTemplate.render.call(context, createElement);

            return null;
        }
    }
})();
;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-slot', 'name': 'slot', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-slot'}};var component = (function () {
    return {
        'functional': true,
        'props': {
            'slot': {
                'required': true
            }
        },
        'render': function (createElement, context) {
            return context.props.slot;
        }
    }
})();
;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-dialogs-area-select', 'name': 'interface-dialogs-area-select', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-dialogs-area-select'}};var component = (function () {
    return {
        'data': function () {
            return {
                'area': null,
                'callback': null,
                'display': false,
                'isSelecting': false
            };
        },
        'props': {
            'areas': {
                'required': true
            }
        },
        'methods': {
            'close': function () {
                this.display = false;
                this.callback = null;
            },
            'open': function (callback) {
                this.callback = callback;

                if (this.areas.length > 0)
                    this.area = this.areas[0];

                this.display = true;
            },
            'requestStructure': function (code) {
                return this.$root.request('area.getStructure', {
                    'code': code
                }).then(function (response) {
                    return new models.elements.Area(response.data);
                });
            },
            'selectArea': function () {
                var self = this;
                var area = self.area;

                if (!(area instanceof models.Area))
                    return;

                self.isSelecting = true;
                self.requestStructure(area.code).then(function (area) {
                    if (api.isFunction(self.callback))
                        self.callback(area);

                    self.isSelecting = false;
                    self.close();
                }, function () {
                    self.isSelecting = false;
                });
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-dialogs-block-convert', 'name': 'interface-dialogs-block-convert', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-dialogs-block-convert'}};var component = (function () {
    return {
        'computed': {
            'hasError': function () {
                return this.error !== null;
            }
        },
        'data': function () {
            return {
                'block': null,
                'code': null,
                'display': false,
                'error': null,
                'isApplying': false,
                'name': null
            };
        },
        'methods': {
            'apply': function () {
                var self = this;

                if (self.isApplying)
                    return;

                self.isApplying = true;
                self.error = null;

                return self.$root.requestBlockConverting(self.block.id, self.code, self.name).then(function () {
                    self.isApplying = false;
                    self.close();
                }, function (error) {
                    self.isApplying = false;
                    self.error = error.message;
                });
            },
            'open': function (block) {
                if (this.display || !(block instanceof models.elements.Block))
                    return;

                this.block = block;
                this.code = null;
                this.name = block.name;
                this.error = null;
                this.display = true;
            },
            'close': function () {
                this.display = false;
                this.block = null;
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-dialogs-component-list', 'name': 'interface-dialogs-component-list', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-dialogs-component-list'}};var component = (function () {
    return {
        'computed': {
            'filteredItems': function () {
                var self = this;
                var handler;
                var filter;

                if (self.isFiltered)
                    filter = self.filter.toLowerCase();

                handler = function (items) {
                    var result = [];

                    api.each(items, function (index, item) {
                        var copy = {};

                        api.each(item, function (key, value) {
                            if (key === 'children') {
                                copy[key] = [];
                            } else {
                                copy[key] = value;
                            }
                        });

                        if (item.type === 'section') {
                            copy.children = handler(item.children);

                            if (copy.children.length > 0)
                                result.push(copy);
                        } else if (
                            !self.isFiltered ||
                            (copy.code && copy.code.toLowerCase().indexOf(filter) >= 0) ||
                            (copy.name && copy.name.toLowerCase().indexOf(filter) >= 0)
                        ) result.push(copy);
                    });

                    return result;
                };

                return handler(self.items);
            },
            'isFiltered': function () {
                return this.filter !== null && this.filter.length > 0;
            }
        },
        'data': function () {
            return {
                'callback': null,
                'display': false,
                'filter': null,
                'items': [],
                'isRefreshing': false,
                'scrollbarSettings': {
                    'vuescroll': {
                        'mode': 'native',
                        'sizeStrategy': 'percent',
                        'detectResize': true
                    },
                    'scrollPanel': {
                        'initialScrollY': false,
                        'initialScrollX': false,
                        'scrollingX': true,
                        'scrollingY': true,
                        'speed': 300
                    },
                    'bar': {
                        'onlyShowBarOnScroll': false,
                        'background': '#cfd3de'
                    }
                }
            };
        },
        'methods': {
            'close': function () {
                this.display = false;
                this.callback = null;
            },
            'open': function (callback) {
                this.callback = callback;
                this.display = true;
                this.filter = null;
                this.refresh();
            },
            'requestData': function () {
                return this.$root.request('component.getList').then(function (response) {
                    return response.data;
                });
            },
            'refresh': function () {
                var self = this;

                self.isRefreshing = true;

                if (self.items.length > 0)
                    self.items.splice(0, self.items.length);

                return self.requestData().then(function (data) {
                    api.each(data, function (index, item) {
                        self.items.push(item);
                    });

                    self.isRefreshing = false;
                }, function (reason) {
                    self.isRefreshing = false;
                });
            },
            'selectItem': function (item) {
                if (!api.isObject(item) || item.type !== 'component')
                    return;

                if (api.isFunction(this.callback))
                    this.callback(item);

                this.close();
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-dialogs-component-settings', 'name': 'interface-dialogs-component-settings', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-dialogs-component-settings'}};var component = (function () {
    return {
        'updated': function () {
            var self = this;
            var loaders = [];

            if (!self.isRefreshing && !self.isScriptsEvaluated) {
                self.isScriptsEvaluated = true;

                api.each(self.parameters, function (index, parameter) {
                    if (parameter.type !== 'CUSTOM')
                        return;

                    loaders.push(VueScript2.load(parameter.javascript.file).then(function () {
                        var event = window[parameter.javascript.event];
                        var input = self.getParameterInput(parameter);
                        var arguments = {
                            'data': parameter.javascript.data,
                            'fChange': function () {
                                parameter.value = input.value;
                            },
                            'getElements': self.getParametersInputs,
                            'oCont': self.getParameterCell(parameter),
                            'oInput': input,
                            'propertyID': parameter.code,
                            'propertyParams': api.extend({}, parameter.raw)
                        };

                        if (input)
                            input.onchange = function () {
                                parameter.value = input.value;
                            };

                        if (api.isFunction(event))
                            event(arguments);
                    }));
                });
            }

            Promise.all(loaders).then(function () {
                if (self.$refs.panelScrollbar)
                    self.$refs.panelScrollbar.scrollTo({
                        'y': self.panelScrollbarPosition
                    }, 0);

                if (self.$refs.bodyScrollbar)
                    self.$refs.bodyScrollbar.scrollTo({
                        'y': self.bodyScrollbarPosition
                    }, 0);

                self.updateGroupActivityThrottle();
            });
        },
        'computed': {
            'code': function () {
                return this.component ? this.component.code : null;
            },
            'isFiltered': function () {
                return this.filter !== null && this.filter.length > 0;
            },
            'parameters': function () {
                var self = this;
                var result = [];

                api.each(self.groups, function (index, group) {
                    api.each(group.parameters, function (index, parameter) {
                        result.push(parameter);
                    });
                });

                return result;
            },
            'updateGroupActivityThrottle': function () {
                return api.throttle(this.updateGroupActivity, 250, true);
            }
        },
        'data': function () {
            return {
                'bodyScrollbarPosition': 0,
                'description': null,
                'display': false,
                'component': null,
                'filter': null,
                'groups': [],
                'name': null,
                'panelScrollbarPosition': 0,
                'values': {},
                'isRefreshing': false,
                'isScriptsEvaluated': false,
                'scripts': [],
                'scrollbarSettings': {
                    'vuescroll': {
                        'mode': 'native',
                        'sizeStrategy': 'percent',
                        'detectResize': true
                    },
                    'scrollPanel': {
                        'initialScrollY': false,
                        'initialScrollX': false,
                        'scrollingX': true,
                        'scrollingY': true,
                        'speed': 300
                    },
                    'bar': {
                        'onlyShowBarOnScroll': false,
                        'background': '#cfd3de'
                    }
                },
                'templates': [],
                'template': null
            };
        },
        'methods': {
            'apply': function () {
                this.component.template = this.template;
                this.component.properties = this.values;
                this.close();
            },
            'applyFilter': function () {
                var self = this;
                var filter;

                if (self.isFiltered) {
                    filter = self.filter.toLowerCase();

                    api.each(self.groups, function (index, group) {
                        var display = false;

                        api.each(group.parameters, function (index, parameter) {
                            parameter.display = !parameter.hidden && (
                                (parameter.code && parameter.code.toLowerCase().indexOf(filter) >= 0) ||
                                (parameter.name && parameter.name.toLowerCase().indexOf(filter) >= 0)
                            );

                            if (parameter.display)
                                display = true;
                        });

                        group.display = display || group.code === 'COMPONENT_TEMPLATE';
                    });
                } else {
                    api.each(self.groups, function (index, group) {
                        group.display = true;

                        api.each(group.parameters, function (index, parameter) {
                            parameter.display = true;
                        });
                    });
                }
            },
            'close': function () {
                this.display = false;
                this.component = null;
                this.template = null;
                this.values = {};
            },
            'getParameterCell': function (parameter) {
                var self = this;
                var parameterCell = self.$refs['parameterCell' + parameter.code];

                if (api.isArray(parameterCell) && parameterCell.length > 0)
                    return parameterCell[0];

                return null;
            },
            'getGroupsPanelItem': function (group) {
                if (this.$refs['groupItem' + group.code])
                    return this.$refs['groupItem' + group.code][0];

                return null;
            },
            'getGroupsPanelItems': function () {
                var self = this;
                var result = [];

                api.each(this.groups, function (index, group) {
                    var node = self.getGroupsPanelItem(group);

                    if (node)
                        result.push(node);
                });

                return result;
            },
            'getGroupRow': function (group) {
                var self = this;
                var node = self.$refs['groupRow' + group.code];

                if (api.isArray(node) && node.length > 0)
                    return node[0];

                return null;
            },
            'getParameterInput': function (parameter) {
                var self = this;
                var parameterInputs = self.$refs['parameterInput' + parameter.code];
                var parameterInput;

                if (api.isArray(parameterInputs) && parameterInputs.length > 0) {
                    parameterInput = parameterInputs[0];

                    if (parameterInput instanceof Vue)
                        parameterInput = parameterInput.$refs.input;

                    return parameterInput;
                }

                return null;
            },
            'getParametersInputs': function () {
                var self = this;
                var inputs = {};

                api.each(self.parameters, function (index, parameter) {
                    var parameterInputs = self.$refs['parameterInput' + parameter.code];
                    var parameterInput;

                    if (api.isArray(parameterInputs) && parameterInputs.length > 0) {
                        parameterInput = parameterInputs[0];

                        if (parameterInput instanceof Vue)
                            parameterInput = parameterInput.$refs.input;

                        inputs[parameter.code] = parameterInput;
                    }
                });

                return inputs;
            },
            'getParametersValues': function () {
                var self = this;
                var values = {};

                api.each(self.parameters, function (index, parameter) {
                    var value;

                    if (!parameter.multiple) {
                        value = parameter.value;
                    } else {
                        value = [];

                        api.each(parameter.value, function (index, parameterValue) {
                            if (parameterValue.value !== null && (api.isNumber(parameterValue.value) || parameterValue.value.length > 0))
                                value.push(parameterValue.value);
                        });
                    }

                    if (parameter.type === 'LIST' && parameter.extended) {
                        if (!parameter.multiple) {
                            if (value === null)
                                value = parameter.customValue;
                        } else {
                            api.each(parameter.customValue, function (index, parameterValue) {
                                if (parameterValue.value !== null && (api.isNumber(parameterValue.value) || parameterValue.value.length > 0))
                                    value.push(parameterValue.value);
                            });
                        }
                    }

                    values[parameter.code] = value;
                });

                return values;
            },
            'handleBodyScroll': function (vertical, horizontal, event) {
                this.bodyScrollbarPosition = vertical.scrollTop;
            },
            'handlePanelScroll': function (vertical, horizontal, event) {
                this.panelScrollbarPosition = vertical.scrollTop;
            },
            'open': function (component) {
                if (this.display || !(component instanceof models.elements.Component))
                    return;

                this.component = component;
                this.template = component.template;
                this.values = api.extend({}, component.properties);
                this.filter = null;
                this.bodyScrollbarPosition = 0;
                this.panelScrollbarPosition = 0;
                this.display = true;
                this.refresh();
            },
            'requestData': function (clear) {
                var values = {};

                if (!this.component)
                    return new Promise(function (resolve, reject) {
                        reject();
                    });

                api.each(this.values, function (key, value) {
                    if (value === null || (api.isArray(value) && value.length === 0))
                        value = '';

                    values[key] = value;
                });

                return this.$root.request('component.getParameters', {
                    'component': this.component.code,
                    'clear': clear ? 1 : 0,
                    'src_site': this.$root.environment.site,
                    'siteTemplateId': this.$root.environment.template,
                    'template': this.template,
                    'values': values
                }).then(function (response) {
                    return response.data;
                });
            },
            'refresh': function (clear) {
                var self = this;

                if (self.isRefreshing)
                    return;

                self.isRefreshing = true;
                self.isScriptsEvaluated = false;
                self.name = null;
                self.description = null;

                if (self.groups.length > 0)
                    self.groups.splice(0, self.groups.length);

                if (self.parameters.length > 0)
                    self.parameters.splice(0, self.parameters.length);

                if (self.templates.length > 0)
                    self.templates.splice(0, self.templates.length);

                return self.requestData(clear).then(function (data) {
                    var templateExists = false;

                    self.name = data.name;
                    self.description = data.description;
                    self.template = data.template;

                    api.each(data.groups, function (index, group) {
                        var hidden = true;

                        group.display = true;

                        api.each(group.parameters, function (index, parameter) {
                            var setted = false;

                            parameter.display = true;

                            if (!parameter.hidden)
                                hidden = false;

                            if (parameter.multiple) {
                                parameter.value = api.array.rebuild(parameter.value, function (index, value) {
                                    return {
                                        'value': value
                                    };
                                });
                            }

                            if (parameter.type === "STRING") {
                                if (parameter.multiple) {
                                    if (parameter.value.length === 0)
                                        parameter.value.push({
                                            'value': null
                                        });
                                }
                            }

                            if (parameter.type === "LIST") {
                                if (!parameter.multiple) {
                                    if (parameter.extended)
                                        parameter.customValue = null;

                                    api.each(parameter.values, function (index, value) {
                                        if (value.value == parameter.value) {
                                            setted = true;
                                            return false;
                                        }
                                    });

                                    if (!setted) {
                                        if (parameter.extended) {
                                            parameter.customValue = parameter.value;
                                            parameter.value = null;
                                        } else if (parameter.values.length > 0) {
                                            parameter.value = parameter.values[0].value;
                                        }
                                    }

                                    if (parameter.extended)
                                        parameter.values.unshift({
                                            'name': self.$root.$localization.getMessage('dialogs.componentSettings.values.other'),
                                            'value': null
                                        });
                                } else {
                                    var values = [];

                                    parameter.values.unshift({
                                        'name': self.$root.$localization.getMessage('dialogs.componentSettings.values.unset'),
                                        'value': null
                                    });

                                    if (parameter.extended)
                                        parameter.customValue = [];

                                    api.each(parameter.value, function (index, propertyValue) {
                                        var setted = false;

                                        api.each(parameter.values, function (index, value) {
                                            setted = propertyValue.value == value.value;

                                            if (setted) {
                                                values.push(value);
                                                return false;
                                            }
                                        });

                                        if (parameter.extended && !setted)
                                            parameter.customValue.push(propertyValue);
                                    });

                                    if (parameter.extended)
                                        if (parameter.customValue.length === 0)
                                            parameter.customValue.push({
                                                'value': null
                                            });

                                    parameter.value = values;
                                }
                            }
                        });

                        if (group.code === 'COMPONENT_TEMPLATE')
                            hidden = false;

                        group.hidden = hidden;

                        self.groups.push(group);
                    });

                    api.each(data.templates, function (index, template) {
                        if (template.code === self.template)
                            templateExists = true;

                        self.templates.push(template);
                    });

                    if (!templateExists)
                        self.template = '.default';

                    self.applyFilter();
                    self.isRefreshing = false;

                    self.$nextTick(function () {
                        self.updateGroupActivity();
                    });
                }, function (reason) {
                    self.isRefreshing = false;
                });
            },
            'scrollBodyScrollToGroup': function (group) {
                var self = this;
                var scrollbar = self.$refs.bodyScrollbar;

                if (!scrollbar)
                    return;

                var node = self.getGroupRow(group);
                var container = scrollbar.$refs.scrollContent;

                if (node) {
                    scrollbar.scrollTo({
                        'y': node.getBoundingClientRect().top - container.getBoundingClientRect().top
                    }, 500);
                }
            },
            'updateGroupActivity': function () {
                var self = this;
                var scrollbar;

                if (self.groups.length > 0) {
                    scrollbar  = self.$refs.bodyScrollbar;

                    if (!scrollbar)
                        return;

                    var container = scrollbar.$refs.scrollContent;
                    var current = null;
                    var node;
                    var nodes;

                    api.each(self.groups, function (index, group) {
                        var node = self.getGroupRow(group);
                        var active;

                        if (group.hidden || !group.display || !node)
                            return;

                        active = node.getBoundingClientRect().top - container.getBoundingClientRect().top;
                        active = active <= self.bodyScrollbarPosition;

                        if (active)
                            current = group;
                    });

                    if (current === null)
                        current = self.groups[0];

                    nodes = self.getGroupsPanelItems();

                    api.each(nodes, function (index, node) {
                        node.setAttribute('data-active', 'false');
                    });

                    node = self.getGroupsPanelItem(current);

                    if (node)
                        node.setAttribute('data-active', 'true');
                }
            }
        },
        'watch': {
            'bodyScrollbarPosition': function () {
                this.updateGroupActivityThrottle();
            },
            'filter': function () {
                var self = this;

                self.applyFilter();
                self.$nextTick(function () {
                    self.updateGroupActivityThrottle();
                });
            },
            'parameters': {
                'deep': true,
                'handler': function () {
                    var self = this;
                    var values = self.getParametersValues();
                    var changes = [];

                    api.each(self.parameters, function (index, parameter) {
                        var changed = false;
                        var oldValue = self.values[parameter.code];
                        var newValue = values[parameter.code];

                        if (!parameter.multiple) {
                            changed = oldValue !== newValue;
                        } else {
                            if (!api.isArray(oldValue))
                                oldValue = [];

                            if (!api.isArray(newValue))
                                newValue = [];

                            changed = oldValue.length !== newValue.length;

                            if (!changed) {
                                var stack = api.array.rebuild(newValue);

                                api.each(oldValue, function (index, value) {
                                    index = stack.indexOf(value);

                                    if (index >= 0) {
                                        stack.splice(index, 1);
                                    } else {
                                        changed = true;
                                        return false;
                                    }
                                });
                            }
                        }

                        if (changed)
                            changes.push(parameter);
                    });

                    if (changes.length > 0) {
                        self.values = values;

                        api.each(changes, function (index, parameter) {
                            if (parameter.refresh) {
                                self.refresh();
                                return false;
                            }
                        });
                    }
                }
            },
            'template': function () {
                this.refresh();
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-dialogs-container-conditions', 'name': 'interface-dialogs-container-conditions', 'data': 1, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-dialogs-container-conditions'}};var component = (function () {
    return {
        'updated': function () {
            if (this.$refs.scrollbar)
                this.$refs.scrollbar.scrollTo({
                    'y': this.scrollbarPosition
                }, 0);
        },
        'computed': {
            'types': function () {
                var self = this;
                var list = ['group'].concat(models.container.conditions.Condition.prototype.getTypes());
                var types = [];

                api.each(list, function (index, item) {
                    types.push({
                        'text': self.getTypeName(item),
                        'value': item
                    });
                });

                return types;
            },
            'operators': function () {
                var self = this;
                var list = models.container.conditions.Group.prototype.getOperators();
                var operators = [];

                api.each(list, function (index, item) {
                    operators.push({
                        'text': self.getOperatorName(item),
                        'value': item
                    });
                });

                return operators;
            },
            'groups': function () {
                var self = this;
                var result = [];

                result.push(self.condition);

                self.condition.eachCondition(function (index, condition, parent) {
                    if (condition instanceof models.container.conditions.Group)
                        result.push(condition);
                });

                return result;
            }
        },
        'data': function () {
            return {
                'display': false,
                'condition': null,
                'selectedGroup': null,
                'selectedType': null,
                'scrollbarSettings': {
                    'vuescroll': {
                        'mode': 'native',
                        'sizeStrategy': 'percent',
                        'detectResize': true
                    },
                    'scrollPanel': {
                        'initialScrollY': false,
                        'initialScrollX': false,
                        'scrollingX': true,
                        'scrollingY': true,
                        'speed': 300
                    },
                    'bar': {
                        'onlyShowBarOnScroll': false,
                        'background': '#cfd3de'
                    }
                },
                'scrollbarPosition': 0
            };
        },
        'props': {},
        'methods': {
            'handleScroll': function (vertical, horizontal, event) {
                this.scrollbarPosition = vertical.scrollTop;
            },
            'open': function (condition) {
                if (!(condition instanceof models.container.Condition))
                    return;

                this.condition = condition;
                this.selectedType = 'group';
                this.selectedGroup = this.condition;
                this.display = true;
            },
            'close': function () {
                this.selectedType = null;
                this.selectedGroup = null;
                this.display = false;
            },
            'getGroupName': function (group) {
                var self = this;
                var text;

                if (group.parent === null) {
                    text = self.$root.$localization.getMessage('dialogs.container.conditions.property.group.text.root');
                } else {
                    text = '';

                    api.each(group.getParents(), function (index, parent) {
                        var order = parent.getOrder();

                        if (order !== null)
                            text = (order + 1) + '-' + text;
                    });

                    text = self.$root.$localization.getMessage('dialogs.container.conditions.property.group.text.inner') + ' ' + text + (group.getOrder() + 1);
                }

                return text;
            },
            'getTypeName': function (type) {
                return this.$root.$localization.getMessage('dialogs.container.conditions.groups.' + type);
            },
            'getOperatorName': function (operator) {
                return this.$root.$localization.getMessage('dialogs.container.conditions.result.' + operator);
            },
            'add': function () {
                if (this.selectedType === 'group')
                    new models.container.conditions.Group({}, this.selectedGroup);
                else
                    new models.container.conditions.Condition({
                        'type': this.selectedType
                    }, this.selectedGroup);
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-dialogs-container-paste', 'name': 'interface-dialogs-container-paste', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-dialogs-container-paste'}};var component = (function () {
    return {
        'data': function () {
            return {
                'callback': null,
                'display': false,
                'script': null
            }
        },
        'methods': {
            'apply': function () {
                try {
                    if (api.isFunction(this.callback))
                        this.callback(new models.Container(JSON.parse(this.script)));

                    this.close();
                } catch (error) {}
            },
            'close': function () {
                this.display = false;
                this.callback = null;
                this.script = null;
            },
            'open': function (callback) {
                if (this.display)
                    return;

                this.callback = callback;
                this.script = null;
                this.display = true;
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-dialogs-container-script', 'name': 'interface-dialogs-container-script', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-dialogs-container-script'}};var component = (function () {
    return {
        'computed': {
            'script': {
                'get': function () {
                    if (this.container !== null)
                        return this.container.script;

                    return null;
                },
                'set': function (value) {
                    if (this.container !== null)
                        this.container.script = value;
                }
            }
        },
        'data': function () {
            return {
                'display': false,
                'container': null
            }
        },
        'methods': {
            'close': function () {
                this.display = false;
                this.container = null;
            },
            'open': function (container) {
                if (this.display || !(container instanceof models.Container))
                    return;

                this.container = container;
                this.display = true;
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-dialogs-container-structure', 'name': 'interface-dialogs-container-structure', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-dialogs-container-structure'}};var component = (function () {
    return {
        'computed': {
            'code': function () {
                if (this.container !== null)
                    return JSON.stringify(this.container.save(false), null, '\t');

                return null;
            }
        },
        'data': function () {
            return {
                'display': false,
                'container': null
            }
        },
        'methods': {
            'close': function () {
                this.display = false;
                this.container = null;
            },
            'open': function (container) {
                if (this.display || !(container instanceof models.Container))
                    return;

                this.container = container;
                this.display = true;
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-dialogs-confirm', 'name': 'interface-dialogs-confirm', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-dialogs-confirm'}};var component = (function () {
    return {
        'computed': {},
        'data': function () {
            return {
                'display': false,
                'data': null
            };
        },
        'props': {
            'maxWidth': {
                'default': 400
            }
        },
        'methods': {
            'emitConfirm': function () {
                this.$emit('confirm', this.data);
            },
            'emitReject': function () {
                this.$emit('reject', this.data);
            },
            'open': function (data) {
                if (api.isUndefined(data))
                    data = null;

                this.display = true;
                this.data = data;
            },
            'confirm': function () {
                this.emitConfirm();
                this.close();
            },
            'reject': function () {
                this.emitReject();
                this.close();
            },
            'close': function () {
                this.display = false;
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-dialogs-gallery', 'name': 'interface-dialogs-gallery', 'data': 1, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-dialogs-gallery'}};var component = (function () {
    return {
        'name': 'v-interface-dialogs-gallery',
        'updated': function () {
            if (this.$refs.scrollbar)
                this.$refs.scrollbar.scrollTo({
                    'y': this.scrollbarPosition
                }, 0);
        },
        'computed': {
            'filteredItems': function () {
                var self = this;
                var handler;

                handler = function (items) {
                    var result = [];

                    if (!self.display)
                        return result;

                    if (self.isFiltered) {
                        api.each(items, function (index, item) {
                            if (item.name !== null && item.name.indexOf(self.filter) >= 0)
                                result.push(item);
                        });

                        return result;
                    } else {
                        api.each(items, function (index, item) {
                            result.push(item);
                        });
                    }

                    return result;
                };

                return handler(this.items);
            },
            'isFiltered': function () {
                return this.filter !== null && this.filter.length > 0;
            }
        },
        'data': function () {
            return {
                'callback': null,
                'display': false,
                'filter': null,
                'items': [],
                'isUploading': false,
                'isRefreshing': false,
                'uploadLinks': [],
                'selectedFiles': [],
                'uploadedFiles': [],
                'limitFiles': false,
                'scrollbarSettings': {
                    'vuescroll': {
                        'mode': 'native',
                        'sizeStrategy': 'percent',
                        'detectResize': true
                    },
                    'scrollPanel': {
                        'initialScrollY': false,
                        'initialScrollX': false,
                        'scrollingX': true,
                        'scrollingY': true,
                        'speed': 300
                    },
                    'bar': {
                        'onlyShowBarOnScroll': false,
                        'background': '#cfd3de'
                    }
                },
                'scrollbarPosition': 0,
                'tab': null
            }
        },
        'methods': {
            'close': function () {
                this.display = false;
                this.callback = null;
                this.filter = null;
                this.uploadLinks = [];
                this.selectedFiles = [];
                this.uploadedFiles = [];
                this.limitFiles = false;
            },
            'handleScroll': function (vertical, horizontal, event) {
                this.scrollbarPosition = vertical.scrollTop;
            },
            'open': function (callback) {
                this.callback = callback;
                this.tab = null;
                this.display = true;

                this.resetUploadLinks();
                this.refresh();
            },
            'refresh': function () {
                var self = this;
                var gallery = self.$root.$gallery;

                self.isRefreshing = true;

                if (self.items.length > 0)
                    self.items.splice(0, self.items.length);

                gallery.requestItems().then(function (items) {
                    api.each(items, function (index, item) {
                        item.isDeleting = false;
                        self.items.push(item);
                    });

                    self.isRefreshing = false;
                }, function (reason) {
                    self.isRefreshing = false;
                });
            },
            'cutToLimitFiles': function (fileList) {
                if (!fileList.length)
                    return;

                var remaining = 30 - this.selectedFiles.length;
                var files = [];

                if (remaining > 0) {
                    this.limitFiles = fileList.length >= remaining;

                    api.each(fileList, function (index, file) {
                        files.push(file);
                    });

                    if (files.length > remaining) {
                        files.splice(remaining, files.length);
                    }
                }

                return files;
            },
            'dragEnter': function (event) {
                event.stopPropagation();
                event.preventDefault();
            },
            'dragOver': function (event) {
                event.stopPropagation();
                event.preventDefault();
            },
            'drop': function (event) {
                event.stopPropagation();
                event.preventDefault();

                if (this.isUploading || this.limitFiles)
                    return;

                var files;

                files = this.cutToLimitFiles(event.dataTransfer.files);

                if (files.length)
                    this.selectFiles(files);
            },
            'inputChange': function (event) {
                if (this.isUploading || this.limitFiles)
                    return;

                if (!api.isEmpty(event) && !api.isEmpty(event.srcElement) && !api.isEmpty(event.srcElement.files)) {
                    var files = this.cutToLimitFiles(event.srcElement.files);

                    this.selectFiles(files);

                    event.target.value = '';
                    event.target.files = null;
                }
            },
            'selectFiles': function (files) {
                if (!files.length)
                    return;

                var self = this;

                api.each(files, function (index, file) {
                    self.readSelectedFile(file).then(function (result) {
                        file.image = result;
                        self.selectedFiles.push(file);
                    });
                });
            },
            'readSelectedFile': function (file) {
                return new Promise(function (resolve, reject) {
                    var reader = new FileReader();

                    reader.onload = function () {
                        resolve(reader.result);
                    };

                    reader.onerror = function () {
                        reject();
                    };

                    reader.readAsDataURL(file);
                });
            },
            'removeSelectedFile': function (index) {
                this.limitFiles = false;
                this.selectedFiles.splice(index, 1);
            },
            'removeSelectedFiles': function () {
                this.limitFiles = false;
                this.selectedFiles = [];
            },
            'uploadFiles': function () {
                var self = this;

                if (!self.selectedFiles.length)
                    return;

                var gallery = self.$root.$gallery;
                var promises = [];

                self.isUploading = true;

                api.each(self.selectedFiles, function (index, file) {
                    promises.push(gallery.sendFile(file));
                });

                Promise.all(promises).then(function (responses) {
                    api.each(responses, function (index, response) {
                        self.uploadedFiles.push(response.name);
                    });

                    self.isUploading = false;
                    self.removeSelectedFiles();
                    self.refresh();
                    self.selectTab(null);
                }, function (reason) {
                    self.isUploading = false;
                });
            },
            'isUploadedFile': function (name) {
                return this.uploadedFiles.indexOf(name) !== -1;
            },
            'uploadFilesByLinks': function () {
                var self = this;
                var gallery = self.$root.$gallery;
                var links = [];

                api.each(self.uploadLinks, function (index, link) {
                    if (!api.isEmpty(link.value))
                        links.push(link.value);
                });

                if (self.isUploading || links.length === 0)
                    return;

                self.isUploading = true;

                gallery.sendFilesByLinks(links).then(function (response) {
                    api.each(response, function (index, file) {
                        self.uploadedFiles.push(file.name);
                    });

                    self.isUploading = false;
                    self.resetUploadLinks();
                    self.refresh();
                    self.selectTab(null);
                }, function (reason) {
                    self.isUploading = false;
                });
            },
            'resetUploadLinks': function () {
                this.uploadLinks = [{
                    'value': null
                }];
            },
            'addUploadLink': function () {
                this.uploadLinks.push({
                    'value': null
                });
            },
            'deleteItem': function (item) {
                var self = this;
                var gallery = self.$root.$gallery;

                if (!(item instanceof classes.gallery.Item))
                    return;

                item.isDeleting = true;

                gallery.deleteItem(item).then(function () {
                    var index = self.items.indexOf(item);
                    var indexUploaded = self.uploadedFiles.indexOf(item.name);

                    if (index >= 0)
                        self.items.splice(index, 1);

                    if (indexUploaded >= 0)
                        self.uploadedFiles.splice(indexUploaded, 1);

                    item.isDeleting = false;
                }, function () {
                    item.isDeleting = false;
                });
            },
            'selectItem': function (item) {
                if (!(item instanceof classes.gallery.Item))
                    return;

                if (api.isFunction(this.callback))
                    this.callback(item);

                this.close();
            },
            'selectTab': function (name) {
                if (!api.isString(name) || name.length === 0)
                    name = null;

                this.tab = name;
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-menu', 'name': 'interface-menu', 'data': {'components': {'item': 'v-interface-menu-item', 'tab': 'v-interface-menu-tab'}}, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-menu'}};var component = (function () {
    return {
        'mounted': function () {
            var self = this;

            api.each(this.$children, function (index, child) {
                if (child.$options.name === meta.data.components.tab)
                    self.tabs.push(child);
            });
        },
        'beforeDestroy': function () {
            var self = this;

            if (self.tabs.length > 0)
                self.tabs.splice(0, self.tabs.length);
        },
        'data': function () {
            return {
                'tab': null,
                'tabs': []
            };
        },
        'methods': {
            'getTab': function (code) {
                return api.array.find(code, this.tabs, function (index, item, code) {
                    return item.code === code;
                });
            },
            'openTab': function (code) {
                var self = this;
                var tab = this.getTab(code);

                if (tab !== null && tab !== this.tab) {
                    var old = this.tab;

                    self.tab = tab;
                    self.$emit('tab-change', [tab, old]);
                }
            },
            'closeTab': function () {
                var self = this;
                var tab = self.tab;

                if (tab !== null) {
                    var old = tab;

                    self.tab = null;
                    self.$emit('tab-change', [this.tab, old]);
                }
            },
            'toggleTab': function (code) {
                var self = this;
                var tab = this.getTab(code);

                if (tab !== null) {
                    if (tab === self.tab) {
                        self.closeTab();
                    } else {
                        self.openTab(tab);
                    }
                } else {
                    self.closeTab();
                }
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-editor-layout', 'name': 'editor-layout', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-editor-layout'}};var component = (function () {
    return {
        'props': {
            'model': {
                'type': models.Layout,
                'required': true
            }
        },
        'methods': {
            'getZone': function (zone) {
                return this.model.getZone(zone);
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-editor-layout-zone', 'name': 'editor-layout-zone', 'data': 1, 'messages': [], 'template': {'id': 'vue-component-intec-editor-editor-layout-zone'}};var component = (function () {
    return {
        'computed': {
            'container': function () {
                return this.$root.getContainer(this.model.code);
            }
        },
        'props': {
            'model': {
                'type': models.layout.Zone,
                'required': false
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-dialogs-container-conditions-condition', 'name': 'interface-dialogs-container-conditions-condition', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-dialogs-container-conditions-condition'}};var component = (function () {
    return {
        'computed': {
            'root': function () {
                var parent = this.$parent;

                while (parent !== null) {
                    if (parent instanceof Vue && parent.$options.name === 'v-interface-dialogs-container-conditions')
                        return parent;

                    parent = parent.$parent;
                }
            },
            'operators': function () {
                var self = this;
                var operators = [];
                var list = models.container.conditions.Group.prototype.getOperators();

                api.each(list, function (index, item) {
                    operators.push({
                        'text': self.$root.$localization.getMessage('dialogs.container.conditions.result.' + item),
                        'value': item
                    })
                });

                return operators;
            },
            'sites': function () {
                var sites = [];

                api.each(this.$root.sites, function (index, site) {
                    sites.push({
                        'value': site.id,
                        'text': '(' + site.id + ') ' + site.name
                    });
                });

                return sites;
            },
            'matches': function () {
                var self = this;
                var list = models.container.conditions.Condition.prototype.getMatches();
                var matches = [];

                api.each(list, function (index, item) {
                    matches.push({
                        'text': self.$root.$localization.getMessage('dialogs.container.conditions.groups.match.' + item),
                        'value': item
                    });
                });

                return matches;
            },
            'logics': function () {
                var self = this;
                var list = models.container.conditions.Condition.prototype.getLogics();
                var logics = [];

                api.each(list, function (index, item) {
                    logics.push({
                        'text': self.$root.$localization.getMessage('dialogs.container.conditions.groups.parameter.logic.' + item),
                        'value': item
                    });
                });

                return logics;
            },
            'level': function () {
                return this.item.getLevel();
            }
        },
        'data': function () {
            return {};
        },
        'props': ['item'],
        'methods': {
            'isGroup': function () {
                return this.item instanceof models.container.conditions.Group;
            },
            'isCondition': function () {
                return this.item instanceof models.container.conditions.Condition;
            },
            'remove': function () {
                if (this.root.selectedGroup === this.item)
                    this.root.selectedGroup = this.root.condition;

                this.item.parent = null;
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-menu-item', 'name': 'interface-menu-item', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-menu-item'}};var component = (function () {
    return {
        'computed': {
            'isActive': function () {
                return this.active;
            },
            'isInteractive': function () {
                return this.interactive;
            },
            'icon': function () {
                return this.tab.icon;
            }
        },
        'props': {
            'active': {
                'type': Boolean,
                'required': false,
                'default': false
            },
            'interactive': {
                'type': Boolean,
                'required': false,
                'default': false
            },
            'link': {
                'type': String,
                'required': false
            },
            'name': {
                'type': String,
                'required': false
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-menu-tab', 'name': 'interface-menu-tab', 'data': {'components': {'panel': 'v-interface-menu-tab-panel', 'popup': 'v-interface-menu-tab-popup'}}, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-menu-tab'}};var component = (function () {
    return {
        'computed': {
            'isActive': function () {
                return this.isCurrent && this.active;
            },
            'isCurrent': function () {
                return this.$parent.tab === this;
            },
            'icon': function () {
                return this.$slots.icon;
            }
        },
        'updated': function () {
            var self = this;
            var popupsRemoving = [];

            api.each(self.popups, function (index, component) {
                if (self.$children.indexOf(component) < 0)
                    popupsRemoving.push(index);
            });

            if (popupsRemoving.length > 0) {
                popupsRemoving.reverse();

                api.each(popupsRemoving, function (index, popupIndex) {
                    self.popups.splice(popupIndex, 1);
                });
            }

            api.each(self.$children, function (index, component) {
                if (component.$options.name === 'v-interface-menu-tab-popup' && self.popups.indexOf(component) < 0)
                    self.popups.push(component);
            });
        },
        'data': function () {
            return {
                'scrollbarSettings': {
                    'vuescroll': {
                        'mode': 'native',
                        'sizeStrategy': 'percent',
                        'detectResize': true
                    },
                    'scrollPanel': {
                        'initialScrollY': false,
                        'initialScrollX': false,
                        'scrollingX': false,
                        'scrollingY': true,
                        'speed': 300
                    },
                    'bar': {
                        'onlyShowBarOnScroll': false,
                        'background': '#808080'
                    }
                },
                'popups': []
            };
        },
        'props': {
            'active': {
                'type': Boolean,
                'required': false,
                'default': true
            },
            'code': {
                'type': String,
                'required': true
            },
            'name': {
                'type': String,
                'required': true
            },
            'flat': {
                'type': Boolean,
                'required': false,
                'default': false
            }
        },
        'methods': {
            'open': function () {
                this.$parent.openTab(this);
            },
            'toggle': function () {
                this.$parent.toggleTab(this);
            },
            'close': function () {
                this.$parent.closeTab();
            },
            'getPopup': function (code) {
                var result = null;

                api.each(this.popups, function (index, component) {
                    if (component.code === code) {
                        result = component;
                        return false;
                    }
                });

                return result;
            },
            'openPopup': function (code, node) {
                var popup = this.getPopup(code);

                api.each(this.popups, function (index, component) {
                    if (component !== popup)
                        component.close();
                });

                if (popup) {
                    popup.open();
                    popup.adjust(node);
                }
            },
            'togglePopup': function (code, node) {
                var popup = this.getPopup(code);

                api.each(this.popups, function (index, component) {
                    if (component !== popup)
                        component.close();
                });

                if (popup) {
                    popup.toggle();
                    popup.adjust(node);
                }
            },
            'closePopup': function (code) {
                var popup = this.getPopup(code);

                if (popup)
                    popup.close();
            }
        },
        'watch': {
            'isActive': function (value) {
                if (value) {
                    this.$emit('open', this);
                } else {
                    this.$emit('close', this);
                }
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-editor-container', 'name': 'editor-container', 'data': {'components': {'area': 'v-editor-area', 'block': 'v-editor-block', 'component': 'v-editor-component', 'variator': 'v-editor-variator', 'widget': 'v-editor-widget'}}, 'messages': [], 'template': {'id': 'vue-component-intec-editor-editor-container'}};var component = (function () {
    return {
        'computed': {
            'id': function () {
                return this.model.id;
            },
            'uid': function () {
                return this.model.uid;
            },
            'classes': function () {
                return this.model.properties.class;
            },
            'element': function () {
                return this.model.element;
            },
            'elementType': function () {
                if (!this.hasElement)
                    return null;

                if (this.element instanceof models.elements.Area) {
                    return 'area';
                } else if (this.element instanceof models.elements.Block) {
                    return 'block';
                } else if (this.element instanceof models.elements.Component) {
                    return 'component';
                } else if (this.element instanceof models.elements.Variator) {
                    return 'variator';
                }  else if (this.element instanceof models.elements.Widget) {
                    return 'widget';
                }

                return null;
            },
            'elementComponent': function () {
                if (this.elementType)
                    return meta.data.components[this.elementType];

                return null;
            },
            'containers': function () {
                return this.model.containers;
            },
            'sortedContainers': function () {
                return this.model.getSortedContainers();
            },
            'parentContainer': function () {
                return this.model.getParentContainer();
            },
            'hasElement': function () {
                return this.model.hasElement();
            },
            'hasArea': function () {
                return this.model.hasArea();
            },
            'hasBlock': function () {
                return this.model.hasBlock();
            },
            'hasVariator': function () {
                return this.model.hasVariator();
            },
            'hasContainers': function () {
                return this.model.hasContainers();
            },
            'hasParentContainer': function () {
                return this.model.hasParentContainer();
            },
            'hasHovered': function () {
                if (this.$root.hasHovering)
                    return this.$root.hovering.hasParent(this.model);

                return false;
            },
            'isDisplaying': function () {
                return this.$root.template.settings.containersHiddenShow || this.model.display || this.isSelected || this.isInternal;
            },
            'isBuffered': function () {
                return this.$root.buffer === this.model;
            },
            'isSelected': function () {
                return this.$root.isContainerSelected(this.model);
            },
            'isHovered': function () {
                return this.$root.isContainerHovered(this.model);
            },
            'isRoot': function () {
                return this.model.isRoot();
            },
            'isInRoot': function () {
                return this.model.isInRoot();
            },
            'isInContainer': function () {
                return this.model.isInContainer();
            },
            'isInElement': function () {
                return this.model.isInElement();
            },
            'isInArea': function () {
                return this.model.isInArea();
            },
            'isInVariatorVariant': function () {
                return this.model.isInVariatorVariant();
            },
            'isInternal': function () {
                return this.$parent && !this.isInContainer && !this.isRoot;
            },
            'isGrid': function () {
                if (this.model.type === 'absolute' && this.model.properties.grid.show) {
                    return true;
                } else {
                    if (this.model.type !== 'absolute')
                        this.model.properties.grid.show = false;

                    return false;
                }
            },
            'isInGrid': function () {
                return this.isInContainer && this.$parent.model.properties.grid.show;
            },
            'gridType': function () {
                return this.model.properties.grid.type;
            },
            'gridWidth': function () {
                return this.validateGridNumber(this.model.properties.grid.width);
            },
            'gridHeight': function () {
                return this.validateGridNumber(this.model.properties.grid.height);
            },
            'gridStepWidth': function () {
                return this.calculateGridStep(this.gridWidth);
            },
            'gridStepHeight': function () {
                return this.calculateGridStep(this.gridHeight);
            },
            'canAddElementInside': function () {
                return !this.hasElement || this.hasArea || this.hasVariator && this.element.getVariant() !== null;
            },
            'canAddElementOutside': function () {
                return this.isInContainer && this.$parent.type !== 'absolute';
            },
            'canBeCopy': function () {
                return this.isInContainer;
            },
            'canBeCut': function () {
                return this.isInContainer;
            },
            'canBeRefreshed': function () {
                return true;
            },
            'canBeRemoved': function () {
                return this.isInContainer;
            },
            'canBeSelected': function () {
                return true;
            },
            'canChangeOrder': function () {
                return this.isInContainer;
            },
            'canPasteContainerFromBuffer': function () {
                return this.$root.isBufferFilled;
            },
            'canPasteContainerInsideFromBuffer': function () {
                if (!(this.canAddElementInside && this.canPasteContainerFromBuffer))
                    return false;

                return this.model.canPasteContainer(this.$root.buffer);
            },
            'canPasteContainerOutsideFromBuffer': function () {
                if (!(this.canAddElementOutside && this.canPasteContainerFromBuffer))
                    return false;

                return this.$parent.model.canPasteContainer(this.$root.buffer);
            },
            'canOpenElementSettings': function () {
                return this.hasElement && this.$root.canOpenElementSettings(this.element);
            },
            'canToggleDisplay': function () {
                return !this.isRoot;
            },
            'level': function () {
                if (this.hasParentContainer) {
                    return this.parentContainer.level + 1;
                } else {
                    return 0;
                }
            },
            'order': {
                'get': function () {
                    return this.model.order;
                },
                'set': function (value) {
                    this.model.order = value;
                }
            },
            'showPanels': function () {
                return this.isSelected;
            },
            'style': function () {
                var self = this;
                var model = self.model;
                var properties = model.properties;
                var font;
                var values = {};
                var result = {};
                var value;
                var base;

                if (model.isInContainer() && model.parent.getType() === 'absolute')
                    values['position'] = 'absolute';

                api.each(model.getStyleProperties(), function (code, property) {
                    if (
                        property.type === 'float' ||
                        property.type === 'opacity'
                    ) {
                        values[code] = properties[code];
                    } else if (property.type === 'background') {
                        values[code + '-color'] = properties[code].color;
                        values[code + '-repeat'] = properties[code].repeat;

                        if (api.isDeclared(properties[code].image.url))
                            values[code + '-image'] = 'url(\'' + self.$root.replacePathMacros(properties[code].image.url) + '\')';

                        if (properties[code].size.type === 'cover') {
                            values[code + '-size'] = 'cover';
                        } else if (properties[code].size.type === 'contain') {
                            values[code + '-size'] = 'contain';
                        } else if (properties[code].size.type === 'custom' && (
                                api.isDeclared(properties[code].size.width.value) ||
                                api.isDeclared(properties[code].size.height.value)
                            )) {
                            values[code + '-size'] = (api.isDeclared(properties[code].size.width.value) ? self.getStylePropertyMeasuredValue(
                                code,
                                properties[code].size.width.value,
                                properties[code].size.width.measure
                            ) : 'auto') + ' ' + (api.isDeclared(properties[code].size.height.value) ? self.getStylePropertyMeasuredValue(
                                code,
                                properties[code].size.height.value,
                                properties[code].size.height.measure
                            ) : 'auto');
                        }

                        if (
                            api.isDeclared(properties[code].position.top.value) ||
                            api.isDeclared(properties[code].position.left.value)
                        ) {
                            values[code + '-position'] = (api.isDeclared(properties[code].position.left.value) ? self.getStylePropertyMeasuredValue(
                                code,
                                properties[code].position.left.value,
                                properties[code].position.left.measure
                            ) : 0) + ' ' + (api.isDeclared(properties[code].position.top.value) ? self.getStylePropertyMeasuredValue(
                                code,
                                properties[code].position.top.value,
                                properties[code].position.top.measure
                            ) : 0);
                        }
                    } else if (
                        property.type === 'side' ||
                        property.type === 'size'
                    ) {
                        if (property.type === 'side' && self.isInContainer  && self.$parent.type !== 'absolute')
                            return;

                        values[code] = self.getStylePropertyMeasuredValue(
                            code,
                            properties[code].value,
                            properties[code].measure
                        );

                        if (property.type === 'size')
                            api.each(['min', 'max'], function (index, part) {
                                values[part + '-' + code] = self.getStylePropertyMeasuredValue(
                                    code,
                                    properties[code][part].value,
                                    properties[code][part].measure
                                );
                            });
                    } else if (property.type === 'indent') {
                        if (code === 'margin' && properties[code].isAuto) {
                            base = 'auto';
                        } else {
                            base = self.getStylePropertyMeasuredValue(
                                code,
                                properties[code].value,
                                properties[code].measure
                            );
                        }

                        api.each(['top', 'right', 'bottom', 'left'], function (index, part) {
                            if (code === 'margin' && properties[code][part].isAuto) {
                                values[code + '-' + part] = 'auto';
                            } else {
                                values[code + '-' + part] = self.getStylePropertyMeasuredValue(
                                    code,
                                    properties[code][part].value,
                                    properties[code][part].measure
                                );
                            }

                            if (values[code + '-' + part] === null)
                                values[code + '-' + part] = base;
                        });
                    } else if (property.type === 'border') {
                        base = {
                            'width': self.getStylePropertyMeasuredValue(
                                ['border', 'width'],
                                properties[code]['width']['value'],
                                properties[code]['width']['measure']
                            ),
                            'style': properties[code]['style'],
                            'color': properties[code]['color']
                        };

                        api.each(['top', 'right', 'bottom', 'left'], function (index, part) {
                            var value = [];

                            value.push(self.getStylePropertyMeasuredValue(
                                ['border', 'width'],
                                properties[code][part]['width']['value'],
                                properties[code][part]['width']['measure']
                            ));

                            if (value[0] === null)
                                value[0] = base.width;

                            if (value[0] === null)
                                value.shift();

                            if (properties[code][part]['style']['value'] !== null) {
                                value.push(properties[code][part]['style']['value']);
                            } else if (base.style !== null) {
                                value.push(base.style);
                            }

                            if (properties[code][part]['color']['value'] !== null) {
                                value.push(properties[code][part]['color']['value']);
                            } else if (base.color !== null) {
                                value.push(base.color);
                            }

                            if (value.length > 0)
                                values[code + '-' + part] = value.join(' ');
                        });

                        base = null;

                        if (properties[code]['radius']['value'] !== 0)
                            base = self.getStylePropertyMeasuredValue(
                                ['border', 'radius'],
                                properties[code]['radius']['value'],
                                properties[code]['radius']['measure']
                            );

                        value = {};

                        api.each(['top', 'right', 'bottom', 'left'], function (index, part) {
                            value[part] = null;

                            if (properties[code][part]['radius']['value'] !== 0)
                                value[part] = self.getStylePropertyMeasuredValue(
                                    ['border', 'radius'],
                                    properties[code][part]['radius']['value'],
                                    properties[code][part]['radius']['measure']
                                );

                            if (value[part] === null)
                                value[part] = base;
                        });

                        if (value.top !== null || value.right !== null || value.bottom !== null || value.left !== null) {
                            api.each(value, function (index, part) {
                                if (part === null)
                                    value[index] = 0
                            });

                            values[code + '-radius'] = value.top + ' ' + value.right + ' ' + value.bottom + ' ' + value.left;
                        }
                    } else if (property.type === 'text') {
                        if (properties[code]['font'] !== null) {
                            font = self.$root.useFont(properties[code]['font']);

                            if (font !== null)
                                values['font-family'] = '"' + font.family + '", sans-serif';
                        }

                        values['font-size'] = self.getStylePropertyMeasuredValue(
                            ['text', 'size'],
                            properties[code]['size']['value'],
                            properties[code]['size']['measure']
                        );

                        values['color'] = properties[code]['color'];
                        values['text-transform'] = properties[code]['uppercase'] ? 'uppercase' : null;
                        values['letter-spacing'] = self.getStylePropertyMeasuredValue(
                            ['text', 'letterSpacing'],
                            properties[code]['letterSpacing']['value'],
                            properties[code]['letterSpacing']['measure']
                        );

                        values['line-height'] = self.getStylePropertyMeasuredValue(
                            ['text', 'lineHeight'],
                            properties[code]['lineHeight']['value'],
                            properties[code]['lineHeight']['measure']
                        );
                    }
                });

                api.each(values, function (key, value) {
                    if (value !== null)
                        result[key] = value;
                });

                return result;
            },
            'styleBackgroundColor': {
                'get': function () {
                    if (!api.isDeclared(this.model.properties.background.color))
                        return '#000000';

                    return this.model.properties.background.color;
                },
                'set': function (value) {
                    if (api.isEmpty(value))
                        return null;

                    this.model.properties.background.color = value;
                }
            },
            'type': function () {
                return this.model.getType();
            }
        },
        'created': function () {
            window.addEventListener('resize', this.resize);
        },
        'mounted': function () {
            var self = this;

            if (self.model.properties.text.font !== null)
                self.$root.registerFont(self.model.properties.text.font);

            if (!self.isInternal) {
                var interaction = interact(self.$el);

                interaction.on('mouseover', function (event) {
                    self.$root.hoverContainer(self.model);

                    event.preventDefault();
                    event.stopPropagation();
                });

                interaction.on('mouseleave', function (event) {
                    if (self.isRoot)
                        self.$root.removeHovering();

                    event.preventDefault();
                    event.stopPropagation();
                });

                interaction.on('click', function (event) {
                    var parent = event.target;

                    while (parent !== self.$el && parent !== null) {
                        if (parent === self.$refs.border || parent === self.$refs.content || parent === self.$refs.overlay) {
                            self.select();
                            break;
                        }

                        parent = parent.parentNode;
                    }

                    event.stopPropagation();
                });
            }

            self.node.width = self.$el.clientWidth;
        },
        'updated': function () {
            this.node.width = this.$el.clientWidth;
        },
        'destroyed': function () {
            window.removeEventListener('resize', this.resize);
        },
        'data': function () {
            return {
                'isBusy': false,
                'modelPropertiesHandling': false,
                'node': {
                    'width': null
                }
            };
        },
        'methods': {
            'beginBusy': function () {
                this.isBusy = true;
            },
            'endBusy': function () {
                this.isBusy = false;
            },
            'getStyleProperties': function () {
                return this.model.getStyleProperties();
            },
            'getStyleProperty': function (name) {
                return this.model.getStyleProperty(name);
            },
            'getStylePropertyMeasuredValue': function (name, value, measure) {
                if (!api.isDeclared(value))
                    return null;

                var property;
                var meta;

                if (api.isArray(name)) {
                    name = api.array.rebuild(name);
                    property = this.getStyleProperty(name.shift());

                    if (name.length > 0)
                        meta = api.object.getValue(property, name);
                } else {
                    property = this.getStyleProperty(name);
                    meta = property;
                }

                if (!api.isObject(meta) && !api.isArray(meta.measures))
                    return null;

                if (meta.measures.indexOf(measure) < 0)
                    measure = meta.measures[0];

                return api.toString(value) + api.toString(measure);
            },
            'addElementBefore': function () {
                if (this.canAddElementOutside)
                    return this.$root.addElement(this.$parent.model, this.order - 0.5);

                return Promise.reject();
            },
            'addElementInside': function () {
                if (this.canAddElementInside)
                    return this.$root.addElement(this.model, -0.5);

                return Promise.reject();
            },
            'addElementAfter': function () {
                if (this.canAddElementOutside)
                    return this.$root.addElement(this.$parent.model, this.order + 0.5);

                return Promise.reject();
            },
            'copy': function () {
                if (this.canBeCopy)
                    this.$root.storeContainerInBuffer(this.model, false);
            },
            'cut': function () {
                if (this.canBeCut)
                    this.$root.storeContainerInBuffer(this.model, true);
            },
            'pasteContainerBeforeFromBuffer': function () {
                if (this.canPasteContainerOutsideFromBuffer)
                    return this.$root.pasteContainerFromBuffer(this.$parent.model, this.order - 0.5);

                return false;
            },
            'pasteContainerInsideFromBuffer': function () {
                if (this.canPasteContainerInsideFromBuffer)
                    return this.$root.pasteContainerFromBuffer(this.model, -0.5);

                return false;
            },
            'pasteContainerAfterFromBuffer': function () {
                if (this.canPasteContainerOutsideFromBuffer)
                    return this.$root.pasteContainerFromBuffer(this.$parent.model, this.order + 0.5);

                return false;
            },
            'refresh': function () {
                var handler;

                if (this.canBeRefreshed) {
                    handler = function (components) {
                        api.each(components, function (index, component) {
                            if (
                                component.$options.name === 'v-editor-component' ||
                                component.$options.name === 'v-editor-block' ||
                                component.$options.name === 'v-editor-widget'
                            ) component.refresh();

                            handler(component.$children);
                        });
                    };

                    handler(this.$children);
                }
            },
            'remove': function () {
                if (this.canBeRemoved)
                    this.$root.removeContainer(this.model);
            },
            'orderUp': function () {
                if (this.canChangeOrder) {
                    this.order = this.order - 1.5;
                    this.model.parent.updateContainersOrder();
                }
            },
            'orderDown': function () {
                if (this.canChangeOrder) {
                    this.order = this.order + 1.5;
                    this.model.parent.updateContainersOrder();
                }
            },
            'openSettings': function () {
                this.$root.openElementSettings(this.model);
            },
            'openElementSettings': function () {
                if (this.canOpenElementSettings)
                    this.$root.openElementSettings(this.model.element);
            },
            'toggleDisplay': function () {
                if (this.canToggleDisplay)
                    this.model.display = !this.model.display;
            },
            'select': function () {
                if (this.canBeSelected)
                    this.$root.selectContainer(this.model);
            },
            'validateGridNumber': function (number) {
                number = api.toInteger(number);

                if (api.isNaN(number))
                    number = 0;

                return number;
            },
            'calculateGridStep': function (value) {
                if (this.gridType !== 'fixed') {
                    if (value < 2)
                        return 100;

                    return 100 / (value);
                } else {
                    return value;
                }
            },
            'roundGridCoordinate': function (coordinate, step) {
                if (!api.isNumber(step))
                    return coordinate;

                coordinate = api.toFloat(coordinate);

                if (api.isNaN(coordinate) || !api.isNumber(coordinate))
                    return null;

                var correction;

                correction = coordinate % step;

                if (correction !== 0) {
                    if (correction < step / 2) {
                        coordinate = coordinate - correction;
                    } else {
                        coordinate = coordinate + (step - correction);
                    }
                }

                return coordinate;
            },
            'resize': function () {
                this.node.width = this.$el.clientWidth;
            }
        },
        'props': {
            'model': {
                'type': models.Container,
                'required': true
            }
        },
        'watch': {
            'model.properties': {
                'handler': function (value) {
                    if (this.modelPropertiesHandling)
                        return;

                    this.modelPropertiesHandling = true;

                    api.object.scan(value, function (event) {
                        if (api.isString(event.value) && event.value.length === 0)
                            event.value = null;
                    });

                    this.modelPropertiesHandling = false;
                },
                'deep': true
            }/*,
            'model.properties.top.value': function (value) {
                if (
                    value !== null &&
                    value.length > 0 &&
                    this.model.properties.bottom.value !== null
                ) {
                    this.model.properties.height.value = null;
                } else {
                    if (this.isInGrid) {
                        if (this.$parent.gridType !== 'fixed') {
                            this.model.properties.top.measure = '%';
                        } else {
                            this.model.properties.top.measure = 'px';
                        }

                        this.model.properties.top.value = this.roundGridCoordinate(this.model.properties.top.value, this.$parent.gridStepHeight);
                    }
                }
            },
            'model.properties.right.value': function (value) {
                if (
                    value !== null &&
                    value.length > 0 &&
                    this.model.properties.left.value !== null
                ) {
                    this.model.properties.width.value = null;
                } else {
                    if (this.isInGrid) {
                        if (this.$parent.gridType !== 'fixed') {
                            this.model.properties.right.measure = '%';
                        } else {
                            this.model.properties.right.measure = 'px';
                        }

                        this.model.properties.right.value = this.roundGridCoordinate(this.model.properties.right.value, this.$parent.gridStepWidth);
                    }
                }
            },
            'model.properties.bottom.value': function (value) {
                if (
                    value !== null &&
                    value.length > 0 &&
                    this.model.properties.top.value !== null
                ) {
                    this.model.properties.height.value = null;
                } else {
                    if (this.isInGrid) {
                        if (this.$parent.gridType !== 'fixed') {
                            this.model.properties.bottom.measure = '%';
                        } else {
                            this.model.properties.bottom.measure = 'px';
                        }

                        this.model.properties.bottom.value = this.roundGridCoordinate(this.model.properties.bottom.value, this.$parent.gridStepHeight);
                    }
                }
            },
            'model.properties.left.value': function (value) {
                if (
                    value !== null &&
                    value.length > 0 &&
                    this.model.properties.right.value !== null
                ) {
                    this.model.properties.width.value = null;
                } else {
                    if (this.isInGrid) {
                        if (this.$parent.gridType !== 'fixed') {
                            this.model.properties.left.measure = '%';
                        } else {
                            this.model.properties.left.measure = 'px';
                        }

                        this.model.properties.left.value = this.roundGridCoordinate(this.model.properties.left.value, this.$parent.gridStepWidth);
                    }
                }
            },
            'model.properties.width.value': function (value) {
                if (
                    value != null &&
                    value.length > 0 &&
                    this.model.properties.left.value !== null &&
                    this.model.properties.right.value !== null
                ) {
                    this.model.properties.right.value = null;
                } else {
                    if (this.isInGrid) {
                        if (this.$parent.gridType !== 'fixed') {
                            this.model.properties.width.measure = '%';
                        } else {
                            this.model.properties.width.measure = 'px';
                        }

                        this.model.properties.width.value = this.roundGridCoordinate(this.model.properties.width.value, this.$parent.gridStepWidth);
                    }
                }
            },
            'model.properties.height.value': function (value) {
                if (
                    value !== null &&
                    value.length > 0 &&
                    this.model.properties.top.value !== null &&
                    this.model.properties.bottom.value !== null
                ) {
                    this.model.properties.bottom.value = null;
                } else {
                    if (this.isInGrid) {
                        if (this.$parent.gridType !== 'fixed') {
                            this.model.properties.height.measure = '%';
                        } else {
                            this.model.properties.height.measure = 'px';
                        }

                        this.model.properties.height.value = this.roundGridCoordinate(this.model.properties.height.value, this.$parent.gridStepHeight);
                    }
                }
            }*/
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-menu-tab-panel', 'name': 'interface-menu-tab-panel', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-menu-tab-panel'}};var component = (function () {
    return {
        'updated': function () {
            if (this.$refs.scrollbar)
                this.$refs.scrollbar.scrollTo({
                    'y': this.scrollbarPosition
                }, 0);
        },
        'data': function () {
            return {
                'scrollbarSettings': {
                    'vuescroll': {
                        'mode': 'native',
                        'sizeStrategy': 'percent',
                        'detectResize': true
                    },
                    'scrollPanel': {
                        'initialScrollY': false,
                        'initialScrollX': false,
                        'scrollingX': true,
                        'scrollingY': true,
                        'speed': 300
                    },
                    'bar': {
                        'onlyShowBarOnScroll': false,
                        'background': '#8F8F8F'
                    }
                },
                'scrollbarPosition': 0
            };
        },
        'computed': {
            'isActive': function () {
                return this.active;
            }
        },
        'props': {
            'active': {
                'type': Boolean,
                'required': true,
                'default': false
            }
        },
        'methods': {
            'handleScroll': function (vertical, horizontal, event) {
                this.scrollbarPosition = vertical.scrollTop;
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-interface-menu-tab-popup', 'name': 'interface-menu-tab-popup', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-interface-menu-tab-popup'}};var component = (function () {
    return {
        'computed': {
            'isActive': function () {
                return this.active;
            },
            'isCloseable': function () {
                return this.closeable;
            }
        },
        'data': function () {
            return {
                'active': false
            };
        },
        'props': {
            'code': {
                'type': String,
                'required': true
            },
            'closeable': {
                'type': Boolean,
                'required': false,
                'default': true
            }
        },
        'methods': {
            'adjust': function (node) {
                var self = this;

                if (self.isActive && node) {
                    self.$nextTick(function () {
                        self.$el.style.top = null;

                        var selfBounds = self.$el.getBoundingClientRect();
                        var nodeBounds = node.getBoundingClientRect();
                        var difference = nodeBounds.top - selfBounds.top;

                        if (difference > 0) {
                            if (window.innerHeight < difference + selfBounds.bottom) {
                                if (window.innerHeight > selfBounds.bottom + 4)
                                    self.$el.style.top = (window.innerHeight - selfBounds.bottom - 4) + 'px';
                            } else {
                                self.$el.style.top = difference + 'px';
                            }
                        }
                    });
                }
            },
            'open': function () {
                this.active = true;
            },
            'toggle': function () {
                this.active = !this.active;
            },
            'close': function () {
                this.active = false;
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-editor-container-grid', 'name': 'editor-container-grid', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-editor-container-grid'}};var component = (function () {
    return {
        'computed': {
            'normalizedWidth': function () {
                return this.validateNumber(this.width);
            },
            'widthLines': function () {
                var lines;

                if (this.type !== 'fixed') {
                    lines = this.countAdaptive(this.normalizedWidth);
                } else {
                    lines = this.countFixed(this.normalizedWidth, this.componentWidth);
                }

                return lines;
            },
            'widthStep': function () {
                if (this.type !== 'fixed') {
                    if (this.normalizedWidth < 2)
                        return 100;

                    return 100 / (this.normalizedWidth);
                } else {
                    return this.normalizedWidth;
                }
            },
            'normalizedHeight': function () {
                return this.validateNumber(this.height);
            },
            'heightLines': function () {
                var lines;

                if (this.type !== 'fixed') {
                    lines = this.countAdaptive(this.normalizedHeight);
                } else {
                    lines = this.countFixed(this.normalizedHeight, this.componentHeight);
                }

                return lines;
            },
            'heightStep': function () {
                if (this.type !== 'fixed') {
                    if (this.normalizedHeight < 2)
                        return 100;

                    return 100 / (this.normalizedHeight);
                } else {
                    return this.normalizedHeight;
                }
            },
            'measure': function () {
                return this.type === 'fixed' ? 'px' : '%';
            }
        },
        'props': {
            'width': {
                'required': false,
                'default': 2
            },
            'height': {
                'required': false,
                'default': 2
            },
            'type': {
                'required': false,
                'default': 'adaptive',
                'validator': function (value) {
                    return ['none', 'adaptive', 'fixed'].indexOf(value) !== -1;
                }
            }
        },
        'data': function () {
            return {
                'componentWidth': 0,
                'componentHeight': 0
            };
        },
        'methods': {
            'validateNumber': function (number) {
                number = api.toInteger(number);

                if (api.isNaN(number))
                    number = 0;

                return number;
            },
            'countAdaptive': function (quantity) {
                if (quantity < 1)
                    return [];

                var increment = 1;
                var counted = [];

                while (increment <= quantity - 1) {
                    counted.push(0);
                    increment++;
                }
                
                return counted;
            },
            'countFixed': function (step, value) {
                var quantity;
                var quantityInteger;
                var counted = [];
                var increment = 1;

                if (step < 1 || step >= value)
                    return counted;

                quantity = value / step;
                quantityInteger = api.toInteger(quantity);

                if (quantity > quantityInteger)
                    quantity = quantityInteger;
                else
                    quantity--;

                while (increment <= quantity) {
                    counted.push(0);
                    increment++;
                }

                return counted;
            },
            'getComponentSize': function () {
                this.componentWidth = this.$el.clientWidth;
                this.componentHeight = this.$el.clientHeight;
            }
        },
        'mounted': function () {
            this.getComponentSize();
        },
        'updated': function () {
            this.getComponentSize();
        }
    };
})();;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-editor-area', 'name': 'editor-area', 'data': 1, 'messages': [], 'template': {'id': 'vue-component-intec-editor-editor-area'}};var component = (function () {
    return {
        'computed': {
            'id': function () {
                return this.model.id;
            },
            'name': function () {
                return this.model.name;
            },
            'container': function () {
                return this.model.container;
            },
            'hasContainer': function () {
                return this.model.hasContainer();
            }
        },
        'props': {
            'model': {
                'type': models.elements.Area,
                'required': true
            }
        }
    };
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-editor-block', 'name': 'editor-block', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-editor-block'}};var component = (function () {
    return {
        'computed': {
            'id': function () {
                return this.model.id;
            },
            'content': function () {
                return this.model.content;
            },
            'isBusy': function () {
                return !this.isInitialized || this.isRefreshing;
            },
            'isInitialized': function () {
                return this.content !== null;
            }
        },
        'mounted': function () {
            var self = this;

            if (!self.isInitialized)
                self.refresh();

            if (self.isBusy)
                self.emitBeginBusy();

            self.isScriptsEvaluated = true;
            self.evaluateScripts();
        },
        'updated': function () {
            var self = this;

            if (!self.isScriptsEvaluated) {
                self.isScriptsEvaluated = true;
                self.evaluateScripts();
            }
        },
        'data': function () {
            return {
                'isRefreshing': false,
                'isScriptsEvaluated': false
            }
        },
        'methods': {
            'emitBeginBusy': function () {
                this.$emit('begin-busy')
            },
            'emitEndBusy': function () {
                this.$emit('end-busy');
            },
            'evaluateScripts': function () {
                var self = this;
                var container = self.$refs.content;

                if (container)
                    helpers.DOM.evaluateScripts(container.querySelectorAll('script'));
            },
            'requestContent': function () {
                var self = this;

                if (!api.isDeclared(self.model.id))
                    return Promise.reject();

                return self.$root.requestBlockContent(self.model.id);
            },
            'refreshContent': function () {
                var self = this;

                return self.requestContent().then(function (response) {
                    self.model.content = response;

                    return response;
                });
            },
            'refresh': function () {
                var self = this;

                if (self.isRefreshing)
                    return;

                self.isRefreshing = true;

                return Promise.all([
                    self.refreshContent()
                ]).then(function (responses) {
                    self.isRefreshing = false;

                    return responses;
                }, function (reason) {
                    self.isRefreshing = false;

                    return reason;
                });
            }
        },
        'props': {
            'model': {
                'type': models.elements.Block,
                'required': true
            }
        },
        'watch': {
            'id': function () {
                this.refresh();
            },
            'content': function () {
                this.isScriptsEvaluated = false;
            },
            'isBusy': function (value) {
                if (value) {
                    this.emitBeginBusy();
                } else {
                    this.emitEndBusy();
                }
            }
        }
    };
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-editor-component', 'name': 'editor-component', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-editor-component'}};var component = (function () {
    return {
        'computed': {
            'id': function () {
                return this.model.id;
            },
            'code': function () {
                return this.model.code;
            },
            'name': function () {
                return this.model.data ? this.model.data.name : null;
            },
            'template': {
                'get': function () {
                    return this.model.template;
                },
                'set': function (value) {
                    this.model.template = value;
                }
            },
            'isBusy': function () {
                return !this.isInitialized || this.isRefreshing;
            },
            'isInitialized': function () {
                return this.content !== null;
            },
            'properties': {
                'get': function () {
                    return this.model.properties;
                },
                'set': function (value) {
                    this.model.properties = value;
                }
            },
            'content': function () {
                return this.model.content;
            }
        },
        'mounted': function () {
            var self = this;

            if (!self.isInitialized)
                self.refresh();

            if (self.isBusy)
                self.emitBeginBusy();

            self.isScriptsEvaluated = true;
            self.evaluateScripts();
        },
        'updated': function () {
            var self = this;

            if (!self.isScriptsEvaluated) {
                self.isScriptsEvaluated = true;
                self.evaluateScripts();
            }
        },
        'data': function () {
            return {
                'isRefreshing': false,
                'isScriptsEvaluated': false
            }
        },
        'methods': {
            'emitBeginBusy': function () {
                this.$emit('begin-busy')
            },
            'emitEndBusy': function () {
                this.$emit('end-busy');
            },
            'evaluateScripts': function () {
                var self = this;
                var container = self.$refs.content;

                if (container)
                    helpers.DOM.evaluateScripts(container.querySelectorAll('script'));
            },
            'requestData': function () {
                var self = this;

                if (!api.isDeclared(self.model.code))
                    return Promise.reject();

                return self.$root.request('component.getData', {
                    'code': self.model.code,
                    'template': self.model.template
                });
            },
            'refreshData': function () {
                var self = this;

                return self.requestData().then(function (response) {
                    api.object.configure(self.data, response.data);

                    return self.data;
                });
            },
            'requestContent': function () {
                var self = this;

                if (!api.isDeclared(self.model.code))
                    return Promise.reject();

                return self.$root.request('component.getContent', {
                    'code': self.model.code,
                    'template': self.model.template,
                    'parameters': self.model.properties
                }, {
                    'environment': true,
                    'responseType': 'text'
                });
            },
            'refreshContent': function () {
                var self = this;

                return self.requestContent().then(function (response) {
                    self.model.content = response;

                    return response;
                });
            },
            'refreshRecursive': function () {
                var self = this;
            },
            'refresh': function () {
                var self = this;

                if (self.isRefreshing)
                    return;

                self.isRefreshing = true;

                return Promise.all([
                    self.refreshData(),
                    self.refreshContent()
                ]).then(function (responses) {
                    self.isRefreshing = false;

                    return responses;
                }, function (reason) {
                    self.isRefreshing = false;

                    return reason;
                });
            }
        },
        'props': {
            'model': {
                'type': models.elements.Component,
                'required': true
            }
        },
        'watch': {
            'code': function () {
                if (this.isInitialized)
                    this.refresh();
            },
            'content': function () {
                this.isScriptsEvaluated = false;
            },
            'isBusy': function (value) {
                if (value) {
                    this.emitBeginBusy();
                } else {
                    this.emitEndBusy();
                }
            },
            'properties': {
                'deep': true,
                'handler': function () {
                    if (this.isInitialized)
                        this.refresh();
                }
            },
            'template': function () {
                if (this.isInitialized)
                    this.refresh();
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-editor-variator', 'name': 'editor-variator', 'data': 1, 'messages': [], 'template': {'id': 'vue-component-intec-editor-editor-variator'}};var component = (function () {
    return {
        'computed': {
            'id': function () {
                return this.model.id;
            },
            'variant': {
                'get': function () {
                    return this.model.getVariant();
                },
                'set' : function (value) {
                    return this.model.setVariant(value)
                }
            },
            'hasVariant': function () {
                return this.model.hasVariant();
            },
            'variants': function () {
                return this.model.variants;
            }
        },
        'props': {
            'model': {
                'type': models.elements.Variator,
                'required': true
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-editor-widget', 'name': 'editor-widget', 'data': null, 'messages': [], 'template': {'id': 'vue-component-intec-editor-editor-widget'}};var component = (function () {
    return {
        'computed': {
            'code': function () {
                return this.model.code;
            },
            'template': function () {
                return this.model.template;
            },
            'component': function () {
                return this.model.component;
            },
            'isBusy': function () {
                return !this.isInitialized || this.isRefreshing || !this.isResourcesLoaded;
            },
            'isInitialized': function () {
                return this.component !== null;
            },
            'isLoaded': function () {
                return this.isInitialized && this.isResourcesLoaded;
            },
            'isResourcesLoaded': function () {
                return this.$root.isWidgetResourcesLoaded(this.code, this.template);
            },
            'widget': function () {
                return this.$root.useWidget(this.code, this.template);
            }
        },
        'mounted': function () {
            var self = this;

            if (!self.isInitialized)
                self.refresh();

            if (self.isBusy)
                self.emitBeginBusy();
        },
        'data': function () {
            return {
                'isRefreshing': false
            }
        },
        'methods': {
            'emitBeginBusy': function () {
                this.$emit('begin-busy')
            },
            'emitEndBusy': function () {
                this.$emit('end-busy');
            },
            'initialize': function () {

            },
            'refresh': function () {
                this.isRefreshing = true;

                if (this.widget)
                    this.model.component = this.widget.compileViewComponent(this.model);

                this.isRefreshing = false;

                return Promise.resolve();
            },
            'saveProperties': function (properties) {
                this.model.properties = properties;
            }
        },
        'props': {
            'model': {
                'type': models.elements.Widget,
                'required': true
            }
        },
        'watch': {
            'code': function () {
                this.refresh();
            },
            'isBusy': function (value) {
                if (value) {
                    this.emitBeginBusy();
                } else {
                    this.emitEndBusy();
                }
            },
            'template': function () {
                this.refresh();
            },
            'widget': function () {
                this.refresh();
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);(function (loader) {var meta = {'id': 'v-editor-variator-variant', 'name': 'editor-variator-variant', 'data': 1, 'messages': [], 'template': {'id': 'vue-component-intec-editor-editor-variator-variant'}};var component = (function () {
    return {
        'computed': {
            'id': function () {
                return this.model.id;
            },
            'code': {
                'get': function () {
                    return this.model.code;
                },
                'set': function (value) {
                    this.model.code = value;
                }
            },
            'container': {
                'get': function () {
                    return this.model.container;
                },
                'set': function (value) {
                    this.model.container = value;
                }
            },
            'hasContainer': function () {
                return this.model.hasContainer();
            }
        },
        'props': {
            'model': {
                'type': models.elements.Variant,
                'required': true
            }
        }
    }
})();
;component.template = '#' + meta.template.id;loader(meta.id, component);})(loader.extendComponents);return loader;})();
        application.extend({
            'el': '#editor',
            'components': components,
            'computed': {
                'pathMacros': function () {
                    return {
                        'TEMPLATE': this.path
                    };
                },
                'backgroundImageUrl': function () {
                    return this.replacePathMacros(this.selection.properties.background.image.url);
                },
                'hasSelectionWidget': function () {
                    return this.selectionWidget !== null;
                },
                'isBusy': function () {
                    return !this.isLoaded || this.isRefreshing || this.isLayoutChanging;
                },
                'isSelectionWidgetResourceLoaded': function () {
                    if (this.hasSelectionWidget)
                        return this.isWidgetResourcesLoaded(this.selection.element.code, this.selection.element.template);

                    return false;
                },
                'selectionWidget': function () {
                    if (this.hasSelection && this.selection.hasWidget())
                        return this.useWidget(this.selection.element.code, this.selection.element.template);

                    return null;
                }
            },
            'created': function () {
                var self = this;

                self.siteId = self.template.settings.siteId;
                self.$api = api;
                self.$localization = this.$options.localization;
                self.$links = this.$options.links;
                self.$gallery = new classes.Gallery(this);
                self.$resources = new classes.Resources(document);
                self.refresh().then(function () {
                    self.isLoaded = true;
                });
            },
            'mounted': function () {
                var self = this;

                self.interface.menu = self.$refs.menu;
                self.interface.dialogs.areaSelect = self.$refs.dialogsAreaSelect;
                self.interface.dialogs.blockConvert = self.$refs.dialogsBlockConvert;
                self.interface.dialogs.componentList = self.$refs.dialogsComponentList;
                self.interface.dialogs.componentSettings = self.$refs.dialogsComponentSettings;
                self.interface.dialogs.gallery = self.$refs.dialogsGallery;
                self.interface.dialogs.conditions = self.$refs.dialogsContainerConditions;
                self.interface.dialogs.containerPaste = self.$refs.dialogsContainerPaste;
                self.interface.dialogs.containerStructure = self.$refs.dialogsContainerStructure;
                self.interface.dialogs.containerScript = self.$refs.dialogsContainerScript;
            },
            'data': {
                'id': data.id,
                'code': data.code,
                'path': data.path,
                'name': data.name,
                'interface': {
                    'menu': null,
                    'dialogs': {
                        'areaSelect': null,
                        'blockConvert': null,
                        'componentList': null,
                        'componentSettings': null,
                        'gallery': null,
                        'conditions': null,
                        'containerPaste': null,
                        'containerScript': null,
                        'containerStructure': null
                    }
                },
                'settings': data.settings,
                'template': new models.Template(data.template),
                'isLayoutChanging': false,
                'isLoaded': false,
                'isRefreshing': false,
                'isSaving': false
            },
            'methods': {
                'refresh': function () {
                    var self = this;
                    var responses = [];

                    if (self.isRefreshing)
                        return;

                    self.isRefreshing = true;

                    return self.refreshSites().then(function (response) {
                        responses.push(response);

                        return Promise.all([
                            self.refreshAreas(),
                            self.refreshContainers(),
                            self.refreshFonts(),
                            self.refreshPresets(),
                            self.refreshLayouts(),
                            self.refreshWidgets()
                        ]).then(function (response) {
                            api.each(response, function (index, response) {
                                responses.push(response);
                            });

                            self.isRefreshing = false;

                            return responses;
                        }, function (reason) {
                            self.isRefreshing = false;

                            console.error('Error occurred during refresh');
                            console.log(reason);

                            return reason;
                        });
                    }, function (reason) {
                        self.isRefreshing = false;

                        console.error('Error occurred during refresh');
                        console.log(reason);

                        return reason;
                    });
                },
                'refreshElements': function () {
                    if (this.$refs.layout) {
                        api.each(this.$refs.layout.$children, function (index, component) {
                            if (component.$options.name === 'v-editor-layout-zone' && component.$refs.container)
                                component.$refs.container.refresh();
                        });
                    }
                },
                'replaceMacros': function (value, macros) {
                    var result = value;

                    api.each(macros, function (key, value) {
                        key = '#' + key + '#';

                        while (result.indexOf(key) !== -1)
                            result = result.replace(key, value);
                    });

                    return result;
                },
                'replacePathMacros': function (value) {
                    return this.replaceMacros(value, this.pathMacros);
                },
                'save': function () {
                    var self = this;
                    var data = {};

                    self.isSaving = true;
                    data.containers = [];
                    data.settings = api.extend({}, this.template.settings);

                    api.each(this.containers, function (index, container) {
                        data.containers.push(container.save(true));
                    });

                    return this.request('application.save', {
                        'data': JSON.stringify(data)
                    }).then(function (response) {
                        self.isSaving = false;

                        return response;
                    }, function (reason) {
                        self.isSaving = false;

                        return reason;
                    });
                },
                'gallerySelectItemCallback': function (item) {
                    this.selection.properties.background.image.url = item.value;
                },
                'propertiesClearBackgroundImage': function () {
                    this.selection.properties.background.image.url = null;
                }
            },
            'watch': {
                'site': function (site) {
                    var self = this;

                    if (site) {
                        self.template.settings.siteId = site.id;
                        self.refreshElements();
                    } else {
                        self.template.settings.siteId = null;
                    }
                }
            },
            'localization': new classes.Localization(data.localization),
            'links': new classes.Links(data.links),
            'vuetify': new Vuetify()
        });

        (function () {
            var variant;

            application.extend({
                'methods': {
                    'interfaceMenuTabsBlockConvert': function () {
                        this.interface.dialogs.blockConvert.open(this.selection.element);
                    },
                    'interfaceMenuTabsSettingsLayoutSet': function (layout) {
                        var self = this;

                        self.isLayoutChanging = true;
                        self.interface.menu.closeTab();
                        self.setLayout(layout.code).then(function () {
                            document.location.reload();
                        }, function () {
                            self.isLayoutChanging = false;
                        });
                    },
                    'interfaceMenuTabsVariatorVariantsAdd': function () {
                        var container = new models.Container({
                            'display': true
                        });

                        var variant = new models.elements.Variant();

                        container.parent = variant;
                        variant.name = this.$localization.getMessage('menu.items.variator.groups.settings.field.variants.new');
                        variant.parent = this.selection.element;
                    },
                    'interfaceMenuTabsVariatorVariantsRemove': function (variant) {
                        if (this.selection.element.getVariant() === variant)
                            this.selection.element.setVariant(null);

                        variant.parent = null;
                    },
                    'interfaceMenuTabsVariatorVariantsDragStart': function () {
                        variant = this.selection.element.getVariant();
                    },
                    'interfaceMenuTabsVariatorVariantsDragEnd': function () {
                        this.selection.element.setVariant(variant);
                        variant = undefined;
                    },
                    'interfaceMenuTabsWidgetsGroupToggle': function (group) {
                        if (this.presetsGroup === group)
                            this.presetsGroup = null;
                        else
                            this.presetsGroup = group;
                    }
                }
            });
        })();

        window.addEventListener('DOMContentLoaded', function () {
            application = application.compose();
            application = new Vue(application);

            window.application = application;
        });
    })(intec)
