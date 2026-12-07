"""مولّد تلقائياً — مكتبة lume_base لـ APL.

مكتبة lume للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lume، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LUME_BASE_FUNCS = {
    "لوم_أساس_أساس": "lume.base.Base",
    "لوم_أساس_أساس_إلى_هدف_5": "lume.base.Base.to_hdf5",
    "لوم_أساس_أساس_ارتشيف": "lume.base.Base.archive",
    "لوم_أساس_أساس_انسخ": "lume.base.Base.copy",
    "لوم_أساس_أساس_حمّل_ارتشيف": "lume.base.Base.load_archive",
    "لوم_أساس_أساس_ريسيت": "lume.base.Base.reset",
    "لوم_أساس_أساس_شغّل": "lume.base.Base.run",
    "لوم_أساس_أساس_فبرينت": "lume.base.Base.vprint",
    "لوم_أساس_أساس_فروم_هدف_5": "lume.base.Base.from_hdf5",
    "لوم_أساس_أساس_فروم_يامل": "lume.base.Base.from_yaml",
    "لوم_أساس_أساس_فينجيربرينت": "lume.base.Base.fingerprint",
    "لوم_أساس_أساس_كونفيجور": "lume.base.Base.configure",
    "لوم_أساس_كوماند_غلاف": "lume.base.CommandWrapper",
    "لوم_أساس_كوماند_غلاف_اكتب_ينبوت": "lume.base.CommandWrapper.write_input",
    "لوم_أساس_كوماند_غلاف_بلوت": "lume.base.CommandWrapper.plot",
    "لوم_أساس_كوماند_غلاف_جلب_شغّل_سكريبت": "lume.base.CommandWrapper.get_run_script",
    "لوم_أساس_كوماند_غلاف_حمّل_اوتبوت": "lume.base.CommandWrapper.load_output",
    "لوم_أساس_كوماند_غلاف_حمّل_ينبوت": "lume.base.CommandWrapper.load_input",
    "لوم_أساس_كوماند_غلاف_ريسيت": "lume.base.CommandWrapper.reset",
    "لوم_أساس_كوماند_غلاف_سيتوب_وركدير": "lume.base.CommandWrapper.setup_workdir",
    "لوم_أساس_كوماند_غلاف_فروم_ارتشيف": "lume.base.CommandWrapper.from_archive",
    "لوم_أساس_كوماند_غلاف_ينبوت_بارسير": "lume.base.CommandWrapper.input_parser",
    "لوم_اكتيونس_اقرأ_فقط_اكتيون_فاريابل": "lume.actions.ReadOnlyActionVariable",
    "لوم_اكتيونس_اقرأ_فقط_اكتيون_ميكسين": "lume.actions.ReadOnlyActionMixin",
    "لوم_اكتيونس_اكتيون": "lume.actions.Action",
    "لوم_اكتيونس_اكتيون_موديل": "lume.actions.ActionModel",
    "لوم_اكتيونس_اكتيون_موديل_ريجيستير_اكتيون_فاريابل": "lume.actions.ActionModel.register_action_variable",
    "لوم_اكتيونس_اكتيون_موديل_ريسيت": "lume.actions.ActionModel.reset",
    "لوم_اكتيونس_اكتيون_موديل_ونريجيستير_اكتيون_فاريابل": "lume.actions.ActionModel.unregister_action_variable",
    "لوم_اكتيونس_وريتابل_اكتيون_فاريابل": "lume.actions.WritableActionVariable",
    "لوم_اكتيونس_وريتابل_اكتيون_ميكسين": "lume.actions.WritableActionMixin",
    "لوم_بارسيرس_أرقام_تري_صحيح": "lume.parsers.numbers.try_int",
    "لوم_بارسيرس_أرقام_تري_منطقي": "lume.parsers.numbers.try_bool",
    "لوم_بارسيرس_أرقام_رقم": "lume.parsers.numbers.number",
    "لوم_بارسيرس_أرقام_يسبول": "lume.parsers.numbers.isbool",
    "لوم_بارسيرس_أرقام_يسفلوت": "lume.parsers.numbers.isfloat",
    "لوم_بارسيرس_ناميليست_بارس_سيمبل_ناميليست": "lume.parsers.namelist.parse_simple_namelist",
    "لوم_بارسيرس_ناميليست_بارس_ونروليد_ناميليست": "lume.parsers.namelist.parse_unrolled_namelist",
    "لوم_بارسيرس_ناميليست_كلين_ناميليست_مفتاح_قيمة": "lume.parsers.namelist.clean_namelist_key_value",
    "لوم_بارسيرس_ناميليست_ناميليست_أسطر": "lume.parsers.namelist.namelist_lines",
    "لوم_بارسيرس_ناميليست_ونرول_ناميليست_سطر": "lume.parsers.namelist.unroll_namelist_line",
    "لوم_تولس_جد_يكسيكوتابل": "lume.tools.find_executable",
    "لوم_تولس_فول_مسار": "lume.tools.full_path",
    "لوم_تولس_فينجيربرينت": "lume.tools.fingerprint",
    "لوم_تولس_ماك_يكسيكوتابل": "lume.tools.make_executable",
    "لوم_تولس_ناتيف_نوع": "lume.tools.native_type",
    "لوم_تولس_نب_ينكودير": "lume.tools.NpEncoder",
    "لوم_تولس_نب_ينكودير_افتراضي": "lume.tools.NpEncoder.default",
    "لوم_تولس_يسوتيم": "lume.tools.isotime",
    "لوم_تولس_يكسيكوت": "lume.tools.execute",
    "لوم_تولس_يكسيكوت_2": "lume.tools.execute2",
    "لوم_ستاجيد_موديل_ستاجيد_موديل": "lume.staged_model.StagedModel",
    "لوم_ستاجيد_موديل_ستاجيد_موديل_ريسيت": "lume.staged_model.StagedModel.reset",
    "لوم_ستاجيد_موديل_ستاجيد_موديل_شغّل_بدء_إلى_نهاية": "lume.staged_model.StagedModel.run_start_to_end",
    "لوم_ستاجيد_موديل_ستاجيد_موديل_فاليدات_لوم_موديل_ينستانسيس": "lume.staged_model.StagedModel.validate_lume_model_instances",
    "لوم_ستاجيد_موديل_ستاجيد_موديل_كويرك_يفالواتيد_ونك": "lume.staged_model.StagedModel.coerce_evaluated_once",
    "لوم_ستاجيد_موديل_فينال_بارتيكليس_ميكس_ين": "lume.staged_model.FinalParticlesMixIn",
    "لوم_ستاجيد_موديل_ينيتيال_بارتيكليس_ميكس_ين": "lume.staged_model.InitialParticlesMixIn",
    "لوم_سيرياليزيرس_أساس_سيرياليزير_أساس": "lume.serializers.base.SerializerBase",
    "لوم_سيرياليزيرس_أساس_سيرياليزير_أساس_ديسيرياليز": "lume.serializers.base.SerializerBase.deserialize",
    "لوم_سيرياليزيرس_أساس_سيرياليزير_أساس_سيرياليز": "lume.serializers.base.SerializerBase.serialize",
    "لوم_سيرياليزيرس_أساس_كلاس_ينيت_خطأ": "lume.serializers.base.ClassInitError",
    "لوم_سيرياليزيرس_أساس_مودول_يمبورت_خطأ": "lume.serializers.base.ModuleImportError",
    "لوم_سيرياليزيرس_هدف_5_HDF_5_سيرياليزير": "lume.serializers.hdf5.HDF5Serializer",
    "لوم_سيرياليزيرس_هدف_5_HDF_5_سيرياليزير_ديسيرياليز": "lume.serializers.hdf5.HDF5Serializer.deserialize",
    "لوم_سيرياليزيرس_هدف_5_HDF_5_سيرياليزير_سيرياليز": "lume.serializers.hdf5.HDF5Serializer.serialize",
    "لوم_فاريابليس_بارتيكل_جمّع_بارتيكل_جمّع_فاريابل": "lume.variables.particle_group.ParticleGroupVariable",
    "لوم_فاريابليس_بارتيكل_جمّع_بارتيكل_جمّع_فاريابل_فاليدات_قيمة": "lume.variables.particle_group.ParticleGroupVariable.validate_value",
    "لوم_فاريابليس_سكالار_سكالار_فاريابل": "lume.variables.scalar.ScalarVariable",
    "لوم_فاريابليس_سكالار_سكالار_فاريابل_صحيح_T": "lume.variables.scalar.ScalarVariable[~IntT]",
    "لوم_فاريابليس_سكالار_سكالار_فاريابل_فاليدات_افتراضي_قيمة": "lume.variables.scalar.ScalarVariable.validate_default_value",
    "لوم_فاريابليس_سكالار_سكالار_فاريابل_فاليدات_قيمة": "lume.variables.scalar.ScalarVariable.validate_value",
    "لوم_فاريابليس_سكالار_سكالار_فاريابل_فاليدات_قيمة_مدى": "lume.variables.scalar.ScalarVariable.validate_value_range",
    "لوم_فاريابليس_صحيح_صحيح_فاريابل": "lume.variables.int.IntVariable",
    "لوم_فاريابليس_فاريابل_إعداد_ينوم": "lume.variables.variable.ConfigEnum",
    "لوم_فاريابليس_فاريابل_فاريابل": "lume.variables.variable.Variable",
    "لوم_فاريابليس_فاريابل_فاريابل_فاليدات_قيمة": "lume.variables.variable.Variable.validate_value",
    "لوم_فاريابليس_فاريابل_فاريابل_موديل_فرّغ": "lume.variables.variable.Variable.model_dump",
    "لوم_فاريابليس_منطقي_منطقي_فاريابل": "lume.variables.bool.BoolVariable",
    "لوم_فاريابليس_منطقي_منطقي_فاريابل_فاليدات_افتراضي_قيمة": "lume.variables.bool.BoolVariable.validate_default_value",
    "لوم_فاريابليس_منطقي_منطقي_فاريابل_فاليدات_قيمة": "lume.variables.bool.BoolVariable.validate_value",
    "لوم_فاريابليس_ندفاريابل_ND_فاريابل": "lume.variables.ndvariable.NDVariable",
    "لوم_فاريابليس_ندفاريابل_ND_فاريابل_سيرياليز_افتراضي_قيمة": "lume.variables.ndvariable.NDVariable.serialize_default_value",
    "لوم_فاريابليس_ندفاريابل_ND_فاريابل_سيرياليز_دتيب": "lume.variables.ndvariable.NDVariable.serialize_dtype",
    "لوم_فاريابليس_ندفاريابل_ND_فاريابل_فاليدات_افتراضي_قيمة": "lume.variables.ndvariable.NDVariable.validate_default_value",
    "لوم_فاريابليس_ندفاريابل_ND_فاريابل_فاليدات_دتيب_فيلد": "lume.variables.ndvariable.NDVariable.validate_dtype_field",
    "لوم_فاريابليس_ندفاريابل_ND_فاريابل_فاليدات_قيمة": "lume.variables.ndvariable.NDVariable.validate_value",
    "لوم_فاريابليس_ندفاريابل_ND_فاريابل_كويرك_افتراضي_قيمة": "lume.variables.ndvariable.NDVariable.coerce_default_value",
    "لوم_فاريابليس_نص_نص_فاريابل": "lume.variables.str.StrVariable",
    "لوم_فاريابليس_نص_نص_فاريابل_فاليدات_افتراضي_قيمة": "lume.variables.str.StrVariable.validate_default_value",
    "لوم_فاريابليس_نص_نص_فاريابل_فاليدات_طول_باوندس": "lume.variables.str.StrVariable.validate_length_bounds",
    "لوم_فاريابليس_نص_نص_فاريابل_فاليدات_طول_مدى": "lume.variables.str.StrVariable.validate_length_range",
    "لوم_فاريابليس_نص_نص_فاريابل_فاليدات_قيمة": "lume.variables.str.StrVariable.validate_value",
    "لوم_فاريابليس_ينوم_ينوم_فاريابل": "lume.variables.enum.EnumVariable",
    "لوم_فاريابليس_ينوم_ينوم_فاريابل_فاليدات_افتراضي_قيمة": "lume.variables.enum.EnumVariable.validate_default_value",
    "لوم_فاريابليس_ينوم_ينوم_فاريابل_فاليدات_خيارات": "lume.variables.enum.EnumVariable.validate_options",
    "لوم_فاريابليس_ينوم_ينوم_فاريابل_فاليدات_قيمة": "lume.variables.enum.EnumVariable.validate_value",
    "لوم_موديل_LUME_موديل": "lume.model.LUMEModel",
    "لوم_موديل_LUME_موديل_جلب": "lume.model.LUMEModel.get",
    "لوم_موديل_LUME_موديل_جلب_قيمة": "lume.model.LUMEModel.get_value",
    "لوم_موديل_LUME_موديل_ريسيت": "lume.model.LUMEModel.reset",
    "لوم_موديل_LUME_موديل_ضبط": "lume.model.LUMEModel.set",
    "لوم_موديل_LUME_موديل_ضبط_قيمة": "lume.model.LUMEModel.set_value",
    "لوم_يكسيبتيونس_اقرأ_فقط_خطأ": "lume.exceptions.ReadOnlyError",
}

LUME_BASE_CONSTS = {
    "لوم_أساس_كوماند_غلاف_MPI_RUN": "lume.base.CommandWrapper.MPI_RUN",
    "لوم_أساس_كوماند_غلاف_كوماند": "lume.base.CommandWrapper.COMMAND",
    "لوم_أساس_كوماند_غلاف_كوماند_MPI": "lume.base.CommandWrapper.COMMAND_MPI",
    "لوم_سيرياليزيرس_هدف_5_TYPE_تشيكينج": "lume.serializers.hdf5.TYPE_CHECKING",
    "لوم_فاريابليس_فاريابل_إعداد_ينوم_ERROR": "lume.variables.variable.ConfigEnum.ERROR",
    "لوم_فاريابليس_فاريابل_إعداد_ينوم_NULL": "lume.variables.variable.ConfigEnum.NULL",
    "لوم_فاريابليس_فاريابل_إعداد_ينوم_WARN": "lume.variables.variable.ConfigEnum.WARN",
}

IMPORT_MODULES = ['lume', 'lume.actions', 'lume.base', 'lume.exceptions', 'lume.model', 'lume.parsers.namelist', 'lume.parsers.numbers', 'lume.serializers.base', 'lume.serializers.hdf5', 'lume.staged_model', 'lume.tools', 'lume.variables.bool', 'lume.variables.enum', 'lume.variables.int', 'lume.variables.ndvariable', 'lume.variables.particle_group', 'lume.variables.scalar', 'lume.variables.str', 'lume.variables.variable']
IMPORT_CHECK = r"(?<![\w.])(?:lume)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LUME_BASE_HELP = [
    "# lume_base - مكتبة lume للغة APL",
]

_LUME_BASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lume_base_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LUME_BASE_CONSTS:
        return LUME_BASE_CONSTS[word]
    if word in LUME_BASE_FUNCS:
        return LUME_BASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LUME_BASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LUME_BASE_TOKEN.sub(_lume_base_replace, text)
