"""مولّد تلقائياً — مكتبة pdfrw2 لـ APL.

مكتبة pdfrw للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdfrw، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDFRW2_FUNCS = {
    "بدفرو_باجيميرج_باج_ميرج": "pdfrw.pagemerge.PageMerge",
    "بدفرو_باجيميرج_باج_ميرج_أضف": "pdfrw.pagemerge.PageMerge.add",
    "بدفرو_باجيميرج_باج_ميرج_ريندير": "pdfrw.pagemerge.PageMerge.render",
    "بدفرو_باجيميرج_باج_ميرج_سيتباج": "pdfrw.pagemerge.PageMerge.setpage",
    "بدفرو_باجيميرج_ريكت_X_وبج": "pdfrw.pagemerge.RectXObj",
    "بدفرو_باجيميرج_ريكت_X_وبج_سكال": "pdfrw.pagemerge.RectXObj.scale",
    "بدفرو_بدفريدير_بدف_ريدير": "pdfrw.pdfreader.PdfReader",
    "بدفرو_بدفريدير_بدف_ريدير_اقرأ_كل": "pdfrw.pdfreader.PdfReader.read_all",
    "بدفرو_بدفريدير_بدف_ريدير_بادتوكين": "pdfrw.pdfreader.PdfReader.badtoken",
    "بدفرو_بدفريدير_بدف_ريدير_بارس_كسريف_تابل": "pdfrw.pdfreader.PdfReader.parse_xref_table",
    "بدفرو_بدفريدير_بدف_ريدير_بارس_كسريف_تدفق": "pdfrw.pdfreader.PdfReader.parse_xref_stream",
    "بدفرو_بدفريدير_بدف_ريدير_بارسيكسريف": "pdfrw.pdfreader.PdfReader.parsexref",
    "بدفرو_بدفريدير_بدف_ريدير_جلب_باج": "pdfrw.pdfreader.PdfReader.getPage",
    "بدفرو_بدفريدير_بدف_ريدير_حمّل_تدفق_وبجيكتس": "pdfrw.pdfreader.PdfReader.load_stream_objects",
    "بدفرو_بدفريدير_بدف_ريدير_ديكريبت_كل": "pdfrw.pdfreader.PdfReader.decrypt_all",
    "بدفرو_بدفريدير_بدف_ريدير_ريداري": "pdfrw.pdfreader.PdfReader.readarray",
    "بدفرو_بدفريدير_بدف_ريدير_ريدباجيس": "pdfrw.pdfreader.PdfReader.readpages",
    "بدفرو_بدفريدير_بدف_ريدير_ريدستريم": "pdfrw.pdfreader.PdfReader.readstream",
    "بدفرو_بدفريدير_بدف_ريدير_ريديكت": "pdfrw.pdfreader.PdfReader.readdict",
    "بدفرو_بدفريدير_بدف_ريدير_فيندستريم": "pdfrw.pdfreader.PdfReader.findstream",
    "بدفرو_بدفريدير_بدف_ريدير_فيندكسريف": "pdfrw.pdfreader.PdfReader.findxref",
    "بدفرو_بدفريدير_بدف_ريدير_فيندينديريكت": "pdfrw.pdfreader.PdfReader.findindirect",
    "بدفرو_بدفريدير_بدف_ريدير_لودينديريكت": "pdfrw.pdfreader.PdfReader.loadindirect",
    "بدفرو_بدفريدير_بدف_ريدير_ونكومبريس": "pdfrw.pdfreader.PdfReader.uncompress",
    "بدفرو_بدفريدير_بدف_ريدير_يمبتي_وبج": "pdfrw.pdfreader.PdfReader.empty_obj",
    "بدفرو_بدفوريتير_بدف_وريتير": "pdfrw.pdfwriter.PdfWriter",
    "بدفرو_بدفوريتير_بدف_وريتير_أضف_باج": "pdfrw.pdfwriter.PdfWriter.addPage",
    "بدفرو_بدفوريتير_بدف_وريتير_ادباج": "pdfrw.pdfwriter.PdfWriter.addpage",
    "بدفرو_بدفوريتير_بدف_وريتير_ادباجيس": "pdfrw.pdfwriter.PdfWriter.addpages",
    "بدفرو_بدفوريتير_بدف_وريتير_اكتب": "pdfrw.pdfwriter.PdfWriter.write",
    "بدفرو_بدفوريتير_بدف_وريتير_ماك_كانونيكال": "pdfrw.pdfwriter.PdfWriter.make_canonical",
    "بدفرو_بدفوريتير_فورمات_وبجيكتس": "pdfrw.pdfwriter.FormatObjects",
    "بدفرو_بدفوريتير_وسير_فمت": "pdfrw.pdfwriter.user_fmt",
    "بدفرو_بويلدكسوبج_باجيكسوبج": "pdfrw.buildxobj.pagexobj",
    "بدفرو_بويلدكسوبج_جلب_روتاتيون": "pdfrw.buildxobj.get_rotation",
    "بدفرو_بويلدكسوبج_جيتريكتس": "pdfrw.buildxobj.getrects",
    "بدفرو_بويلدكسوبج_دوكسوبج": "pdfrw.buildxobj.docxobj",
    "بدفرو_بويلدكسوبج_دوّر_بوينت": "pdfrw.buildxobj.rotate_point",
    "بدفرو_بويلدكسوبج_دوّر_ريكت": "pdfrw.buildxobj.rotate_rect",
    "بدفرو_بويلدكسوبج_ذاكرة_مؤقتة_X_وبج": "pdfrw.buildxobj.CacheXObj",
    "بدفرو_بويلدكسوبج_ذاكرة_مؤقتة_X_وبج_حمّل": "pdfrw.buildxobj.CacheXObj.load",
    "بدفرو_بويلدكسوبج_عرض_معلومات": "pdfrw.buildxobj.ViewInfo",
    "بدفرو_بي_23_ديفس_فروم_اري": "pdfrw.py23_diffs.from_array",
    "بدفرو_بي_23_ديفس_كونفيرت_حمّل": "pdfrw.py23_diffs.convert_load",
    "بدفرو_بي_23_ديفس_كونفيرت_ستور": "pdfrw.py23_diffs.convert_store",
    "بدفرو_توكينس_بدف_توكينس": "pdfrw.tokens.PdfTokens",
    "بدفرو_توكينس_بدف_توكينس_استثناء": "pdfrw.tokens.PdfTokens.exception",
    "بدفرو_توكينس_بدف_توكينس_التالي_افتراضي": "pdfrw.tokens.PdfTokens.next_default",
    "بدفرو_توكينس_بدف_توكينس_خطأ": "pdfrw.tokens.PdfTokens.error",
    "بدفرو_توكينس_بدف_توكينس_سيتستارت": "pdfrw.tokens.PdfTokens.setstart",
    "بدفرو_توكينس_بدف_توكينس_فيندبارين": "pdfrw.tokens.PdfTokens.findparen",
    "بدفرو_توكينس_بدف_توكينس_فيندتوك": "pdfrw.tokens.PdfTokens.findtok",
    "بدفرو_توكينس_بدف_توكينس_مسج": "pdfrw.tokens.PdfTokens.msg",
    "بدفرو_توكينس_بدف_توكينس_مولتيبل": "pdfrw.tokens.PdfTokens.multiple",
    "بدفرو_توكينس_بدف_توكينس_وارنينج": "pdfrw.tokens.PdfTokens.warning",
    "بدفرو_توكينس_لينيبوس": "pdfrw.tokens.linepos",
    "بدفرو_فيندوبجس_باج_بير_كسوبج": "pdfrw.findobjs.page_per_xobj",
    "بدفرو_فيندوبجس_تريفيال_كسوبجس": "pdfrw.findobjs.trivial_xobjs",
    "بدفرو_فيندوبجس_جد_وبجيكتس": "pdfrw.findobjs.find_objects",
    "بدفرو_فيندوبجس_وراب_وبجيكت": "pdfrw.findobjs.wrap_object",
    "بدفرو_كريبت_AES_كريبت_صفّي": "pdfrw.crypt.AESCryptFilter",
    "بدفرو_كريبت_AES_كريبت_صفّي_ديكريبت_بيانات": "pdfrw.crypt.AESCryptFilter.decrypt_data",
    "بدفرو_كريبت_RC_4_كريبت_صفّي": "pdfrw.crypt.RC4CryptFilter",
    "بدفرو_كريبت_RC_4_كريبت_صفّي_ديكريبت_بيانات": "pdfrw.crypt.RC4CryptFilter.decrypt_data",
    "بدفرو_كريبت_إنشاء_مفتاح": "pdfrw.crypt.create_key",
    "بدفرو_كريبت_إنشاء_وسير_هاش": "pdfrw.crypt.create_user_hash",
    "بدفرو_كريبت_تشيك_وسير_باسورد": "pdfrw.crypt.check_user_password",
    "بدفرو_كريبت_ديكريبت_وبجيكتس": "pdfrw.crypt.decrypt_objects",
    "بدفرو_كريبت_ستريموبجيكتس": "pdfrw.crypt.streamobjects",
    "بدفرو_كريبت_يدينتيتي_كريبت_صفّي": "pdfrw.crypt.IdentityCryptFilter",
    "بدفرو_كريبت_يدينتيتي_كريبت_صفّي_ديكريبت_بيانات": "pdfrw.crypt.IdentityCryptFilter.decrypt_data",
    "بدفرو_كومبريس_كومبريس": "pdfrw.compress.compress",
    "بدفرو_وبجيكتس_بدفاري_بدف_اري": "pdfrw.objects.pdfarray.PdfArray",
    "بدفرو_وبجيكتس_بدفاري_بدف_اري_احذف": "pdfrw.objects.pdfarray.PdfArray.remove",
    "بدفرو_وبجيكتس_بدفاري_بدف_اري_اسحب": "pdfrw.objects.pdfarray.PdfArray.pop",
    "بدفرو_وبجيكتس_بدفاري_بدف_اري_رتّب": "pdfrw.objects.pdfarray.PdfArray.sort",
    "بدفرو_وبجيكتس_بدفاري_بدف_اري_عدد": "pdfrw.objects.pdfarray.PdfArray.count",
    "بدفرو_وبجيكتس_بدفاري_بدف_اري_فهرس": "pdfrw.objects.pdfarray.PdfArray.index",
    "بدفرو_وبجيكتس_بدفديكت_بدف_قاموس": "pdfrw.objects.pdfdict.PdfDict",
    "بدفرو_وبجيكتس_بدفديكت_بدف_قاموس_اسحب": "pdfrw.objects.pdfdict.PdfDict.pop",
    "بدفرو_وبجيكتس_بدفديكت_بدف_قاموس_اسحب_عنصراً": "pdfrw.objects.pdfdict.PdfDict.popitem",
    "بدفرو_وبجيكتس_بدفديكت_بدف_قاموس_انسخ": "pdfrw.objects.pdfdict.PdfDict.copy",
    "بدفرو_وبجيكتس_بدفديكت_بدف_قاموس_جلب": "pdfrw.objects.pdfdict.PdfDict.get",
    "بدفرو_وبجيكتس_بدفديكت_بدف_قاموس_عناصر": "pdfrw.objects.pdfdict.PdfDict.items",
    "بدفرو_وبجيكتس_بدفديكت_بدف_قاموس_قيم": "pdfrw.objects.pdfdict.PdfDict.values",
    "بدفرو_وبجيكتس_بدفديكت_بدف_قاموس_مفاتيح": "pdfrw.objects.pdfdict.PdfDict.keys",
    "بدفرو_وبجيكتس_بدفديكت_بدف_قاموس_يتيرفالويس": "pdfrw.objects.pdfdict.PdfDict.itervalues",
    "بدفرو_وبجيكتس_بدفديكت_بدف_قاموس_يتيركيس": "pdfrw.objects.pdfdict.PdfDict.iterkeys",
    "بدفرو_وبجيكتس_بدفديكت_بدف_قاموس_يتيريتيمس": "pdfrw.objects.pdfdict.PdfDict.iteritems",
    "بدفرو_وبجيكتس_بدفديكت_ينديريكت_بدف_قاموس": "pdfrw.objects.pdfdict.IndirectPdfDict",
    "بدفرو_وبجيكتس_بدفسترينج_بدف_نص": "pdfrw.objects.pdfstring.PdfString",
    "بدفرو_وبجيكتس_بدفسترينج_بدف_نص_إلى_بايتات": "pdfrw.objects.pdfstring.PdfString.to_bytes",
    "بدفرو_وبجيكتس_بدفسترينج_بدف_نص_إلى_ونيكود": "pdfrw.objects.pdfstring.PdfString.to_unicode",
    "بدفرو_وبجيكتس_بدفسترينج_بدف_نص_ديكود": "pdfrw.objects.pdfstring.PdfString.decode",
    "بدفرو_وبجيكتس_بدفسترينج_بدف_نص_ديكود_ليتيرال": "pdfrw.objects.pdfstring.PdfString.decode_literal",
    "بدفرو_وبجيكتس_بدفسترينج_بدف_نص_ديكود_هيكس": "pdfrw.objects.pdfstring.PdfString.decode_hex",
    "بدفرو_وبجيكتس_بدفسترينج_بدف_نص_فروم_بايتات": "pdfrw.objects.pdfstring.PdfString.from_bytes",
    "بدفرو_وبجيكتس_بدفسترينج_بدف_نص_فروم_ونيكود": "pdfrw.objects.pdfstring.PdfString.from_unicode",
    "بدفرو_وبجيكتس_بدفسترينج_بدف_نص_ينكود": "pdfrw.objects.pdfstring.PdfString.encode",
    "بدفرو_وبجيكتس_بدفسترينج_بدف_نص_ينيت_ونيسكابيس": "pdfrw.objects.pdfstring.PdfString.init_unescapes",
    "بدفرو_وبجيكتس_بدفسترينج_بدف_نص_ينيت_يسكابيس": "pdfrw.objects.pdfstring.PdfString.init_escapes",
    "بدفرو_وبجيكتس_بدفسترينج_جد_بدفدوسينكودينج": "pdfrw.objects.pdfstring.find_pdfdocencoding",
    "بدفرو_وبجيكتس_بدفنام_أساس_بدف_اسم": "pdfrw.objects.pdfname.BasePdfName",
    "بدفرو_وبجيكتس_بدفنام_أساس_بدف_اسم_قسّم_إلى_ديكود": "pdfrw.objects.pdfname.BasePdfName.split_to_decode",
    "بدفرو_وبجيكتس_بدفنام_أساس_بدف_اسم_قسّم_إلى_ينكود": "pdfrw.objects.pdfname.BasePdfName.split_to_encode",
    "بدفرو_وبجيكتس_بدفوبجيكت_بدف_وبجيكت": "pdfrw.objects.pdfobject.PdfObject",
    "بدفرو_وبجيكتس_بدفينديريكت_بدف_ينديريكت": "pdfrw.objects.pdfindirect.PdfIndirect",
    "بدفرو_وبجيكتس_بدفينديريكت_بدف_ينديريكت_ريل_قيمة": "pdfrw.objects.pdfindirect.PdfIndirect.real_value",
    "بدفرو_ونكومبريس_ستريموبجيكتس": "pdfrw.uncompress.streamobjects",
    "بدفرو_ونكومبريس_فلات_بنج": "pdfrw.uncompress.flate_png",
    "بدفرو_ونكومبريس_فلات_بنج_يمبل": "pdfrw.uncompress.flate_png_impl",
    "بدفرو_ونكومبريس_ونكومبريس": "pdfrw.uncompress.uncompress",
    "بدفرو_يرورس_بدف_اوتبوت_خطأ": "pdfrw.errors.PdfOutputError",
    "بدفرو_يرورس_بدف_بارس_خطأ": "pdfrw.errors.PdfParseError",
    "بدفرو_يرورس_بدف_خطأ": "pdfrw.errors.PdfError",
    "بدفرو_يرورس_بدف_نوت_يمبليمينتيد_خطأ": "pdfrw.errors.PdfNotImplementedError",
}

PDFRW2_CONSTS = {
    "بدفرو_كريبت_HAS_كريبتو": "pdfrw.crypt.HAS_CRYPTO",
}

IMPORT_MODULES = ['pdfrw', 'pdfrw.buildxobj', 'pdfrw.compress', 'pdfrw.crypt', 'pdfrw.errors', 'pdfrw.findobjs', 'pdfrw.objects.pdfarray', 'pdfrw.objects.pdfdict', 'pdfrw.objects.pdfindirect', 'pdfrw.objects.pdfname', 'pdfrw.objects.pdfobject', 'pdfrw.objects.pdfstring', 'pdfrw.pagemerge', 'pdfrw.pdfreader', 'pdfrw.pdfwriter', 'pdfrw.py23_diffs', 'pdfrw.tokens', 'pdfrw.uncompress']
IMPORT_CHECK = r"(?<![\w.])(?:pdfrw)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDFRW2_HELP = [
    "# pdfrw2 - مكتبة pdfrw للغة APL",
]

_PDFRW2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdfrw2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDFRW2_CONSTS:
        return PDFRW2_CONSTS[word]
    if word in PDFRW2_FUNCS:
        return PDFRW2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDFRW2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDFRW2_TOKEN.sub(_pdfrw2_replace, text)
