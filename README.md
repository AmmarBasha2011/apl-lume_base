# مكتبة lume_base للغة APL

مكتبة lume للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lume`.

## التثبيت

```
عمار مكتبة تحميل lume_base
```

أو من داخل مشروعك:

```apl
استورد lume
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lume`، فلازم تكون متسطبة:

```
pip install lume-base
```

## الكلمات اللي بتضيفها

**111 عنصراً عربياً** (الدوال: 104، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوم_أساس_أساس` | `lume.base.Base` | دالة |
| `لوم_أساس_أساس_إلى_هدف_5` | `lume.base.Base.to_hdf5` | دالة |
| `لوم_أساس_أساس_ارتشيف` | `lume.base.Base.archive` | دالة |
| `لوم_أساس_أساس_انسخ` | `lume.base.Base.copy` | دالة |
| `لوم_أساس_أساس_حمّل_ارتشيف` | `lume.base.Base.load_archive` | دالة |
| `لوم_أساس_أساس_ريسيت` | `lume.base.Base.reset` | دالة |
| `لوم_أساس_أساس_شغّل` | `lume.base.Base.run` | دالة |
| `لوم_أساس_أساس_فبرينت` | `lume.base.Base.vprint` | دالة |
| `لوم_أساس_أساس_فروم_هدف_5` | `lume.base.Base.from_hdf5` | دالة |
| `لوم_أساس_أساس_فروم_يامل` | `lume.base.Base.from_yaml` | دالة |
| `لوم_أساس_أساس_فينجيربرينت` | `lume.base.Base.fingerprint` | دالة |
| `لوم_أساس_أساس_كونفيجور` | `lume.base.Base.configure` | دالة |
| `لوم_أساس_كوماند_غلاف` | `lume.base.CommandWrapper` | دالة |
| `لوم_أساس_كوماند_غلاف_اكتب_ينبوت` | `lume.base.CommandWrapper.write_input` | دالة |
| `لوم_أساس_كوماند_غلاف_بلوت` | `lume.base.CommandWrapper.plot` | دالة |
| `لوم_أساس_كوماند_غلاف_جلب_شغّل_سكريبت` | `lume.base.CommandWrapper.get_run_script` | دالة |
| `لوم_أساس_كوماند_غلاف_حمّل_اوتبوت` | `lume.base.CommandWrapper.load_output` | دالة |
| `لوم_أساس_كوماند_غلاف_حمّل_ينبوت` | `lume.base.CommandWrapper.load_input` | دالة |
| `لوم_أساس_كوماند_غلاف_ريسيت` | `lume.base.CommandWrapper.reset` | دالة |
| `لوم_أساس_كوماند_غلاف_سيتوب_وركدير` | `lume.base.CommandWrapper.setup_workdir` | دالة |
| `لوم_أساس_كوماند_غلاف_فروم_ارتشيف` | `lume.base.CommandWrapper.from_archive` | دالة |
| `لوم_أساس_كوماند_غلاف_ينبوت_بارسير` | `lume.base.CommandWrapper.input_parser` | دالة |
| `لوم_اكتيونس_اقرأ_فقط_اكتيون_فاريابل` | `lume.actions.ReadOnlyActionVariable` | دالة |
| `لوم_اكتيونس_اقرأ_فقط_اكتيون_ميكسين` | `lume.actions.ReadOnlyActionMixin` | دالة |
| `لوم_اكتيونس_اكتيون` | `lume.actions.Action` | دالة |
| `لوم_اكتيونس_اكتيون_موديل` | `lume.actions.ActionModel` | دالة |
| `لوم_اكتيونس_اكتيون_موديل_ريجيستير_اكتيون_فاريابل` | `lume.actions.ActionModel.register_action_variable` | دالة |
| `لوم_اكتيونس_اكتيون_موديل_ريسيت` | `lume.actions.ActionModel.reset` | دالة |
| `لوم_اكتيونس_اكتيون_موديل_ونريجيستير_اكتيون_فاريابل` | `lume.actions.ActionModel.unregister_action_variable` | دالة |
| `لوم_اكتيونس_وريتابل_اكتيون_فاريابل` | `lume.actions.WritableActionVariable` | دالة |
| `لوم_اكتيونس_وريتابل_اكتيون_ميكسين` | `lume.actions.WritableActionMixin` | دالة |
| `لوم_بارسيرس_أرقام_تري_صحيح` | `lume.parsers.numbers.try_int` | دالة |
| `لوم_بارسيرس_أرقام_تري_منطقي` | `lume.parsers.numbers.try_bool` | دالة |
| `لوم_بارسيرس_أرقام_رقم` | `lume.parsers.numbers.number` | دالة |
| `لوم_بارسيرس_أرقام_يسبول` | `lume.parsers.numbers.isbool` | دالة |
| `لوم_بارسيرس_أرقام_يسفلوت` | `lume.parsers.numbers.isfloat` | دالة |
| `لوم_بارسيرس_ناميليست_بارس_سيمبل_ناميليست` | `lume.parsers.namelist.parse_simple_namelist` | دالة |
| `لوم_بارسيرس_ناميليست_بارس_ونروليد_ناميليست` | `lume.parsers.namelist.parse_unrolled_namelist` | دالة |
| `لوم_بارسيرس_ناميليست_كلين_ناميليست_مفتاح_قيمة` | `lume.parsers.namelist.clean_namelist_key_value` | دالة |
| `لوم_بارسيرس_ناميليست_ناميليست_أسطر` | `lume.parsers.namelist.namelist_lines` | دالة |
| `لوم_بارسيرس_ناميليست_ونرول_ناميليست_سطر` | `lume.parsers.namelist.unroll_namelist_line` | دالة |
| `لوم_تولس_جد_يكسيكوتابل` | `lume.tools.find_executable` | دالة |
| `لوم_تولس_فول_مسار` | `lume.tools.full_path` | دالة |
| `لوم_تولس_فينجيربرينت` | `lume.tools.fingerprint` | دالة |
| `لوم_تولس_ماك_يكسيكوتابل` | `lume.tools.make_executable` | دالة |
| `لوم_تولس_ناتيف_نوع` | `lume.tools.native_type` | دالة |
| `لوم_تولس_نب_ينكودير` | `lume.tools.NpEncoder` | دالة |
| `لوم_تولس_نب_ينكودير_افتراضي` | `lume.tools.NpEncoder.default` | دالة |
| `لوم_تولس_يسوتيم` | `lume.tools.isotime` | دالة |
| `لوم_تولس_يكسيكوت` | `lume.tools.execute` | دالة |
| `لوم_تولس_يكسيكوت_2` | `lume.tools.execute2` | دالة |
| `لوم_ستاجيد_موديل_ستاجيد_موديل` | `lume.staged_model.StagedModel` | دالة |
| `لوم_ستاجيد_موديل_ستاجيد_موديل_ريسيت` | `lume.staged_model.StagedModel.reset` | دالة |
| `لوم_ستاجيد_موديل_ستاجيد_موديل_شغّل_بدء_إلى_نهاية` | `lume.staged_model.StagedModel.run_start_to_end` | دالة |
| `لوم_ستاجيد_موديل_ستاجيد_موديل_فاليدات_لوم_موديل_ينستانسيس` | `lume.staged_model.StagedModel.validate_lume_model_instances` | دالة |
| `لوم_ستاجيد_موديل_ستاجيد_موديل_كويرك_يفالواتيد_ونك` | `lume.staged_model.StagedModel.coerce_evaluated_once` | دالة |
| `لوم_ستاجيد_موديل_فينال_بارتيكليس_ميكس_ين` | `lume.staged_model.FinalParticlesMixIn` | دالة |
| `لوم_ستاجيد_موديل_ينيتيال_بارتيكليس_ميكس_ين` | `lume.staged_model.InitialParticlesMixIn` | دالة |
| `لوم_سيرياليزيرس_أساس_سيرياليزير_أساس` | `lume.serializers.base.SerializerBase` | دالة |
| `لوم_سيرياليزيرس_أساس_سيرياليزير_أساس_ديسيرياليز` | `lume.serializers.base.SerializerBase.deserialize` | دالة |
| `لوم_سيرياليزيرس_أساس_سيرياليزير_أساس_سيرياليز` | `lume.serializers.base.SerializerBase.serialize` | دالة |
| `لوم_سيرياليزيرس_أساس_كلاس_ينيت_خطأ` | `lume.serializers.base.ClassInitError` | دالة |
| `لوم_سيرياليزيرس_أساس_مودول_يمبورت_خطأ` | `lume.serializers.base.ModuleImportError` | دالة |
| `لوم_سيرياليزيرس_هدف_5_HDF_5_سيرياليزير` | `lume.serializers.hdf5.HDF5Serializer` | دالة |
| `لوم_سيرياليزيرس_هدف_5_HDF_5_سيرياليزير_ديسيرياليز` | `lume.serializers.hdf5.HDF5Serializer.deserialize` | دالة |
| `لوم_سيرياليزيرس_هدف_5_HDF_5_سيرياليزير_سيرياليز` | `lume.serializers.hdf5.HDF5Serializer.serialize` | دالة |
| `لوم_فاريابليس_بارتيكل_جمّع_بارتيكل_جمّع_فاريابل` | `lume.variables.particle_group.ParticleGroupVariable` | دالة |
| `لوم_فاريابليس_بارتيكل_جمّع_بارتيكل_جمّع_فاريابل_فاليدات_قيمة` | `lume.variables.particle_group.ParticleGroupVariable.validate_value` | دالة |
| `لوم_فاريابليس_سكالار_سكالار_فاريابل` | `lume.variables.scalar.ScalarVariable` | دالة |
| `لوم_فاريابليس_سكالار_سكالار_فاريابل_صحيح_T` | `lume.variables.scalar.ScalarVariable[~IntT]` | دالة |
| `لوم_فاريابليس_سكالار_سكالار_فاريابل_فاليدات_افتراضي_قيمة` | `lume.variables.scalar.ScalarVariable.validate_default_value` | دالة |
| `لوم_فاريابليس_سكالار_سكالار_فاريابل_فاليدات_قيمة` | `lume.variables.scalar.ScalarVariable.validate_value` | دالة |
| `لوم_فاريابليس_سكالار_سكالار_فاريابل_فاليدات_قيمة_مدى` | `lume.variables.scalar.ScalarVariable.validate_value_range` | دالة |
| `لوم_فاريابليس_صحيح_صحيح_فاريابل` | `lume.variables.int.IntVariable` | دالة |
| `لوم_فاريابليس_فاريابل_إعداد_ينوم` | `lume.variables.variable.ConfigEnum` | دالة |
| `لوم_فاريابليس_فاريابل_فاريابل` | `lume.variables.variable.Variable` | دالة |
| `لوم_فاريابليس_فاريابل_فاريابل_فاليدات_قيمة` | `lume.variables.variable.Variable.validate_value` | دالة |
| `لوم_فاريابليس_فاريابل_فاريابل_موديل_فرّغ` | `lume.variables.variable.Variable.model_dump` | دالة |
| `لوم_فاريابليس_منطقي_منطقي_فاريابل` | `lume.variables.bool.BoolVariable` | دالة |
| `لوم_فاريابليس_منطقي_منطقي_فاريابل_فاليدات_افتراضي_قيمة` | `lume.variables.bool.BoolVariable.validate_default_value` | دالة |
| `لوم_فاريابليس_منطقي_منطقي_فاريابل_فاليدات_قيمة` | `lume.variables.bool.BoolVariable.validate_value` | دالة |
| `لوم_فاريابليس_ندفاريابل_ND_فاريابل` | `lume.variables.ndvariable.NDVariable` | دالة |
| `لوم_فاريابليس_ندفاريابل_ND_فاريابل_سيرياليز_افتراضي_قيمة` | `lume.variables.ndvariable.NDVariable.serialize_default_value` | دالة |
| `لوم_فاريابليس_ندفاريابل_ND_فاريابل_سيرياليز_دتيب` | `lume.variables.ndvariable.NDVariable.serialize_dtype` | دالة |
| `لوم_فاريابليس_ندفاريابل_ND_فاريابل_فاليدات_افتراضي_قيمة` | `lume.variables.ndvariable.NDVariable.validate_default_value` | دالة |
| `لوم_فاريابليس_ندفاريابل_ND_فاريابل_فاليدات_دتيب_فيلد` | `lume.variables.ndvariable.NDVariable.validate_dtype_field` | دالة |
| `لوم_فاريابليس_ندفاريابل_ND_فاريابل_فاليدات_قيمة` | `lume.variables.ndvariable.NDVariable.validate_value` | دالة |
| `لوم_فاريابليس_ندفاريابل_ND_فاريابل_كويرك_افتراضي_قيمة` | `lume.variables.ndvariable.NDVariable.coerce_default_value` | دالة |
| `لوم_فاريابليس_نص_نص_فاريابل` | `lume.variables.str.StrVariable` | دالة |
| `لوم_فاريابليس_نص_نص_فاريابل_فاليدات_افتراضي_قيمة` | `lume.variables.str.StrVariable.validate_default_value` | دالة |
| `لوم_فاريابليس_نص_نص_فاريابل_فاليدات_طول_باوندس` | `lume.variables.str.StrVariable.validate_length_bounds` | دالة |
| `لوم_فاريابليس_نص_نص_فاريابل_فاليدات_طول_مدى` | `lume.variables.str.StrVariable.validate_length_range` | دالة |
| `لوم_فاريابليس_نص_نص_فاريابل_فاليدات_قيمة` | `lume.variables.str.StrVariable.validate_value` | دالة |
| `لوم_فاريابليس_ينوم_ينوم_فاريابل` | `lume.variables.enum.EnumVariable` | دالة |
| `لوم_فاريابليس_ينوم_ينوم_فاريابل_فاليدات_افتراضي_قيمة` | `lume.variables.enum.EnumVariable.validate_default_value` | دالة |
| `لوم_فاريابليس_ينوم_ينوم_فاريابل_فاليدات_خيارات` | `lume.variables.enum.EnumVariable.validate_options` | دالة |
| `لوم_فاريابليس_ينوم_ينوم_فاريابل_فاليدات_قيمة` | `lume.variables.enum.EnumVariable.validate_value` | دالة |
| `لوم_موديل_LUME_موديل` | `lume.model.LUMEModel` | دالة |
| `لوم_موديل_LUME_موديل_جلب` | `lume.model.LUMEModel.get` | دالة |
| `لوم_موديل_LUME_موديل_جلب_قيمة` | `lume.model.LUMEModel.get_value` | دالة |
| `لوم_موديل_LUME_موديل_ريسيت` | `lume.model.LUMEModel.reset` | دالة |
| `لوم_موديل_LUME_موديل_ضبط` | `lume.model.LUMEModel.set` | دالة |
| `لوم_موديل_LUME_موديل_ضبط_قيمة` | `lume.model.LUMEModel.set_value` | دالة |
| `لوم_يكسيبتيونس_اقرأ_فقط_خطأ` | `lume.exceptions.ReadOnlyError` | دالة |
| `لوم_أساس_كوماند_غلاف_MPI_RUN` | `lume.base.CommandWrapper.MPI_RUN` | ثابت |
| `لوم_أساس_كوماند_غلاف_كوماند` | `lume.base.CommandWrapper.COMMAND` | ثابت |
| `لوم_أساس_كوماند_غلاف_كوماند_MPI` | `lume.base.CommandWrapper.COMMAND_MPI` | ثابت |
| `لوم_سيرياليزيرس_هدف_5_TYPE_تشيكينج` | `lume.serializers.hdf5.TYPE_CHECKING` | ثابت |
| `لوم_فاريابليس_فاريابل_إعداد_ينوم_ERROR` | `lume.variables.variable.ConfigEnum.ERROR` | ثابت |
| `لوم_فاريابليس_فاريابل_إعداد_ينوم_NULL` | `lume.variables.variable.ConfigEnum.NULL` | ثابت |
| `لوم_فاريابليس_فاريابل_إعداد_ينوم_WARN` | `lume.variables.variable.ConfigEnum.WARN` | ثابت |
