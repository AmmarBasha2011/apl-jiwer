# مكتبة jiwer للغة APL

مكتبة jiwer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jiwer`.

## التثبيت

```
عمار مكتبة تحميل jiwer
```

أو من داخل مشروعك:

```apl
استورد jiwer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jiwer`، فلازم تكون متسطبة:

```
pip install jiwer
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 52، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيوير_اليجنمينت_فيسواليز_اليجنمينت` | `jiwer.alignment.visualize_alignment` | دالة |
| `جيوير_اليجنمينت_فيسواليز_خطأ_كاونتس` | `jiwer.alignment.visualize_error_counts` | دالة |
| `جيوير_اليجنمينت_كوليكت_خطأ_كاونتس` | `jiwer.alignment.collect_error_counts` | دالة |
| `جيوير_بروسيس_اليجنمينت_مقطع` | `jiwer.process.AlignmentChunk` | دالة |
| `جيوير_بروسيس_بروسيس_تشاراكتيرس` | `jiwer.process.process_characters` | دالة |
| `جيوير_بروسيس_بروسيس_كلمات` | `jiwer.process.process_words` | دالة |
| `جيوير_بروسيس_تشاراكتير_اوتبوت` | `jiwer.process.CharacterOutput` | دالة |
| `جيوير_بروسيس_كلمة_اوتبوت` | `jiwer.process.WordOutput` | دالة |
| `جيوير_ترانسفورمس_أساس_احذف_ترانسفورم` | `jiwer.transforms.BaseRemoveTransform` | دالة |
| `جيوير_ترانسفورمس_أساس_احذف_ترانسفورم_بروسيس_قائمة` | `jiwer.transforms.BaseRemoveTransform.process_list` | دالة |
| `جيوير_ترانسفورمس_أساس_احذف_ترانسفورم_بروسيس_نص` | `jiwer.transforms.BaseRemoveTransform.process_string` | دالة |
| `جيوير_ترانسفورمس_إلى_لوير_كاس` | `jiwer.transforms.ToLowerCase` | دالة |
| `جيوير_ترانسفورمس_إلى_لوير_كاس_بروسيس_نص` | `jiwer.transforms.ToLowerCase.process_string` | دالة |
| `جيوير_ترانسفورمس_إلى_وبير_كاس` | `jiwer.transforms.ToUpperCase` | دالة |
| `جيوير_ترانسفورمس_إلى_وبير_كاس_بروسيس_نص` | `jiwer.transforms.ToUpperCase.process_string` | دالة |
| `جيوير_ترانسفورمس_احذف_بونكتواتيون` | `jiwer.transforms.RemovePunctuation` | دالة |
| `جيوير_ترانسفورمس_احذف_سبيسيفيك_كلمات` | `jiwer.transforms.RemoveSpecificWords` | دالة |
| `جيوير_ترانسفورمس_احذف_كالدي_نون_كلمات` | `jiwer.transforms.RemoveKaldiNonWords` | دالة |
| `جيوير_ترانسفورمس_احذف_كالدي_نون_كلمات_بروسيس_نص` | `jiwer.transforms.RemoveKaldiNonWords.process_string` | دالة |
| `جيوير_ترانسفورمس_احذف_مولتيبل_سباسيس` | `jiwer.transforms.RemoveMultipleSpaces` | دالة |
| `جيوير_ترانسفورمس_احذف_مولتيبل_سباسيس_بروسيس_قائمة` | `jiwer.transforms.RemoveMultipleSpaces.process_list` | دالة |
| `جيوير_ترانسفورمس_احذف_مولتيبل_سباسيس_بروسيس_نص` | `jiwer.transforms.RemoveMultipleSpaces.process_string` | دالة |
| `جيوير_ترانسفورمس_احذف_وهيت_سباك` | `jiwer.transforms.RemoveWhiteSpace` | دالة |
| `جيوير_ترانسفورمس_احذف_يمبتي_سترينجس` | `jiwer.transforms.RemoveEmptyStrings` | دالة |
| `جيوير_ترانسفورمس_احذف_يمبتي_سترينجس_بروسيس_قائمة` | `jiwer.transforms.RemoveEmptyStrings.process_list` | دالة |
| `جيوير_ترانسفورمس_احذف_يمبتي_سترينجس_بروسيس_نص` | `jiwer.transforms.RemoveEmptyStrings.process_string` | دالة |
| `جيوير_ترانسفورمس_ريدوك_إلى_سينجل_سينتينك` | `jiwer.transforms.ReduceToSingleSentence` | دالة |
| `جيوير_ترانسفورمس_ريدوك_إلى_سينجل_سينتينك_بروسيس_قائمة` | `jiwer.transforms.ReduceToSingleSentence.process_list` | دالة |
| `جيوير_ترانسفورمس_ريدوك_إلى_سينجل_سينتينك_بروسيس_نص` | `jiwer.transforms.ReduceToSingleSentence.process_string` | دالة |
| `جيوير_ترانسفورمس_ريدوك_إلى_قائمة_من_قائمة_من_تشارس` | `jiwer.transforms.ReduceToListOfListOfChars` | دالة |
| `جيوير_ترانسفورمس_ريدوك_إلى_قائمة_من_قائمة_من_تشارس_بروسيس_قائمة` | `jiwer.transforms.ReduceToListOfListOfChars.process_list` | دالة |
| `جيوير_ترانسفورمس_ريدوك_إلى_قائمة_من_قائمة_من_تشارس_بروسيس_نص` | `jiwer.transforms.ReduceToListOfListOfChars.process_string` | دالة |
| `جيوير_ترانسفورمس_ريدوك_إلى_قائمة_من_قائمة_من_كلمات` | `jiwer.transforms.ReduceToListOfListOfWords` | دالة |
| `جيوير_ترانسفورمس_ريدوك_إلى_قائمة_من_قائمة_من_كلمات_بروسيس_قائمة` | `jiwer.transforms.ReduceToListOfListOfWords.process_list` | دالة |
| `جيوير_ترانسفورمس_ريدوك_إلى_قائمة_من_قائمة_من_كلمات_بروسيس_نص` | `jiwer.transforms.ReduceToListOfListOfWords.process_string` | دالة |
| `جيوير_ترانسفورمس_ستريب` | `jiwer.transforms.Strip` | دالة |
| `جيوير_ترانسفورمس_ستريب_بروسيس_نص` | `jiwer.transforms.Strip.process_string` | دالة |
| `جيوير_ترانسفورمس_سوبستيتوت_ريجيكسيس` | `jiwer.transforms.SubstituteRegexes` | دالة |
| `جيوير_ترانسفورمس_سوبستيتوت_ريجيكسيس_بروسيس_نص` | `jiwer.transforms.SubstituteRegexes.process_string` | دالة |
| `جيوير_ترانسفورمس_سوبستيتوت_كلمات` | `jiwer.transforms.SubstituteWords` | دالة |
| `جيوير_ترانسفورمس_سوبستيتوت_كلمات_بروسيس_نص` | `jiwer.transforms.SubstituteWords.process_string` | دالة |
| `جيوير_ترانسفورمس_كومبوس` | `jiwer.transforms.Compose` | دالة |
| `جيوير_ترانسفورمس_مجرد_ترانسفورم` | `jiwer.transforms.AbstractTransform` | دالة |
| `جيوير_ترانسفورمس_مجرد_ترانسفورم_بروسيس_قائمة` | `jiwer.transforms.AbstractTransform.process_list` | دالة |
| `جيوير_ترانسفورمس_مجرد_ترانسفورم_بروسيس_نص` | `jiwer.transforms.AbstractTransform.process_string` | دالة |
| `جيوير_ترانسفورمس_يكسباند_كومون_ينجليش_كونتراكتيونس` | `jiwer.transforms.ExpandCommonEnglishContractions` | دالة |
| `جيوير_ترانسفورمس_يكسباند_كومون_ينجليش_كونتراكتيونس_بروسيس_نص` | `jiwer.transforms.ExpandCommonEnglishContractions.process_string` | دالة |
| `جيوير_ميسوريس_سير` | `jiwer.measures.cer` | دالة |
| `جيوير_ميسوريس_مير` | `jiwer.measures.mer` | دالة |
| `جيوير_ميسوريس_ويب` | `jiwer.measures.wip` | دالة |
| `جيوير_ميسوريس_وير` | `jiwer.measures.wer` | دالة |
| `جيوير_ميسوريس_ويل` | `jiwer.measures.wil` | دالة |
