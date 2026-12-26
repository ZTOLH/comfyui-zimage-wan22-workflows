[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# חבילת זרימות עבודה ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

אוסף זרימות ComfyUI שנבדקו בפועל במחשב נייד עם 12 GB VRAM: 2 text-to-image + 3 text-to-video באמצעות צמתי ליבה של ComfyUI בלבד — ללא חבילות צמתים מותאמות, פשוט הורידו מודלים וייבאו JSON.

## תכונות עיקריות

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², ~57 שנ׳/תמונה נמדדו
- 02 Z-Image Turbo Fast: ישירות 1024² לטיוטות קומפוזיציה, ~24 שנ׳/תמונה נמדדו
- 03/04/05 סרטוני Wan2.2 TI2V-5B: 720p/20 צעדים ~8 דק׳, 480p/16 צעדים ~3 דק׳ 40 שנ׳, 720p/6 צעדים + Turbo LoRA ~3 דק׳ 25 שנ׳
- ברירת מחדל text-to-video; בטלו את העקיפה ב־LoadImage למעבר ל־image-to-video. פענוח VAE באריחים מפחית שימוש ב־VRAM
- כולל סקריפט הורדת מודלים הניתן להמשכה וזמנים שנמדדו בפועל (לא הערכות)

## התחלה מהירה

הורידו מודלים: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB מ־ModelScope, ניתן להמשך).
העתיקו קבצי JSON מ־`workflows/` אל `<ComfyUI>/user/default/workflows/`, רעננו את ממשק האינטרנט ופתחו דרך Workflow → Browse Workflows.
ל־T2I די לערוך את הפrompt החיובי; ל־T2V תארו גם תנועת מצלמה (למשל 'slow horizontal pan').
ל־image-to-video לחצו Ctrl+B על LoadImage בקבוצה 'image-to-video' כדי לבטל עקיפה ולהעלות פרק ראשון.

## דרישות מערכת

ComfyUI 0.34.0+, 12 GB VRAM (8 GB מספיקים למצבים מהירים/ברזולוציה נמוכה), מומלץ 32 GB RAM, ~35 GB דיסק; Windows או Linux.

## הערות

- ב־720p / 20 צעדים זיכרון המערכת צפוף יותר מה־VRAM; מחסור ב־RAM עלול להקפיא את כל המכונה.
- תצורות שלא פעלו (למשל 121 פרקים) מתועדות ביושר בסוף ה־README הסיני.

## רישיון וקרדיטים

[MIT](../../../LICENSE); זכויות היוצרים על המודלים שייכות למוציאים בהתאם, ראו NOTICE ו־docs/models.md.

---

לכל הפרטים, צילומי מסך והערות טכניות ראו ב [תיעוד מלא בסינית](../../../README.md)

