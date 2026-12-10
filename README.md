
# Lab 13 — Автомат тест үүсгэлт (Automated Test Generation)

![Python](https://img.shields.io/badge/Python-3.14.5-blue)
![Pytest](https://img.shields.io/badge/Pytest-8.4.2-green)
![Pynguin](https://img.shields.io/badge/Pynguin-0.48.0-orange)
![Hypothesis](https://img.shields.io/badge/Hypothesis-6.170.40-purple)
![Status](https://img.shields.io/badge/Status-In%20Progress-yellow)

## 1. Ерөнхий мэдээлэл

| Үзүүлэлт | Мэдээлэл |
|---|---|
| Хичээлийн код | F.CSA313 |
| Хичээлийн нэр | Программ хангамжийн чанарын баталгаа ба тест |
| Лабораторийн дугаар | 13 |
| Лабораторийн сэдэв | Автомат тест үүсгэлт |
| Оюутан | Э. Мөнх-Очир |
| Python хувилбар | 3.14.5 |
| Operating System | macOS (Apple Silicon) |
| Test Framework | pytest 8.4.2 |
| Coverage Tool | pytest-cov 7.1.0 |

## 2. Лабораторийн зорилго

Pynguin, Hypothesis болон LLM-д суурилсан автомат тест үүсгэх гурван аргыг нэг Python модуль (`calc.py`) дээр ашиглан харьцуулах.

Туршилтаар:
- Автомат тест үүсгэх аргуудын хамралтыг хэмжих.
- Нуугдсан алдааг илрүүлэх чадварыг шалгах.
- Үүсгэсэн тестүүдийн чанарыг харьцуулах.
- Арга тус бүрийн давуу болон сул талыг тодорхойлох.

## 3. Ашигласан технологи

| Технологи | Хувилбар | Зориулалт |
|---|---|---|
| Python | 3.14.5 | Программчлалын хэл |
| pytest | 8.4.2 | Тест ажиллуулах |
| pytest-cov | 7.1.0 | Code coverage |
| Hypothesis | 6.170.40 | Property-based testing |
| Pynguin | 0.48.0 | Automated test generation |
| mutmut | 3.10.0 | Mutation testing (нэмэлт) |

## 4. Төслийн бүтэц

```text
lab13-auto-test-generation/
│
├── calc.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── tests_pynguin/
│   └── test_calc.py
│
├── tests_hypothesis/
│   └── test_properties.py
│
├── tests_ai1/
│   └── test_calc_ai.py
│
└── tests_ai2/
    └── test_calc_ai2.py
```

## 5. Орчин тохируулах

### 5.1 Virtual Environment үүсгэх

```bash
python3 -m venv venv
source venv/bin/activate
```

### 5.2 Сангууд суулгах

```bash
pip install -r requirements.txt
```

### 5.3 Pynguin зөвшөөрөл тохируулах

```bash
export PYNGUIN_DANGER_AWARE=1
```

### 5.4 Хувилбар шалгах

```bash
python --version
pytest --version
pynguin --version
```

## 6. Туршилт A — Pynguin

Pynguin нь search-based automated test generation ашиглан `calc.py` модулийн тестүүдийг автоматаар үүсгэсэн.

### Ажиллуулсан команд

```bash
pynguin --project-path . --module-name calc \
    --output-path tests_pynguin \
    --maximum-search-time 120
```

### Тест ажиллуулах

```bash
PYTHONPATH=. pytest tests_pynguin -v
```

### Coverage хэмжих

```bash
PYTHONPATH=. pytest tests_pynguin \
    --cov=calc --cov-report=term --cov-branch
```

### Үр дүн

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 26 |
| Passed | 25 |
| XFailed | 1 |
| Line coverage | 97% |
| Statements | 39 |
| Missed statements | 1 |
| Branches | 30 |
| Partially covered branches | 1 |

### Ажиглалт

Pynguin нь `calc.py` модулийн одоогийн ажиллагаанд тулгуурлан тест үүсгэсэн. Үүсгэсэн тестүүд нь `letter_grade`, `gpa`, `scholarship`, `total_score` функцуудыг шалгасан.

Pynguin-ийн тестүүд regression testing-д тохиромжтой боловч одоогийн кодын буруу ажиллагааг спецификацтай харьцуулахгүйгээр зөв гэж үзэх эрсдэлтэй.

## 7. Туршилт B — Hypothesis

Hypothesis нь property-based testing ашиглан олон төрлийн оролтын утгыг автоматаар үүсгэж шалгасан.

### Шалгасан шинж чанарууд

1. Муж / инвариант
2. Гаралтын олонлог
3. Алдааны гэрээ
4. Метаморф шинж
5. Монотон шинж
6. Scholarship invariant
7. Total score output range
8. Нуугдсан алдааны шалгалт
9. Сөрөг оролтын шалгалт
10. GPA хоосон жагсаалтын шалгалт

### Ажиллуулсан команд

```bash
PYTHONPATH=. pytest tests_hypothesis -v
```

### Coverage

```bash
PYTHONPATH=. pytest tests_hypothesis \
    --cov=calc --cov-report=term --cov-branch
```

### Үр дүн

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 10 |
| Passed | 9 |
| Failed | 1 |
| Line coverage | 86% |
| Statements | 39 |
| Missed statements | 5 |
| Branches | 30 |
| Partially covered branches | 5 |

### Нуугдсан алдааны илрүүлэлт

Hypothesis дараах сөрөг жишээг олсон:

```python
lab = 41.0
```

Хүлээгдэж буй үр дүн:

```python
ValueError
```

Бодит үр дүн: ValueError үүсээгүй.

Шалтгаан нь `calc.py` дээр лабораторийн онооны дээд хязгаарыг 50 гэж шалгасан байхад спецификацид 40 гэж заасан явдал юм.


## 8. Туршилт C — AI-based Test Generation

AI-д суурилсан тест үүсгэлтийн аргаар pytest тестүүдийг боловсруулсан. Параметрчилсэн тест, Boundary Value Analysis болон Error Handling шалгалтуудыг ашигласан.

### AI 1

Файл:

```text
tests_ai1/test_calc_ai.py
```

Эхний хувилбарын үр дүн:

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 15 |
| Passed | 14 |
| Failed | 1 |
| Line coverage | 71% |

#### Coverage improvement iteration

Эхний coverage тайлангийн дутуу шалгагдсан нөхцөлүүдийг үндэслэн scholarship болон total_score функцүүдэд нэмэлт тестүүд оруулсан.

Сайжруулсны дараах үр дүн:

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 28 |
| Passed | 27 |
| Failed | 1 |
| Line coverage | 100% |
| Branch coverage | 100% |

Coverage 71%-аас 100% болж нэмэгдсэн. Гэхдээ `test_total_score_lab_boundary` тест унасан хэвээр байгаа нь лабораторийн оноо 40-өөс их үед систем ValueError үүсгэхгүй байгааг харуулсан.


### AI 2 — Claude

Ашигласан AI assistant: Claude

Файл:

```text
tests_ai2/test_calc_ai2.py
```

Claude-д `calc.py` функцүүдийн шаардлага болон тест үүсгэх нөхцөлийг өгч, pytest тестийн багц үүсгүүлсэн.

Үр дүн:

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 196 |
| Passed | 190 |
| Failed | 6 |
| Line coverage | 100% |
| Branch coverage | 100% |

Claude-ийн үүсгэсэн тестүүд `letter_grade`, `gpa`, `scholarship`, `total_score` функцүүдийг шалгасан.

Зургаан тест `total_score()` функцэд лабораторийн оноо 40-өөс их үед ValueError үүсэхгүй байгааг илрүүлсэн.

Claude-ийн эхний хувилбарт scholarship-ийн босгыг буруу таамагласан байсан тул бодит `calc.py` спецификацтай нийцүүлэн засварласан.


### Илрүүлсэн алдаа

`total_score()` функцийн лабораторийн онооны дээд хязгаар 40 байх ёстой боловч 41 гэсэн утгыг хүлээн авч байна. Тестүүд энэ алдааг илрүүлсэн. Лабораторийн даалгаврын хүрээнд эх кодыг өөрчлөлгүй үлдээсэн.

## 9. Нэгдсэн харьцуулалт

| Арга | Line Coverage | Тестийн үр дүн | Нуугдсан алдаа |
|---|---:|---|---|
| Pynguin | 97% | 25 PASS, 1 XFAIL | Илрүүлээгүй |
| Hypothesis | 86% | 9 PASS, 1 FAIL | Илрүүлсэн |
| AI 1 — эхний хувилбар | 71% | 14 PASS, 1 FAIL | Илрүүлсэн |
| AI 1 — сайжруулсан | 100% | 27 PASS, 1 FAIL | Илрүүлсэн |
| AI 2 | 86% | 15 PASS, 1 FAIL | Илрүүлсэн |

*Тайлбар: AI 1-ийн сайжруулсан хувилбарын branch coverage мөн 100% болсон. Бусад аргын branch coverage-ийг тусад нь баталгаажуулаагүй.*

## 10. Дүгнэлт

Pynguin нь кодын ажиллагааг судалж автоматаар regression тест үүсгэхэд үр дүнтэй байсан. Гэвч одоогийн кодын зан төлөвт тулгуурласан тест үүсгэдэг тул спецификацтай зөрчилдөх алдааг заавал илрүүлнэ гэсэн баталгаа байхгүй. Hypothesis нь өргөн хүрээний оролтын утгуудыг шалгаж, лабораторийн онооны хязгаарын алдааг илрүүлсэн. AI-д суурилсан тестүүд нь ойлгомжтой, параметрчилсэн тест үүсгэхэд тохиромжтой байв. AI 1-ийн тестүүдэд нэмэлт шалгалт оруулснаар line болон branch coverage 100% болсон. Гэсэн хэдий ч нэг тест унасан хэвээр байгаа нь системд бодит алдаа байгааг харуулж байна. Coverage өндөр байх нь систем бүрэн зөв ажиллаж байгааг илэрхийлдэггүй. Иймээс тестийн үр дүнг зөвхөн coverage-ээр бус, шаардлагын дагуу шалгаж үнэлэх хэрэгтэй. Автомат тест үүсгэх эдгээр аргыг хослуулан ашиглах нь программ хангамжийн чанарыг сайжруулахад ач холбогдолтой.


## 11. Git хувилбарын удирдлага

Төслийн өөрчлөлтүүдийг Git ашиглан үе шаттай бүртгэнэ.

```bash
git init
git add .
git commit -m "chore: initialize Lab13 project"
```

## 12. GitHub Repository

**Repository:** https://github.com/Hirito572/lab13-auto-test-generation

## 13. Ашигласан эх сурвалж

- Pynguin Documentation: https://pynguin.readthedocs.io/
- Hypothesis Documentation: https://hypothesis.readthedocs.io/
- pytest Documentation: https://docs.pytest.org/
- pytest-cov Documentation: https://pytest-cov.readthedocs.io/
