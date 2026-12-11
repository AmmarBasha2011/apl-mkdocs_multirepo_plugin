"""مولّد تلقائياً — مكتبة mkdocs_multirepo_plugin لـ APL.

مكتبة mkdocs_multirepo_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_multirepo_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_MULTIREPO_PLUGIN_FUNCS = {
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_ريبو_إعداد": "mkdocs_multirepo_plugin.plugin.RepoConfig",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_ريبوس_إعداد_استثناء": "mkdocs_multirepo_plugin.plugin.ReposConfigException",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_إعداد": "mkdocs_multirepo_plugin.plugin.MultirepoConfig",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_بلوجين": "mkdocs_multirepo_plugin.plugin.MultirepoPlugin",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_بلوجين_ديريف_إعداد_يديت_وري": "mkdocs_multirepo_plugin.plugin.MultirepoPlugin.derive_config_edit_uri",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_بلوجين_سيتوب_يمبورتيد_ريبو": "mkdocs_multirepo_plugin.plugin.MultirepoPlugin.setup_imported_repo",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_بلوجين_عند_إعداد": "mkdocs_multirepo_plugin.plugin.MultirepoPlugin.on_config",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_بلوجين_عند_بوست_بويلد": "mkdocs_multirepo_plugin.plugin.MultirepoPlugin.on_post_build",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_بلوجين_عند_بويلد_خطأ": "mkdocs_multirepo_plugin.plugin.MultirepoPlugin.on_build_error",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_بلوجين_عند_فيليس": "mkdocs_multirepo_plugin.plugin.MultirepoPlugin.on_files",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_بلوجين_عند_ناف": "mkdocs_multirepo_plugin.plugin.MultirepoPlugin.on_nav",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_بلوجين_هاندل_ريبوس_يمبورت": "mkdocs_multirepo_plugin.plugin.MultirepoPlugin.handle_repos_import",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_بلوجين_هاندل_ناف_ريبوس_يمبورت": "mkdocs_multirepo_plugin.plugin.MultirepoPlugin.handle_nav_repos_import",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_بلوجين_هاندل_ناف_يمبورت": "mkdocs_multirepo_plugin.plugin.MultirepoPlugin.handle_nav_import",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_مولتيريبو_بلوجين_هاندل_يمبورتيد_ريبو": "mkdocs_multirepo_plugin.plugin.MultirepoPlugin.handle_imported_repo",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_ناف_ريبو_إعداد": "mkdocs_multirepo_plugin.plugin.NavRepoConfig",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_باتش_يكسيكوت": "mkdocs_multirepo_plugin.structure.batch_execute",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_باتش_يمبورت": "mkdocs_multirepo_plugin.structure.batch_import",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_بارس_ريبو_ورل": "mkdocs_multirepo_plugin.structure.parse_repo_url",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_بارس_يمبورت": "mkdocs_multirepo_plugin.structure.parse_import",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_جلب_فيليس": "mkdocs_multirepo_plugin.structure.get_files",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_جلب_يمبورت_ستمتس": "mkdocs_multirepo_plugin.structure.get_import_stmts",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_دوكس_ريبو": "mkdocs_multirepo_plugin.structure.DocsRepo",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_دوكس_ريبو_ترانسفورم_دوكس_دير": "mkdocs_multirepo_plugin.structure.DocsRepo.transform_docs_dir",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_دوكس_ريبو_جلب_يديت_ورل": "mkdocs_multirepo_plugin.structure.DocsRepo.get_edit_url",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_دوكس_ريبو_حمّل_إعداد": "mkdocs_multirepo_plugin.structure.DocsRepo.load_config",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_دوكس_ريبو_ضبط_يديت_وري": "mkdocs_multirepo_plugin.structure.DocsRepo.set_edit_uri",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_دوكس_ريبو_كيب_دوكس_دير": "mkdocs_multirepo_plugin.structure.DocsRepo.keep_docs_dir",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_دوكس_ريبو_يمبورت_دوكس": "mkdocs_multirepo_plugin.structure.DocsRepo.import_docs",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_ريبو": "mkdocs_multirepo_plugin.structure.Repo",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_ريبو_احذف_ريبو": "mkdocs_multirepo_plugin.structure.Repo.delete_repo",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_ريبو_حمّل_إعداد": "mkdocs_multirepo_plugin.structure.Repo.load_config",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_ريبو_سبارس_كلون": "mkdocs_multirepo_plugin.structure.Repo.sparse_clone",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_ريسولف_ناف_باثس": "mkdocs_multirepo_plugin.structure.resolve_nav_paths",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_ناف_يمبورت": "mkdocs_multirepo_plugin.structure.NavImport",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_ناف_يمبورت_ضبط_سيكتيون_قيمة": "mkdocs_multirepo_plugin.structure.NavImport.set_section_value",
    "مكدوكس_مولتيريبو_بلوجين_ستروكتور_هل_يامل_ملف": "mkdocs_multirepo_plugin.structure.is_yaml_file",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_احذف_بارينتس": "mkdocs_multirepo_plugin.util.remove_parents",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_اسينسيو_شغّل": "mkdocs_multirepo_plugin.util.asyncio_run",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_بارس_فيرسيون": "mkdocs_multirepo_plugin.util.parse_version",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_باش_استثناء": "mkdocs_multirepo_plugin.util.BashException",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_بروجريس_قائمة": "mkdocs_multirepo_plugin.util.ProgressList",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_بروجريس_قائمة_فهرس": "mkdocs_multirepo_plugin.util.ProgressList.index",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_بروجريس_قائمة_مارك_كومبليتيد": "mkdocs_multirepo_plugin.util.ProgressList.mark_completed",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_جلب_سرك_مسار_روت": "mkdocs_multirepo_plugin.util.get_src_path_root",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_جلب_سوبروسيس_شغّل_يكسترا_ارجس": "mkdocs_multirepo_plugin.util.get_subprocess_run_extra_args",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_جيت_استثناء": "mkdocs_multirepo_plugin.util.GitException",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_جيت_سوبورتس_سبارس_كلون": "mkdocs_multirepo_plugin.util.git_supports_sparse_clone",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_جيت_فيرسيون": "mkdocs_multirepo_plugin.util.git_version",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_فيرسيون": "mkdocs_multirepo_plugin.util.Version",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_فيرسيون_استثناء": "mkdocs_multirepo_plugin.util.VersionException",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_هل_نوافذ": "mkdocs_multirepo_plugin.util.is_windows",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_يكسيكوت_باش_سكريبت": "mkdocs_multirepo_plugin.util.execute_bash_script",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_يمبورت_دوكس_استثناء": "mkdocs_multirepo_plugin.util.ImportDocsException",
    "مكدوكس_مولتيريبو_بلوجين_وتيل_يمبورت_سينتاكس_خطأ": "mkdocs_multirepo_plugin.util.ImportSyntaxError",
}

MKDOCS_MULTIREPO_PLUGIN_CONSTS = {
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_افتراضي_برانتش": "mkdocs_multirepo_plugin.plugin.DEFAULT_BRANCH",
    "مكدوكس_مولتيريبو_بلوجين_بلوجين_يمبورت_ستاتيمينت": "mkdocs_multirepo_plugin.plugin.IMPORT_STATEMENT",
}

IMPORT_MODULES = ['mkdocs_multirepo_plugin', 'mkdocs_multirepo_plugin.plugin', 'mkdocs_multirepo_plugin.structure', 'mkdocs_multirepo_plugin.util']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_multirepo_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_MULTIREPO_PLUGIN_HELP = [
    "# mkdocs_multirepo_plugin - مكتبة mkdocs_multirepo_plugin للغة APL",
]

_MKDOCS_MULTIREPO_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_multirepo_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_MULTIREPO_PLUGIN_CONSTS:
        return MKDOCS_MULTIREPO_PLUGIN_CONSTS[word]
    if word in MKDOCS_MULTIREPO_PLUGIN_FUNCS:
        return MKDOCS_MULTIREPO_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_MULTIREPO_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_MULTIREPO_PLUGIN_TOKEN.sub(_mkdocs_multirepo_plugin_replace, text)
