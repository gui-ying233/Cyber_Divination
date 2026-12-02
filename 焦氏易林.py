from datetime import date, datetime
from pathlib import Path
from secrets import randbelow
from 历法 import Solar, 儒略日, 公历时刻, 地支, 天干, 日干支
from 易卦 import 六十四卦, 卦名


卦序 = "乾 坤 屯 蒙 需 訟 師 比 小畜 履 泰 否 同人 大有 謙 豫 隨 蠱 臨 觀 噬嗑 賁 剝 復 無妄 大畜 頤 大過 坎 離 咸 恆 遯 大壯 晉 明夷 家人 睽 蹇 解 損 益 夬 姤 萃 升 困 井 革 鼎 震 艮 漸 歸妹 豐 旅 巽 兌 渙 節 中孚 小過 既濟 未濟".split()
简名 = str.maketrans("訟師謙隨蠱臨觀賁剝復無頤過離恆遯壯晉損漸歸豐兌渙節濟", "讼师谦随蛊临观贲剥复无颐过离恒遁壮晋损渐归丰兑涣节济")
全名 = sorted(六十四卦)
卦号 = {别名: i for i, (正名, 显示) in enumerate(zip(卦序, 全名)) for 别名 in (正名, 正名.translate(简名), str(i + 1), 显示[0], 显示[2:])}
四正 = {"春分": "震", "夏至": "離", "秋分": "兌", "冬至": "坎"}
干支直日 = [名 for 名 in 卦序 if 名 not in 四正.values()]
节气直日 = {
    "小寒": ("屯", "謙", "睽", "升", "臨"),
    "立春": ("小過", "蒙", "益", "漸", "泰"),
    "惊蛰": ("需", "隨", "晉", "解", "大壯"),
    "清明": ("豫", "訟", "蠱", "革", "夬"),
    "立夏": ("旅", "師", "比", "小畜", "乾"),
    "芒种": ("大有", "家人", "井", "咸", "姤"),
    "小暑": ("鼎", "豐", "渙", "履", "遯"),
    "立秋": ("恆", "節", "同人", "損", "否"),
    "白露": ("巽", "萃", "大畜", "賁", "觀"),
    "寒露": ("歸妹", "無妄", "明夷", "困", "剝"),
    "立冬": ("艮", "既濟", "噬嗑", "大過", "坤"),
    "大雪": ("未濟", "蹇", "頤", "中孚", "復"),
}
元籥节序: tuple[str, ...] = tuple("冬至 小寒 大寒 立春 雨水 惊蛰 春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪".split())
元籥卦序 = (
    "渙 未濟 師 困 艮 遯 蹇 小過 漸 旅 謙 咸 無妄 屯 頤 益 噬嗑 復 隨 巽 姤 井 蠱 "
    "恆 鼎 升 大過 同人 既濟 賁 家人 豐 明夷 革 坤 否 比 剝 觀 豫 晉 萃 履 節 損 "
    "中孚 歸妹 睽 臨 乾 需 大畜 大壯 小畜 大有 泰 夬 訟 蒙 解"
).split()


def 定卦(输入: str) -> int:
    if 输入 not in 卦号:
        raise ValueError("请输入卦名、卦符或文王卦序1～64")
    return 卦号[输入]


def 筮卦(输入: list[str]) -> tuple[int, int]:
    if len(输入) == 6:
        爻 = tuple(map(int, 输入))
        if any(数 not in (6, 7, 8, 9) for 数 in 爻):
            raise ValueError("须输入初爻至上爻的六个6～9")
    else:
        爻 = tuple(sum(2 + randbelow(2) for _ in range(3)) for _ in range(6))
        print("木丸得爻：" + " ".join(map(str, 爻)))
    变 = tuple(1 - 数 % 2 if 数 in (6, 9) else 数 % 2 for 数 in 爻)
    return 定卦(卦名(爻)[0]), 定卦(卦名(变)[0])


def 交节日(时刻: datetime) -> dict[date, str]:
    历 = Solar.fromJulianDay(儒略日(时刻)).getLunar()
    节气别称 = {"DA_XUE": "大雪", "DONG_ZHI": "冬至", "XIAO_HAN": "小寒", "DA_HAN": "大寒", "LI_CHUN": "立春", "YU_SHUI": "雨水", "JING_ZHE": "惊蛰"}
    return {日期: 节气别称.get(名, 名) for 名, 节气 in 历.getJieQiTable().items()
            if (日期 := date.fromordinal(int(节气.getJulianDay() + 0.5) - 1721425)) <= 时刻.date()}


def 值日卦(时刻: datetime, 算法: str) -> int:
    节气日 = 交节日(时刻)
    今日节气 = 节气日.get(时刻.date(), "")
    if 今日节气 in 四正 and (算法 != "4" or 今日节气 != "冬至"):
        return 定卦(四正[今日节气])
    if 算法 == "2":
        日 = 日干支(时刻.date())
        return 定卦(干支直日[next(i for i in range(60) if (天干[i % 10], 地支[i % 12]) == (日[0], 日[1]))])
    候选 = 节气直日.keys() | ({"冬至"} if 算法 == "4" else set())
    节始 = max(日 for 日, 名 in 节气日.items() if 名 in 候选)
    节名 = 节气日[节始]
    日数 = (时刻.date() - 节始).days
    if 算法 == "4" and 节名 == "冬至":
        return 定卦("頤" if 日数 < 3 else "中孚" if 日数 < 9 else "復")
    if 算法 == "4" and 节名 == "大雪":
        return 定卦(节气直日[节名][min(日数 // 6, 2)])
    if 日数 >= 30:
        raise ValueError(f"{节名}起第{日数 + 1}日超出原表所列30日")
    return 定卦(节气直日[节名][日数 // 6])


def 元籥值日(时刻: datetime) -> tuple[int, int]:
    节气日 = 交节日(时刻)
    节始 = max(节气日)
    节名 = 节气日[节始]
    日数 = (时刻.date() - 节始).days
    if 日数 >= 15:
        raise ValueError(f"{节名}起第{日数 + 1}日超出《元籥》原图所列15日")
    序, 爻 = divmod((元籥节序.index(节名) * 15 + 日数 + 3) % 360, 6)
    return 定卦(元籥卦序[序]), 爻 + 1


def 变爻(卦: int, 动爻: tuple[int, ...]) -> int:
    if len(set(动爻)) != len(动爻) or any(爻 < 1 or 爻 > 6 for 爻 in 动爻):
        raise ValueError("动爻须为不重复的1～6")
    卦位 = 六十四卦.index(全名[卦])
    for 爻 in 动爻:
        卦位 ^= 1 << (6 - 爻)
    return 定卦(六十四卦[卦位][0])


算法 = input("选择方法（1 黄伯思本卦之卦；2 项安世干支直日；3《焦林直日》节气表；4《笺释》分卦直日；5《元籥》分爻起卦）：").strip()
if 算法 not in ("1", "2", "3", "4", "5"):
    raise ValueError("须选择1～5")
if 算法 == "1":
    输入 = input("输入本卦与之卦（静卦只填本卦），或六个爻数；回车用《笺释》木丸筮法：").split()
    if len(输入) in (1, 2):
        本卦, 之卦 = 定卦(输入[0]), 定卦(输入[-1])
    elif len(输入) in (0, 6):
        本卦, 之卦 = 筮卦(输入)
    else:
        raise ValueError("须输入一卦、两卦或六个爻数")
elif 算法 == "5":
    时刻 = 公历时刻(input("输入公历年月日（北京时间，回车取今日）："))
    本卦, 爻 = 元籥值日(时刻)
    之卦 = 变爻(本卦, (爻,))
    print(f"值日爻：{卦序[本卦]}第{爻}爻")
    print(f"值日变卦：{卦序[之卦]}")
    for 次 in ("第一", "第二"):
        动 = input(f"{次}筮的动爻（1～6，用空格分隔；回车结束）：").split()
        if not 动:
            break
        之卦 = 变爻(之卦, tuple(map(int, 动)))
        print(f"{次}筮变卦：{卦序[之卦]}")
else:
    时刻 = 公历时刻(input("输入公历年月日（北京时间，回车取今日）："))
    本卦 = 值日卦(时刻, 算法)
    输入 = input("输入所筮本卦或六个爻数；回车用《笺释》木丸筮法：").split()
    if len(输入) == 1:
        之卦 = 定卦(输入[0])
    elif len(输入) in (0, 6):
        之卦, _ = 筮卦(输入)
    else:
        raise ValueError("须输入所筮本卦或六个爻数")
    print(f"值日卦：{全名[本卦]}")

if 算法 != "5":
    林 = {}
    with Path(__file__).with_suffix(".tsv").open(encoding="utf-8") as 文本:
        for 行 in 文本:
            原, 变, 辞 = 行.rstrip("\n").split("\t")
            林[原, 变] = 辞
    print(f"{卦序[本卦]}之{卦序[之卦]}")
    print(f"林辞（文渊阁四库本）：{林[卦序[本卦], 卦序[之卦]]}")
