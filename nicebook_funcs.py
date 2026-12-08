"""مولّد تلقائياً — مكتبة nicebook لـ APL.

مكتبة nicebook للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nicebook، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NICEBOOK_FUNCS = {
    "نيسيبوك_جينيراتور_جينيراتور": "nicebook.generator.Generator",
    "نيسيبوك_جينيراتور_جينيراتور_بروسيس_ديفيدير": "nicebook.generator.Generator.process_divider",
    "نيسيبوك_جينيراتور_جينيراتور_جينيرات": "nicebook.generator.Generator.generate",
    "نيسيبوك_ريفيرينك_ماناجير_ريفيرينك": "nicebook.reference_manager.Reference",
    "نيسيبوك_ريفيرينك_ماناجير_ريفيرينك_عشوائي_هاش": "nicebook.reference_manager.Reference.random_hash",
    "نيسيبوك_ريفيرينك_ماناجير_ريفيرينك_ماناجير": "nicebook.reference_manager.ReferenceManager",
    "نيسيبوك_ريفيرينك_ماناجير_ريفيرينك_ماناجير_أضف_ريفيرينك": "nicebook.reference_manager.ReferenceManager.add_reference",
    "نيسيبوك_ريفيرينك_ماناجير_ريفيرينك_ماناجير_جلب_ريفيرينك": "nicebook.reference_manager.ReferenceManager.get_reference",
    "نيسيبوك_ريفيرينك_ماناجير_ريفيرينك_ماناجير_جلب_ور_إنشاء_ريفيرينك": "nicebook.reference_manager.ReferenceManager.get_or_create_reference",
    "نيسيبوك_ريفيرينك_ماناجير_ريفيرينك_ماناجير_جينيرات_انتشور": "nicebook.reference_manager.ReferenceManager.generate_anchor",
    "نيسيبوك_ريفيرينك_ماناجير_ريفيرينك_ماناجير_جينيرات_ريفيرينسينج_لينك": "nicebook.reference_manager.ReferenceManager.generate_referencing_link",
    "نيسيبوك_ريفيرينك_ماناجير_ريفيرينك_ماناجير_ريسولف_ابسولوت_ملف_مسار": "nicebook.reference_manager.ReferenceManager.resolve_absolute_file_path",
    "نيسيبوك_ريفيرينك_ماناجير_ريفيرينك_ماناجير_فيل_ساف": "nicebook.reference_manager.ReferenceManager.fail_safe",
    "نيسيبوك_ريفيرينك_ماناجير_ريفيرينك_ماناجير_كالكولات_ريفيرينك_قيمة": "nicebook.reference_manager.ReferenceManager.calculate_reference_value",
    "نيسيبوك_ريفيرينك_ماناجير_ريفيرينك_ماناجير_نص_إلى_مد_انتشور": "nicebook.reference_manager.ReferenceManager.string_to_md_anchor",
    "نيسيبوك_ستيلير_ستيلير": "nicebook.styler.Styler",
    "نيسيبوك_ستيلير_ستيلير_جينيرات_ستيليس": "nicebook.styler.Styler.generate_styles",
    "نيسيبوك_ستيلير_ستيلير_ريجيستير_فونت": "nicebook.styler.Styler.register_font",
    "نيسيبوك_كلي_مين": "nicebook.cli.main",
    "نيسيبوك_كومبونينتس_بيتير_يماج_بيتير_يماج": "nicebook.components.better_image.BetterImage",
    "نيسيبوك_كومبونينتس_بيتير_يماج_بيتير_يماج_بروسيس_ليجيند": "nicebook.components.better_image.BetterImage.process_legend",
    "نيسيبوك_كومبونينتس_بيتير_يماج_بيتير_يماج_ريسيزيد_يماج": "nicebook.components.better_image.BetterImage.resized_image",
    "نيسيبوك_كومبونينتس_تشيكبوكس_تشيكبوكس": "nicebook.components.checkbox.Checkbox",
    "نيسيبوك_كومبونينتس_تشيكبوكس_تشيكبوكس_دراو": "nicebook.components.checkbox.Checkbox.draw",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف": "nicebook.components.rich_paragraph.RichParagraph",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_أضف_بولد_نص": "nicebook.components.rich_paragraph.RichParagraph.add_bold_text",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_أضف_بولد_يتاليك_نص": "nicebook.components.rich_paragraph.RichParagraph.add_bold_italic_text",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_أضف_جديد_سطر": "nicebook.components.rich_paragraph.RichParagraph.add_new_line",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_أضف_ستريكيثراوغ_نص": "nicebook.components.rich_paragraph.RichParagraph.add_strikethrough_text",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_أضف_سوبسكريبت_نص": "nicebook.components.rich_paragraph.RichParagraph.add_subscript_text",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_أضف_سوبيرسكريبت": "nicebook.components.rich_paragraph.RichParagraph.add_superscript",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_أضف_كود_نص": "nicebook.components.rich_paragraph.RichParagraph.add_code_text",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_أضف_لينك": "nicebook.components.rich_paragraph.RichParagraph.add_link",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_أضف_نص": "nicebook.components.rich_paragraph.RichParagraph.add_text",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_أضف_ونديرلين_نص": "nicebook.components.rich_paragraph.RichParagraph.add_underline_text",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_أضف_يتاليك_نص": "nicebook.components.rich_paragraph.RichParagraph.add_italic_text",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_بروسيس": "nicebook.components.rich_paragraph.RichParagraph.process",
    "نيسيبوك_كومبونينتس_ريتش_باراجراف_ريتش_باراجراف_سانيتيز": "nicebook.components.rich_paragraph.RichParagraph.sanitize",
    "نيسيبوك_كونفيجس_إلى_C": "nicebook.configs.ToC",
    "نيسيبوك_كونفيجس_بودي": "nicebook.configs.Body",
    "نيسيبوك_كونفيجس_تابل_هيدير": "nicebook.configs.TableHeader",
    "نيسيبوك_كونفيجس_تابليس": "nicebook.configs.Tables",
    "نيسيبوك_كونفيجس_تيتل_باج": "nicebook.configs.TitlePage",
    "نيسيبوك_كونفيجس_تيتل_باج_اوثور": "nicebook.configs.TitlePageAuthor",
    "نيسيبوك_كونفيجس_تيتل_باج_تيتل": "nicebook.configs.TitlePageTitle",
    "نيسيبوك_كونفيجس_تيتل_باج_سوبجيكت": "nicebook.configs.TitlePageSubject",
    "نيسيبوك_كونفيجس_دوكومينت": "nicebook.configs.Document",
    "نيسيبوك_كونفيجس_دوكومينت_جلب_باج_حجم": "nicebook.configs.Document.get_page_size",
    "نيسيبوك_كونفيجس_ديفيديرس": "nicebook.configs.Dividers",
    "نيسيبوك_كونفيجس_سيتينجس": "nicebook.configs.Settings",
    "نيسيبوك_كونفيجس_كود": "nicebook.configs.Code",
    "نيسيبوك_كونفيجس_كود_هيغليغت": "nicebook.configs.CodeHighlight",
    "نيسيبوك_كونفيجس_كونفيجس": "nicebook.configs.Configs",
    "نيسيبوك_كونفيجس_كونفيجس_جينيرات_إعداد_ملف": "nicebook.configs.Configs.generate_config_file",
    "نيسيبوك_كونفيجس_كونفيجس_جينيرات_افتراضي_إعداد_ملف": "nicebook.configs.Configs.generate_default_config_file",
    "نيسيبوك_كونفيجس_لينكس": "nicebook.configs.Links",
    "نيسيبوك_كونفيجس_مارجين": "nicebook.configs.Margin",
    "نيسيبوك_كونفيجس_ميتاداتا": "nicebook.configs.Metadata",
    "نيسيبوك_كونفيجس_نص_باسيكس": "nicebook.configs.TextBasics",
    "نيسيبوك_كونفيجس_هيدير_فوتير": "nicebook.configs.HeaderFooter",
    "نيسيبوك_كونفيجس_هيدير_فوتير_سيد": "nicebook.configs.HeaderFooterSide",
    "نيسيبوك_كونفيجس_هيدينج": "nicebook.configs.Heading",
    "نيسيبوك_كونفيجس_يماج_توك": "nicebook.configs.ImageToc",
    "نيسيبوك_كونفيجس_يماجيس": "nicebook.configs.Images",
    "نيسيبوك_نيسيبوك_دوك_تيمبلات_نيك_بوك_تيمبلات": "nicebook.nicebook_doc_template.NiceBookTemplate",
    "نيسيبوك_نيسيبوك_دوك_تيمبلات_نيك_بوك_تيمبلات_أضف_باراجراف_إلى_توك": "nicebook.nicebook_doc_template.NiceBookTemplate.add_paragraph_to_toc",
    "نيسيبوك_نيسيبوك_دوك_تيمبلات_نيك_بوك_تيمبلات_أضف_يماج_إلى_توك": "nicebook.nicebook_doc_template.NiceBookTemplate.add_image_to_toc",
    "نيسيبوك_نيسيبوك_دوك_تيمبلات_نيك_بوك_تيمبلات_بعد_فلوابل": "nicebook.nicebook_doc_template.NiceBookTemplate.afterFlowable",
    "نيسيبوك_نيسيبوك_دوك_تيمبلات_نيك_بوك_تيمبلات_تشيك_فلوابل_فور_توك": "nicebook.nicebook_doc_template.NiceBookTemplate.check_flowable_for_toc",
    "نيسيبوك_نيسيبوك_دوك_تيمبلات_نيك_بوك_تيمبلات_ريجيستير_توك": "nicebook.nicebook_doc_template.NiceBookTemplate.register_toc",
    "نيسيبوك_نيسيبوك_دوك_تيمبلات_نيك_بوك_تيمبلات_ريجيستير_يماج_توك": "nicebook.nicebook_doc_template.NiceBookTemplate.register_image_toc",
    "نيسيبوك_نيسيبوك_دوك_تيمبلات_نيك_بوك_تيمبلات_عند_أول_باج": "nicebook.nicebook_doc_template.NiceBookTemplate.on_first_page",
    "نيسيبوك_نيسيبوك_دوك_تيمبلات_نيك_بوك_تيمبلات_عند_لاتير_باجيس": "nicebook.nicebook_doc_template.NiceBookTemplate.on_later_pages",
    "نيسيبوك_نيسيبوك_دوك_تيمبلات_نيك_بوك_تيمبلات_كالكولات_باج_رقم": "nicebook.nicebook_doc_template.NiceBookTemplate.calculate_page_number",
    "نيسيبوك_وتيلس_رقم_إلى_رومان": "nicebook.utils.number_to_roman",
    "نيسيبوك_وتيلس_رقم_إلى_ليتير": "nicebook.utils.number_to_letter",
}

NICEBOOK_CONSTS = {
    "نيسيبوك_كومبونينتس_بيتير_يماج_بيتير_يماج_LAST_INDEX": "nicebook.components.better_image.BetterImage.LAST_INDEX",
    "نيسيبوك_كونفيجس_كونفيجس_افتراضي_FILE_NAME": "nicebook.configs.Configs.DEFAULT_FILE_NAME",
}

IMPORT_MODULES = ['nicebook', 'nicebook.cli', 'nicebook.components.better_image', 'nicebook.components.checkbox', 'nicebook.components.rich_paragraph', 'nicebook.configs', 'nicebook.generator', 'nicebook.nicebook_doc_template', 'nicebook.reference_manager', 'nicebook.styler', 'nicebook.utils']
IMPORT_CHECK = r"(?<![\w.])(?:nicebook)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NICEBOOK_HELP = [
    "# nicebook - مكتبة nicebook للغة APL",
]

_NICEBOOK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nicebook_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NICEBOOK_CONSTS:
        return NICEBOOK_CONSTS[word]
    if word in NICEBOOK_FUNCS:
        return NICEBOOK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NICEBOOK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NICEBOOK_TOKEN.sub(_nicebook_replace, text)
