<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img alt="noisy-tv-instrumentation: ב-32 ממדים, פיזור הקוסינוס של וקטורים אקראיים (0.177) גדול משני אותות דירוג מוצהרים (0.108, 0.100)." src="assets/brand/banner-he-light.svg" width="100%">
</picture>

**עבור וקטורי יחידה אקראיים איזוטרופיים ובלתי תלויים, פיזור דמיון הקוסינוס הוא 1/sqrt(d): ב-32 ממדים 0.177, יותר משני אותות הדירוג שהוצהרו עבור ציון הזיכרון של סוכן אחד.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21764607-0f766e)](https://doi.org/10.5281/zenodo.21764607)
[![CI](https://github.com/ulissesflores/noisy-tv-instrumentation/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/noisy-tv-instrumentation/actions/workflows/ci.yml)
![code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-0f766e)
![data and docs: CC BY 4.0](https://img.shields.io/badge/data%20%26%20docs-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![sealed SHA-256 chain](https://img.shields.io/badge/seal-SHA--256_chain-0f766e)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18545/badge)](https://www.bestpractices.dev/projects/18545)

</div>

> [!IMPORTANT]
> **תוצאה.** בסימולציה של וקטורי יחידה אקראיים איזוטרופיים ובלתי תלויים, פיזור דמיון הקוסינוס ב-32 ממדים הוא **0.177**. אות הדירוג החזק
> ביותר שהוצהר עבור ציון הזיכרון של סוכן פרטי הוא **0.108**, קטן ממנו; לא מוצג כאן שהשניים באותה סקאלה. אילו טריגר סקרנות
> היה קורא שגיאה של סיגמא אחת ב-32 ממדים כפער בכיסוי, הוא היה משלם **0.58** מהמקסימום שלו בלי שנותר עוד מה ללמוד. זה תרחיש
> מותנה, לא תצפית: ראו "איך לקרוא את המספרים".

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img alt="0.177, רצפת הרעש של דמיון קוסינוס ב-32 ממדים; 0.108, האות המוצהר החזק ביותר; 0.58 מתוך 1.0, עוצמת הטריגר עבור פער שנקבע לסיגמא אחת; d≈86, הממד שבו רצפת הרעש יורדת לרמת האות הזה." src="assets/brand/cards-he-light.svg" width="100%">
</picture>

מאגר נלווה, מאומת בהרצה, למאמר
[*Noisy-TV בסוכני LLM*](https://ulissesflores.com/he/artigos/noisy-tv-agentes) (Ulisses Flores, 2026).
למאמר המדעי שצמח ממנו יש חבילת שחזור משלו,
[‎`noisy-tv-measurement-channel`‎](https://github.com/ulissesflores/noisy-tv-measurement-channel), עם סביבת הבדיקות
העצמאית, הרישום המוקדם, הביקורת על שמונה מערכות זיכרון של סוכנים בשימוש וכלי הכיול. המאגר הזה שומר את החישוב
הראשון: רצפת הרעש, חוק הסקאלה ותרחיש הסיגמא האחת.

## איך לקרוא את המספרים

ארבעה דברים שהתמונות אינן אומרות בעצמן:

| מספר | מה זה | מה זה לא |
|---|---|---|
| 0.177 ו-0.051 | סטיית התקן של הקוסינוס בין וקטורי יחידה אקראיים **בלתי תלויים** (מודל אפס), שמחושבת כאן ב-‎`code/noise_floor.py`‎ | שגיאת מדידה חוזרת. embedder דטרמיניסטי מחזיר את אותו קוסינוס בכל פעם שהוא מקודד את אותו טקסט; שום embedder אינו נמדד כאן שוב ושוב |
| 0.58 | הטריגר ‎`4*g*(1-g)`‎ על פער ש**הוגדר שווה לסיגמא אחת** (‎`code/gap_intensity.py`‎: ‎`gap = 1 - (1 - sigma)`‎) | עוצמה שנצפתה. עם שגיאה גאוסית בעלת תוחלת אפס וסטיית תקן של 0.177, העוצמה **הממוצעת** היא כ-0.22, הטריגר אינו משלם דבר במחצית מהמקרים ומגיע ל-0.58 ומעלה בכ-16% מהם (צורה סגורה ב-[‎`code/gap_intensity.py`‎](code/gap_intensity.py), נבדקת ב-[‎`tests/test_gap_intensity.py`‎](tests/test_gap_intensity.py)) |
| 0.108 ו-0.100 | אותות דירוג של מערכת זיכרון פרטית, **מוצהרים** ב-[‎`data/measurements.json`‎](data/measurements.json) עם תאריך אימות | ניתנים להרצה חוזרת כאן: הקוד, נוסחת הניקוד ודגימות הכיול אינם מפורסמים; המאגר הזה אינו קובע שפיזור קוסינוס של 0.177 נמצא באותה סקאלה כמו הציונים האלה |
| ‎`1/sqrt(d)`‎ | מדויק לוקטורי יחידה איזוטרופיים בלתי תלויים | חוק לכל embedder. embeddings אמיתיים של טקסט הם אניזוטרופיים ועשויים להיות בעלי פיזור גדול יותר; אם embedder מסוים כזה היא שאלה אמפירית שהמאגר הזה אינו עונה עליה |

נקודת החיתוך עם האות החזק היא d≈86 (‎`1/sqrt(86)`‎ מתעגל ל-0.108); עם האות השני, d=100. 384 הממדים של ההרצה השנייה הם
תצורה שנבדקה, לא סף.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img alt="רצפת הרעש ושני אותות דירוג מוצהרים: 0.177 ב-32 ממדים, 0.108 ו-0.100 לשני האותות, 0.051 ב-384 ממדים." src="assets/brand/chart-he-light.svg" width="100%">
</picture>

## מה התרומה

1. **מודל אפס בר־חישוב** של רצפת הרעש בדמיון קוסינוס (הסקאלה ‎`1/sqrt(d)`‎) ושל תגובת טריגר Goldilocks לפער של
   סיגמא אחת, שנגזר מחדש מאפס בכל הרצה ונעול בבדיקות.
2. **כיול מוצהר** של מערכת אמיתית לדירוג זיכרון, עם הערכים, היחידות, המקור ותאריך האימות; נוסחת הניקוד אינה מפורסמת
   ([‎`data/measurements.json`‎](data/measurements.json)). זו ראיה בהצהרה, לא בהרצה חוזרת.
3. **ביבליוגרפיית גשר** בין שתי ספרויות, מחיפוש מתוארך (2026-08-01, לא ניתן לשחזור ביט-לביט):
   noisy-TV הקלאסי (למידת חיזוק) ומכשור המוטיבציה הפנימית של סוכני LLM ([‎`BIBLIOGRAPHY.md`‎](BIBLIOGRAPHY.md)). הביקורת על
   שמונה מערכות בשימוש שייכת ל-‎`noisy-tv-measurement-channel`‎.

## במבט אחד

| שאלה | תשובה |
|---|---|
| המספרים המרכזיים | ‎`0.177`‎ (d=32) · ‎`0.051`‎ (d=384) · חיתוך d≈86 ו-d=100 · תרחיש סיגמא אחת ‎`0.58`‎, ממוצע תחת שגיאה גאוסית כ-‎`0.22`‎ |
| שחזוריות | דטרמיניסטית בדיוק שפורסם (זרע 0, שלוש ספרות אחרי הנקודה העשרונית); נקודת כניסה אחת, ‎`run_all.py`‎ |
| בדיקות | 16 ב-‎`tests/`‎ (ערכים משוחזרים, חוק סקאלה, דטרמיניזם, בדיקת התאמה בין הקוד לנתונים) ו-6 ב-‎`assets/brand/`‎ (המספרים המצוירים כאן) |
| שלמות | ‎`chain_hash`‎ אחד על 10 קבצים ([‎`output/hash-chain.md`‎](output/hash-chain.md)); ראו "שלמות" לגבי מה שהוא משאיר בחוץ |
| רישום מוקדם | תחזיות וקריטריון החלטה, [‎`data/PREREGISTRATION.md`‎](data/PREREGISTRATION.md); נכלל בחותם הנוכחי ועדיין מסומן כטיוטה (DRAFT) |
| מצב | הגרסה האחרונה בארכיון v1.0.0, DOI מושגי [10.5281/zenodo.21764607](https://doi.org/10.5281/zenodo.21764607); העץ הזה כולל גם תיקונים מאוחרים יותר ([‎`ERRATA.md`‎](ERRATA.md)), ולכן צטטו את ה-commit עבור הקבצים המדויקים |

## התחלה מהירה

```bash
git clone https://github.com/ulissesflores/noisy-tv-instrumentation.git && cd noisy-tv-instrumentation
pip install -r code/requirements.txt pytest
python make_provenance.py --verify   # בדקו קודם את החותם שבגרסה
python run_all.py                    # מחשב מחדש, בודק, חותם מחדש ומאמת
```

![הקלטת מסוף: החותם מאומת, ואז run_all.py מחשב מחדש את המספרים, מריץ את הבדיקות ומאמת שוב.](assets/demo/verify-light.gif)

שורות לחפש בפלט של ‎`run_all.py`‎:

```text
[1/3] results.json written: {'d32': 0.177, 'd384': 0.051} / {'sigma_input': 0.177, 'gap': 0.177, 'intensity': 0.58}
[2/3] test suite green
[3/3] provenance chain built and verified
```

‎`run_all.py`‎ בודק קודם את החותם השמור ועוצר אם קובץ חתום או תוצאה השתנו; רק אז הוא מריץ בדיקות, בונה את החותם מחדש
ומאמת שוב. אחרי שינוי מכוון, הריצו אותו עם ‎`--reseal`‎.

## תוצאות (זרע 0, 20,000 זוגות לכל ממד)

| גודל | ערך | מקור |
|---|---|---|
| רצפת רעש בקוסינוס, d=32 | **0.177** | ‎`code/noise_floor.py`‎ (סימולציה); ה-embedder הפרטי מבוסס ה-hash הוצהר באותו ערך |
| רצפת רעש בקוסינוס, d=384 | **0.051** | סימולציה; מודל ה-ONNX הפרטי הוצהר ב-0.050 |
| אות דירוג: יום אחד של דעיכת זיכרון | 0.108 | כיול מוצהר (ראיה קפואה) |
| אות דירוג: נקודת חשיבות אחת | 0.100 | כיול מוצהר (ראיה קפואה) |
| פער רפאים בכיסוי מלא, סיגמא אחת, d=32 | **פער 0.177 מניב עוצמה 0.58** | ‎`code/gap_intensity.py`‎, מעצם הבנייה |
| חיתוך: רצפה = אות | `d = 86 (0.108), d = 100 (0.100)` | ‎`1/sqrt(d)`‎ |

![רצפת הרעש מול הממד](output/figures/fig1-noise-floor.png)

*איור 1. התוויות באנגלית. נוצר מחדש על ידי [‎`scripts/make_figures.py`‎](scripts/make_figures.py), טענה אחת לכל איור.*

## מה נטען ומה לא

- **נטען:** פיזור ‎`~1/sqrt(d)`‎ של הקוסינוס בין וקטורי יחידה איזוטרופיים בלתי תלויים, ששוחזר כאן; שב-d=32 הוא עולה על
  שני אותות הדירוג המוצהרים; שטריגר Goldilocks שמוזן בפער של סיגמא אחת משלם 0.58 ממקסימום העוצמה. החשבון נגזר מחדש כאן.
- **לא נטען:** ש-embeddings אמיתיים של טקסט מתנהגים כוקטורים גאוסיים איזוטרופיים; שהפיזור בין טקסטים בלתי קשורים הוא
  שגיאה בין הרצה להרצה של embedder כלשהו; ש-0.58 היא עוצמה אופיינית או צפויה; שמסגרת סוכנים כלשהי שפורסמה שבורה.
  סריקת הספרות מראה דפוס שנעשה בו שימוש ללא טיפול ברעש בחיפוש שכיסתה, וזה הפער שהמאמר עוסק בו.
- **קפואים ואינם ניתנים להרצה חוזרת:** המדידות in situ של המערכת הפרטית, סריקת הספרות וטמפרטורת הדגימה (0.8). ראו את חוזה
  שני החותמים ב-[‎`REPRODUCIBILITY.md`‎](REPRODUCIBILITY.md).

## מגבלות ידועות

| מגבלה | השפעה על הקורא |
|---|---|
| הפיזור המחושב הוא בין וקטורים בלתי תלויים, לא בין תצפיות חוזרות של גודל אחד | ה-0.177 הוא פיזור של מודל אפס; הוא הופך לשגיאת מדידה רק אם ה-embedder עצמו רועש, מה שאינו נכון לגבי embedder דטרמיניסטי |
| פער הרפאים נקבע לסיגמא אחת מעצם הבנייה | 0.58 היא דוגמה לרגישות, לא התנהגות שנמדדה; הממוצע כ-0.22 |
| שני אותות הדירוג וה-0.177 וה-0.050 של המערכת הפרטית מוצהרים | הסדר "רעש מעל האות" תלוי בכך ששניהם באותה סקאלה, ואין לכך הוכחה כאן |
| חוק הסקאלה מניח איזוטרופיה | לווקטורים איזוטרופיים בתוך תת־מרחב של k ממדים יש פיזור ‎`1/sqrt(k)`‎, גדול מ-‎`1/sqrt(d)`‎; בווקטורים אניזוטרופיים אחרים הפיזור יכול להיות גדול או קטן ממנו |
| הבדיקות נועלות את הערכים המוצהרים | הן תופסות שינוי בשוגג של 0.108, 0.100, 0.050 או הטמפרטורה 0.8; הן אינן משחזרות את הכיול הפרטי שמאחוריהם. הבדיקות ב-‎`assets/brand/`‎ משוות את התמונות לקוד שיוצר אותן |
| הרישום המוקדם עדיין מסומן כטיוטה (DRAFT) | הטקסט שלו הופך את התחזיות למחייבות עם החתימה בגרסה המתויגת הראשונה, אך התווית של הקובץ לא שונתה מעולם; גדלי מדגם וסבולות אינם מוגדרים |
| סביבה | החותם הנוכחי נוצר עם Python 3.13.9 ([‎`output/hash-chain.md`‎](output/hash-chain.md)); [‎`requirements.lock`‎](requirements.lock) הוא הרישום מאוגוסט (numpy 2.4.6). ההבטחה היא חזרתיות בשלוש ספרות אחרי הנקודה העשרונית, לא שוויון ביט-לביט בין פלטפורמות |

## שלמות

‎`chain_hash`‎ אחד חותם **10 קבצים**: ‎`code/*.py`‎ (2), ‎`code/requirements.txt`‎, ‎`tests/*.py`‎ (4),
‎`data/measurements.json`‎, ‎`data/PREREGISTRATION.md`‎ ו-‎`output/results.json`‎. הוא **אינו** מכסה את ‎`run_all.py`‎,
‎`make_provenance.py`‎, ‎`scripts/make_figures.py`‎, ‎`pyproject.toml`‎, ה-README הזה, התיעוד, תהליכי ה-CI, האיורים, תמונות
העמוד הזה ואת ‎`requirements.lock`‎. החותם מוכיח ש-10 הקבצים לא השתנו מאז החתימה; הוא אינו מוכיח את תאריכם ההיסטורי
(אין חותמת זמן חיצונית).

```bash
python make_provenance.py --verify   # OK: chain_hash verified
```

ה-CI ([‎`ci.yml`‎](.github/workflows/ci.yml)) מאמת את השרשרת שבגרסה, חוזר על השחזור ב-Python 3.11 ו-3.12 ומריץ את
ה-linters במשימה נפרדת.

## מבנה המאגר

```text
run_all.py            שחזור בכניסה אחת: תוצאות -> בדיקות -> מקור
make_provenance.py    בונה ומאמת את שרשרת SHA-256 (output/hash-chain.md)
code/                 noise_floor.py, gap_intensity.py, requirements.txt
data/                 measurements.json (מספרים מוצהרים), PREREGISTRATION.md (טיוטה)
tests/                16 בדיקות: מספרים שפורסמו, חוק סקאלה, דטרמיניזם, בדיקת התאמה בין הקוד לנתונים
scripts/              make_figures.py (איורים כקוד, טענה אחת לכל איור)
assets/               באנר, כרטיסים וגרף ה-README (assets/brand) והקלטות (assets/demo), נוצרו בקוד
output/               results.json, hash-chain.md, provenance.json, figures/
docs/                 מתודולוגיה ושחזוריות ב-en וב-pt-BR, החלטות (adr/), טקסטי קהילה
REPRODUCIBILITY.md    חוזה שני החותמים ושני מסלולי השחזור
BIBLIOGRAPHY.md       שתי הספרויות וסריקת הספרות
```

## תרומה, אבטחה, רישיון

[CONTRIBUTING.md](CONTRIBUTING.md) ([he](docs/community/CONTRIBUTING.he.md)) ·
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ([he](docs/community/CODE_OF_CONDUCT.he.md)) ·
[SECURITY.md](SECURITY.md) (דווחו על פגיעויות באופן פרטי) · קוד תחת [Apache-2.0](LICENSE), נתונים, איורים ותיעוד תחת
[CC BY 4.0](LICENSES/CC-BY-4.0.txt); פרטי ייחוס ב-[‎`NOTICE`‎](NOTICE).

## מחבר

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[העמוד של מאגר זה](https://ulissesflores.com/he/repositorios/noisy-tv-instrumentation)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## איך לצטט

```bibtex
@software{flores_noisy_tv_instrumentation_2026,
  author    = {Flores, Carlos Ulisses},
  title     = {{noisy-tv-instrumentation: measurement-noise capture
               in the intrinsic-motivation instrumentation of LLM agents}},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.21764607},
  version   = {1.0.0},
  url       = {https://github.com/ulissesflores/noisy-tv-instrumentation},
  orcid     = {0000-0002-6034-7765}
}
```

ה-DOI שלמעלה הוא **ה-DOI המושגי**: הוא תמיד מפנה לגרסה האחרונה. כדי לקבע את התוכן המדויק שקראתם, צטטו את ה-DOI של
הגרסה המתאימה, שמופיע ברשומת Zenodo. מטא-נתונים לקריאת מכונה: [‎`CITATION.cff`‎](CITATION.cff) ו-[‎`codemeta.json`‎](codemeta.json).

## מקורות מרכזיים

Burda et al. 2018 (arXiv:1808.04355, ניסוי noisy-TV) · Mavor-Parker et al., ICML 2022 (arXiv:2102.04399) ·
Oudeyer & Kaplan 2007 (doi:10.3389/neuro.12.006.2007) · Schmidhuber 2008 (arXiv:0709.0674). מפה מלאה:
[‎`BIBLIOGRAPHY.md`‎](BIBLIOGRAPHY.md).

## הערת תיקון

**2026-12-22.** תוקנו ניסוחים בגרסה 1.0.0 שפורסמה שאמרו יותר ממה שהקוד תומך בו ("התרחיש השפיר ביותר", "רעש מדידה", "כל מספר הוא הצהרת בדיקה"). אף מספר אינו משתנה. ראו [‎`ERRATA.md`‎](ERRATA.md).
