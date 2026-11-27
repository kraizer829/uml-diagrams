"""Генерує Use Case та Sequence діаграми у PDF."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from umlplot import use_case, sequence

out = os.path.join(os.path.dirname(__file__), "..", "diagrams")
os.makedirs(out, exist_ok=True)

# 1. Use Case — бібліотека
use_case(
    os.path.join(out, "01_use_case_library.pdf"),
    "Use Case діаграма: взаємодія бібліотекаря і користувача бібліотеки",
    "Система «Бібліотека»",
    actors={
        "reader": (1.2, 4.2, "Користувач\nбібліотеки"),
        "lib": (12.8, 4.2, "Бібліотекар"),
    },
    cases={
        "search": (5.2, 7.0, "Пошук книжки\nв каталозі", 2.6),
        "ask": (5.2, 5.6, "Запит про наявність\nкнижки", 2.9),
        "reserve": (5.2, 4.2, "Бронювання книжки", 2.7),
        "reg": (5.2, 2.8, "Реєстрація читача", 2.6),
        "add": (9.0, 7.0, "Додати нову книжку\nв бібліотеку", 2.9),
        "issue": (9.0, 5.6, "Реєстрація отримання\nкнижки", 3.0),
        "ret": (9.0, 4.2, "Реєстрація повернення\nкнижки", 3.0),
        "fine": (9.0, 2.0, "Нарахування штрафу\nза прострочення", 3.0),
        "check": (6.9, 1.2, "Перевірка читацького\nквитка", 2.9),
    },
    links=[("reader", "search"), ("reader", "ask"), ("reader", "reserve"), ("reader", "reg"),
                      ("lib", "add"), ("lib", "issue"), ("lib", "ret"), ("lib", "ask"), ("lib", "reg")],
    rels=[("ask", "search", "<<include>>"), ("ret", "fine", "<<extend>>"),
          ("issue", "check", "<<include>>")],
    size=(14, 8.4), sys_box=(3.2, 0.5, 7.6, 7.5),
)

# 4. Sequence — перевірка email (комп'ютер ↔ сервер)
sequence(
    os.path.join(out, "04_sequence_email.pdf"),
    "Sequence діаграма: перевірка email між комп'ютером і сервером",
    [("user", "Користувач", "actor"), ("pc", ":Комп'ютер\n(поштовий клієнт)", "object"),
     ("srv", ":Поштовий сервер", "object"), ("box", ":Поштова скринька", "db")],
    [
        ("user", "pc", "1: перевірити пошту()", "sync"),
        ("pc", "srv", "2: автентифікація(login, password)", "sync"),
        ("srv", "pc", "3: OK, сесію відкрито", "return"),
        ("pc", "srv", "4: запит нових Email()", "sync"),
        ("srv", "box", "5: вибрати непрочитані()", "sync"),
        ("box", "srv", "6: список листів", "return"),
        ("srv", "pc", "7: новий Email (заголовки)", "return"),
        ("pc", "srv", "8: вивантажити Email(id)", "sync"),
        ("srv", "pc", "9: тіло листа + вкладення", "return"),
        ("pc", "user", "10: показати лист", "return"),
        ("user", "pc", "11: написати відповідь()", "sync"),
        ("pc", "srv", "12: надіслати Email(відповідь)", "async"),
        ("srv", "pc", "13: Email надіслано", "return"),
        ("user", "pc", "14: відмінити надсилання()", "sync"),
        ("pc", "srv", "15: відкликати Email(id)", "async"),
        ("srv", "pc", "16: надсилання відмінено", "return"),
        ("pc", "srv", "17: видалити старі Email(старші за 30 днів)", "sync"),
        ("srv", "box", "18: delete(старі листи)", "sync"),
        ("box", "srv", "19: видалено N листів", "return"),
        ("srv", "pc", "20: OK", "return"),
    ],
    width=13,
    frames=[("alt", "користувач відповідає", 10, 15, 13, "користувач відміняє надсилання"),
            ("opt", "увімкнено автоочищення", 16, 19, None, None)],
)
print("ok")

# ---- Communication та State Machine (ручне розміщення) ----
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch


def box(ax, x, y, text, fc="#EAF2FF", w=2.6, h=0.8, rounded=False, underline=False, fs=10.5):
    st = "round,pad=0.02,rounding_size=0.3" if rounded else "square,pad=0.02"
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=st, fc=fc, ec="black", lw=1.3))
    t = ax.text(x, y, text, ha="center", va="center", fontsize=fs, fontweight="bold")
    if underline:
        ax.plot([x - w * 0.38, x + w * 0.38], [y - 0.2, y - 0.2], "k", lw=0.8)


def msg(ax, x, y, text, angle=0, arrow_dir=(1, 0), fs=9):
    """підпис повідомлення з маленькою стрілкою напрямку (communication)"""
    ax.text(x, y, text, ha="left", va="center", fontsize=fs,
            bbox=dict(fc="white", ec="none", alpha=0.9))


# 6. Communication — колл-центр
fig, ax = plt.subplots(figsize=(14, 8.5))
ax.set_xlim(0, 14); ax.set_ylim(0, 8.5); ax.axis("off")
ax.set_title("Communication діаграма: взаємодія клієнта з колл-центром", fontsize=14, fontweight="bold")
N = {"client": (1.8, 4.2), "ivr": (5.5, 7.2), "queue": (10.5, 7.2), "op": (7.5, 4.2),
     "crm": (12.2, 4.2), "sup": (5.5, 1.2)}
labels = {"client": ":Клієнт", "ivr": ":IVR-меню", "queue": ":ЧергаДзвінків", "op": "оператор1:Оператор",
          "crm": ":CRM-система", "sup": ":Супервізор"}
for k, (x, y) in N.items():
    box(ax, x, y, labels[k], fc="#FFFBEA" if k == "client" else ("#EFFFEA" if k == "crm" else "#EAF2FF"), w=2.9,
        underline=True)
links = [("client", "ivr"), ("ivr", "queue"), ("queue", "op"), ("op", "crm"), ("client", "op"), ("op", "sup"),
         ("sup", "client")]
for a, b in links:
    (x1, y1), (x2, y2) = N[a], N[b]
    ax.plot([x1, x2], [y1, y2], "k", lw=1.1, zorder=0)
T = [
    (2.0, 6.3, "1: зателефонувати() →\n3: обрати пункт меню(«підтримка») →\n← 2: привітання, голосове меню"),
    (6.6, 7.65, "4: поставити в чергу(дзвінок) →"),
    (9.2, 5.85, "5: зʼєднати з вільним\n     оператором() ↙"),
    (8.9, 3.25, "6: знайти клієнта(телефон) →\n7: створити звернення() →\n11: закрити звернення(статус) →"),
    (2.7, 4.75, "← 8: консультація / рішення\n← 12: запропонувати оцінити якість\n13: оцінка(5) →"),
    (6.6, 2.55, "9 [складне питання]:\n   ескалація(звернення) ↙"),
    (0.3, 2.1, "← 10: зворотний дзвінок()"),
]
for x, y, t in T:
    ax.text(x, y, t, fontsize=9.3, va="center", bbox=dict(fc="white", ec="#bbb", lw=0.5, alpha=0.95))
fig.tight_layout(); fig.savefig(os.path.join(out, "06_communication_callcenter.pdf")); plt.close(fig)

# 8. State Machine — вода
fig, ax = plt.subplots(figsize=(13, 8))
ax.set_xlim(0, 13); ax.set_ylim(0, 8); ax.axis("off")
ax.set_title("State Machine діаграма: агрегатні стани води", fontsize=14, fontweight="bold")
S = {"ice": (2.5, 2.0), "water": (6.5, 5.8), "steam": (10.5, 2.0)}
box(ax, *S["ice"], "Лід\n(твердий стан)\ndo / t ≤ 0 °C", fc="#E3F2FD", w=2.8, h=1.3, rounded=True)
box(ax, *S["water"], "Вода\n(рідкий стан)\ndo / 0 °C < t < 100 °C", fc="#BBDEFB", w=3.2, h=1.3, rounded=True)
box(ax, *S["steam"], "Пар\n(газоподібний стан)\ndo / t ≥ 100 °C", fc="#F5F5F5", w=2.9, h=1.3, rounded=True)
ax.add_patch(plt.Circle((6.5, 7.6), 0.15, color="black"))
ax.add_patch(FancyArrowPatch((6.5, 7.45), (6.5, 6.47), arrowstyle="-|>", mutation_scale=15))
ax.text(6.65, 7.0, "[t = 20 °C]", fontsize=9.5)


def tr(p1, p2, text, rad, tx, ty):
    ax.add_patch(FancyArrowPatch(p1, p2, connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>", mutation_scale=15, lw=1.2))
    ax.text(tx, ty, text, fontsize=9.5, ha="center", va="center", bbox=dict(fc="white", ec="none", alpha=0.9))


tr((2.9, 2.67), (5.0, 5.3), "", -0.15, 0, 0)
ax.text(2.2, 4.3, "плавлення\n[t > 0 °C] / поглинання тепла", fontsize=9.5, ha="center")
tr((5.2, 5.15), (3.4, 2.67), "", -0.15, 0, 0)
ax.text(5.3, 3.6, "кристалізація\n(замерзання)\n[t < 0 °C] / віддача тепла", fontsize=9.5, ha="center")
tr((8.0, 5.3), (10.1, 2.67), "", -0.15, 0, 0)
ax.text(7.7, 3.6, "пароутворення\n(кипіння)\n[t ≥ 100 °C] / поглинання тепла", fontsize=9.5, ha="center")
tr((11.0, 2.67), (8.1, 5.6), "", -0.2, 0, 0)
ax.text(11.0, 4.6, "конденсація\n[t < 100 °C] / віддача тепла", fontsize=9.5, ha="center")
tr((3.9, 2.2), (9.05, 2.2), "", 0, 0, 0)
ax.text(6.5, 2.45, "сублімація [низький тиск] / поглинання тепла", fontsize=9.5, ha="center")
tr((9.05, 1.7), (3.9, 1.7), "", 0, 0, 0)
ax.text(6.5, 1.4, "десублімація [t < 0 °C, низький тиск] / віддача тепла", fontsize=9.5, ha="center")
fig.tight_layout(); fig.savefig(os.path.join(out, "08_state_water.pdf")); plt.close(fig)
print("ok2")
