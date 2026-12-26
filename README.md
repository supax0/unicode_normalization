<div align="center">

<img src="https://raw.githubusercontent.com/sultan-language/sultanc-vscode/main/icons/sultanc-logo.svg" alt="SultanC" width="80">

# تطبيع يونيكود

**كتابة النص الواحد بصورة واحدة**

<img src="https://img.shields.io/badge/license-MIT%20and%20Unicode--3.0-blue" alt="MIT and Unicode-3.0">

**العربية** · [English](docs/en/README.md)

</div>

<div dir="rtl">

يكتب الحرف الواحد في يونيكود بأكثر من طريقة: الحرف وحركته محرفان، أو محرف واحد مركب. وهذه الحزمة تحول النص إلى صورة واحدة، فتصح مقارنته والبحث فيه. والبيانات من يونيكود 18.0.

## الميزات

- الصور الأربع: NFC وNFD وNFKC وNFKD (UAX #15)
- تطبيع نص بترميز UTF-8 أو متجه من نقاط الترميز
- درجة الدمج لأي محرف
- تركيب مقاطع الهانغل وتفكيكها
- اجتياز كل حالات ملف الاختبار الرسمي ليونيكود

## التثبيت

باستعمال [سوباكس](https://github.com/sultan-language/supax)، من دليل المشروع:

<div dir="ltr">

```sh
supax add unicode_normalization
```

</div>

## الوحدات

| الوحدة | الاسم الإنجليزي | المحتوى |
|---|---|---|
| `تطبيع_يونيكود` | `unicode_normalization` | الصور الأربع، ودرجة الدمج |
| `تطبيع_يونيكود.تطبيع` | `unicode_normalization.normalize` | تركيب المحرف الواحد وتفكيكه |
| `تطبيع_يونيكود.تفكيك` | `unicode_normalization.decompose` | تفكيك سلسلة وترتيب علاماتها |
| `تطبيع_يونيكود.تركيب` | `unicode_normalization.recompose` | تركيب سلسلة مفككة |

## ملاحظات

- لا يطبع النص ضمنا أبدا، بل بطلب من البرنامج.
- الصورتان NFKC وNFKD تضيعان فروقا في الشكل، فلا تستعملان لحفظ النص الأصلي.

## الترخيص

الشيفرة برخصة [MIT](LICENSE)، والجداول وملفات الاختبار من يونيكود برخصة [Unicode-3.0](LICENSE-UNICODE).

</div>
