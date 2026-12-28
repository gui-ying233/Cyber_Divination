import unittest
from datetime import date, timedelta
from tests import 运行


class 古籍占例(unittest.TestCase):
    # 《焦氏易林》文渊阁本提要引李善注《文选》所录永平5年秋沛献王辅辨为震之蹇，提要引「蚁封穴户」，卷4林辞作「蚁封户穴」。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0808冊.djvu?page=275 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0808冊.djvu?page=408
    def test_云台震之蹇(self):
        输出 = 运行("焦氏易林.py", "1\n震 蹇\n")
        self.assertIn("震之蹇", 输出)
        self.assertIn("蟻封户穴大雨將集", 输出)


    # 文渊阁四库本《焦氏易林》卷首〈较定易林原序〉及卷1，原序载卦爻不动看本卦林辞，乾之乾见影印页272。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0808冊.djvu?page=277
    def test_乾卦不动(self):
        输出 = 运行("焦氏易林.py", "1\n7 7 7 7 7 7\n")
        self.assertIn("乾之乾", 输出)
        self.assertIn("道陟多阪胡言連蹇", 输出)

    # 文渊阁四库本《焦氏易林》卷首黄伯思序记雍熙2年王佖筮得观之贲，卷2影印页321同载四句。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0808冊.djvu?page=277 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0808冊.djvu?page=326
    def test_王佖观之贲(self):
        输出 = 运行("焦氏易林.py", "1\n观 贲\n")
        self.assertIn("觀之賁", 输出)
        self.assertIn("東行無門西出華山道塞於難遊子為患", 输出)

    # 国图藏《焦氏易林》PDF第1册第4页〈沙随程迥记验〉载宣和末崔相公得大过之遁，记验作「兵来我后」，文渊阁本该林作「兵交我后」。 https://commons.wikimedia.org/wiki/File:NLC892-411999028959-160263_焦氏易林_第1冊.pdf?page=4 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0808冊.djvu?page=348
    def test_崔相公大过之遁(self):
        输出 = 运行("焦氏易林.py", "1\n大过 遁\n")
        self.assertIn("大過之遯", 输出)
        self.assertIn("坐席未温憂來扣門踰牆北走兵交我後脱於虎口", 输出)

    # 国图藏《焦氏易林》PDF第1册第5页〈沙随程迥记验〉载绍兴末遇解之大壮，记验作「遂自灭身」，文渊阁本该林作「还自灭身」。 https://commons.wikimedia.org/wiki/File:NLC892-411999028959-160263_焦氏易林_第1冊.pdf?page=5 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0808冊.djvu?page=380
    def test_绍兴末解之大壮(self):
        输出 = 运行("焦氏易林.py", "1\n解 大壮\n")
        self.assertIn("解之大壯", 输出)
        self.assertIn("驕胡火形造惡作凶無所能成還自滅身", 输出)

    # 大业堂刊本《焦氏易林》卷首〈刊焦氏易林说〉载马燐筮得讼之随，所引林辞与文渊阁本同。 https://commons.wikimedia.org/wiki/File:NLC892-411999029163-148465_焦氏易林_第1冊.pdf?page=13
    def test_马燐讼之随(self):
        输出 = 运行("焦氏易林.py", "1\n讼 随\n")
        self.assertIn("訟之隨\n", 输出)
        self.assertIn("甲乙丙丁俱歸我庭三丑六子入門見母", 输出)

    # 朱彝尊《明诗综》卷77金俊明条〈诗话〉载壬午秋筮焦氏易林得蛊之艮。 https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301015758-297979_明詩綜_一百卷_第27冊.pdf?page=57
    def test_金俊明蛊之艮(self):
        输出 = 运行("焦氏易林.py", "1\n蛊 艮\n")
        self.assertIn("蠱之艮\n", 输出)

    # 程迥《周易章句外编》记绍兴三十一年沈丞相筮得比之随，所引作「若悲雄雌」「与叔分离」，文渊阁本林辞作「雌雄苦悲」「与母分离」。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0012冊.djvu?page=619 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0808冊.djvu?page=295
    def test_沈丞相比之随(self):
        输出 = 运行("焦氏易林.py", "1\n比 随\n")
        self.assertIn("比之隨", 输出)
        self.assertIn("過時不歸雌雄苦悲徘徊外國與母分離", 输出)

    # 程迥《周易章句外编》在沈氏占例后以乾之姤、乾之同人、泰之豫三则林辞与《周易》辞比较。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0012冊.djvu?page=620
    def test_周易章句外编举林辞(self):
        for 本卦, 之卦, 辞 in (
            ("乾", "姤", "仁政不暴"),
            ("乾", "同人", "子號索哺母行求食"),
            ("泰", "豫", "莊公築館"),
        ):
            with self.subTest(本卦=本卦, 之卦=之卦):
                输出 = 运行("焦氏易林.py", f"1\n{本卦} {之卦}\n")
                self.assertIn(f"{本卦}之{之卦}\n", 输出)
                self.assertIn(辞, 输出)

    # 文渊阁本《焦氏易林》卷4叶40背在比、履之间题「小过」，后文另有小过。该处按全书卦序唯一对应小畜。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0808冊.djvu?page=409
    # def test_艮之小畜错题(self):
    #     输出 = 运行("焦氏易林.py", "1\n艮 小畜\n")
    #     self.assertIn("艮之小畜", 输出)
    #     self.assertIn("辰次降婁王駕巡狩廣施德惠國安無憂", 输出)

    # 《经义考》卷6引项安世，原书明举甲子乾、乙丑坤、癸亥未济，坎、离、震、兑各直冬至、夏至、春分、秋分。公历为等价输入。 https://commons.wikimedia.org/wiki/File:SSID-12521415_經義考_2.pdf?page=93
    def test_项安世直日(self):
        for 日期, 值日 in (
            ("2024 01 01", "䷀ 乾为天"), ("2024 01 02", "䷁ 坤为地"), ("2024 02 29", "䷿ 火水未济"),
            ("2023 12 22", "䷜ 坎为水"), ("2024 06 21", "䷝ 离为火"),
            ("2024 03 20", "䷲ 震为雷"), ("2024 09 22", "䷹ 兑为泽"),
        ):
            with self.subTest(日期=日期):
                self.assertIn(f"值日卦：{值日}", 运行("焦氏易林.py", f"2\n{日期}\n乾\n"))

    # 聚珍仿宋印本〈焦林直日〉PDF第6～7页，立春起依次小过、蒙，各六日，冬至寄坎一日。公历为表中相应日位的等价输入。 https://commons.wikimedia.org/wiki/File:SSID-13003479_易林_卷1-4.pdf?page=6
    def test_焦林直日节气表(self):
        for 日期, 值日 in (("2024 02 04", "䷽ 雷山小过"), ("2024 02 09", "䷽ 雷山小过"), ("2024 02 10", "䷃ 山水蒙"), ("2023 12 22", "䷜ 坎为水")):
            with self.subTest(日期=日期):
                self.assertIn(f"值日卦：{值日}", 运行("焦氏易林.py", f"3\n{日期}\n乾\n"))

    # 聚珍仿宋印本〈焦林直日〉第6～7页完整六十卦直日表，每卦占六日，公历以2024年同节日期为起点。 https://commons.wikimedia.org/wiki/File:SSID-13003479_易林_卷1-4.pdf?page=6 https://commons.wikimedia.org/wiki/File:SSID-13003479_易林_卷1-4.pdf?page=7
    def test_焦林直日六十卦(self):
        for 节日, 五卦 in (
            ("2024-02-04", "小過 蒙 益 漸 泰"),
            ("2024-03-05", "需 隨 晉 解 大壯"),
            ("2024-04-04", "豫 訟 蠱 革 夬"),
            ("2024-05-05", "旅 師 比 小畜 乾"),
            ("2024-06-05", "大有 家人 井 咸 姤"),
            ("2024-07-06", "鼎 豐 渙 履 遯"),
            ("2024-08-07", "恆 節 同人 損 否"),
            ("2024-09-07", "巽 萃 大畜 賁 觀"),
            ("2024-10-08", "歸妹 無妄 明夷 困 剝"),
            ("2024-11-07", "艮 既濟 噬嗑 大過 坤"),
            ("2024-12-06", "未濟 蹇 頤 中孚 復"),
            ("2024-01-06", "屯 謙 睽 升 臨"),
        ):
            for 序, 卦 in enumerate(五卦.split()):
                日期 = date.fromisoformat(节日) + timedelta(days=序 * 6)
                with self.subTest(日期=日期, 卦=卦):
                    self.assertIn(f"{卦}之乾\n", 运行("焦氏易林.py", f"3\n{日期}\n乾\n"))

    # 国图《焦氏易林》卷首另载〈六十卦直日积分图〉，以一日八十分、每卦六日七分自复起推，和前页每卦六日的〈直日图例〉分列。 https://commons.wikimedia.org/wiki/File:NLC892-411999028959-160263_焦氏易林_第1冊.pdf?page=6

    # 国图《焦氏易林》〈笺释〉第19页首列二至二分四正卦，另有冬至逐日特例。此处检验春分震、夏至离、秋分兑。 https://commons.wikimedia.org/wiki/File:NLC416-06jh007397-1916_焦氏易林.pdf?page=19
    def test_笺释三分至四正(self):
        for 日期, 卦 in (("2024 03 20", "䷲ 震为雷"), ("2024 06 21", "䷝ 离为火"), ("2024 09 22", "䷹ 兑为泽")):
            with self.subTest(日期=日期):
                self.assertIn(f"值日卦：{卦}", 运行("焦氏易林.py", f"4\n{日期}\n乾\n"))

    # 国图《焦氏易林》〈笺释〉PDF第19页明确冬至第1～3日颐、第4～9日中孚、第10日起小寒前复。公历为冬至日位的等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-06jh007397-1916_焦氏易林.pdf?page=19
    def test_笺释冬至分卦(self):
        for 日期, 值日 in (("2023 12 22", "䷚ 山雷颐"), ("2023 12 24", "䷚ 山雷颐"), ("2023 12 25", "䷼ 风泽中孚"), ("2023 12 30", "䷼ 风泽中孚"), ("2023 12 31", "䷗ 地雷复")):
            with self.subTest(日期=日期):
                self.assertIn(f"值日卦：{值日}", 运行("焦氏易林.py", f"4\n{日期}\n乾\n"))

    # 国图《焦氏易林》〈笺释〉PDF第20页明定大雪起未济六日、蹇六日、继以颐初二三爻。公历为表中相应日位的等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-06jh007397-1916_焦氏易林.pdf?page=20
    def test_笺释大雪分卦(self):
        for 日期, 值日 in (("2023 12 07", "䷿ 火水未济"), ("2023 12 13", "䷦ 水山蹇"), ("2023 12 19", "䷚ 山雷颐")):
            with self.subTest(日期=日期):
                self.assertIn(f"值日卦：{值日}", 运行("焦氏易林.py", f"4\n{日期}\n乾\n"))

    # 《易林元籥十测》影印第28～29页，冬至直日图为涣四至上、未济六爻、师六爻，第28页正文末卦作坎，按第29页逐日图。公历为冬至日位的等价输入。 https://commons.wikimedia.org/wiki/File:CADAL02032880_易林元籥十測.djvu?page=29
    def test_元籥冬至日爻图(self):
        for 日期, 日爻 in (("2023 12 22", "渙第4爻"), ("2023 12 24", "渙第6爻"), ("2023 12 25", "未濟第1爻"), ("2023 12 31", "師第1爻")):
            with self.subTest(日期=日期):
                self.assertIn(f"值日爻：{日爻}", 运行("焦氏易林.py", f"5\n{日期}\n\n"))

    # 《易林元籥十测》第29～39页〈计开二十四气直日用爻〉，逐气取表中三段首爻，以同节公历日位代入。雨水末段第30页一处题「震」，第31页卦名及爻画均作无妄。 https://commons.wikimedia.org/wiki/File:CADAL02032880_易林元籥十測.djvu?page=29 https://commons.wikimedia.org/wiki/File:CADAL02032880_易林元籥十測.djvu?page=31
    def test_元籥二十四气日爻图(self):
        for 节日, 首爻, 三卦 in (
            ("2023-12-22", 4, "渙 未濟 師"),
            ("2024-01-06", 1, "困 艮 遯"),
            ("2024-01-20", 4, "遯 蹇 小過"),
            ("2024-02-04", 1, "漸 旅 謙"),
            ("2024-02-19", 4, "謙 咸 無妄"),
            ("2024-03-05", 1, "屯 頤 益"),
            ("2024-03-20", 4, "益 噬嗑 復"),
            ("2024-04-04", 1, "隨 巽 姤"),
            ("2024-04-19", 4, "姤 井 蠱"),
            ("2024-05-05", 1, "恆 鼎 升"),
            ("2024-05-20", 4, "升 大過 同人"),
            ("2024-06-05", 1, "既濟 賁 家人"),
            ("2024-06-21", 4, "家人 豐 明夷"),
            ("2024-07-06", 1, "革 坤 否"),
            ("2024-07-22", 4, "否 比 剝"),
            ("2024-08-07", 1, "觀 豫 晉"),
            ("2024-08-22", 4, "晉 萃 履"),
            ("2024-09-07", 1, "節 損 中孚"),
            ("2024-09-22", 4, "中孚 歸妹 睽"),
            ("2024-10-08", 1, "臨 乾 需"),
            ("2024-10-23", 4, "需 大畜 大壯"),
            ("2024-11-07", 1, "小畜 大有 泰"),
            ("2024-11-22", 4, "泰 夬 訟"),
            ("2024-12-06", 1, "蒙 解 渙"),
        ):
            卦一, 卦二, 卦三 = 三卦.split()
            for 日位, 卦, 爻 in ((0, 卦一, 首爻), (7 - 首爻, 卦二, 1), (13 - 首爻, 卦三, 1)):
                日期 = date.fromisoformat(节日) + timedelta(days=日位)
                with self.subTest(日期=日期, 卦=卦, 爻=爻):
                    self.assertIn(f"值日爻：{卦}第{爻}爻\n", 运行("焦氏易林.py", f"5\n{日期}\n\n"))

    # 《易林元籥十测》影印第40～41页〈卦气消长〉载一岁多用六爻，却举弘治17年冬至涣四、次年未济三；按六爻顺移应为未济四，例与规则差一位。 https://commons.wikimedia.org/wiki/File:CADAL02032880_易林元籥十測.djvu?page=41

    # 《易林元籥十测》影印第74页例举冬至涣四爻变讼，讼初爻变履。公历仅为等价的冬至日输入。 https://commons.wikimedia.org/wiki/File:CADAL02032880_易林元籥十測.djvu?page=74
    def test_元籥涣四变讼初变履(self):
        输出 = 运行("焦氏易林.py", "5\n2023 12 22\n1\n\n")
        self.assertIn("值日爻：渙第4爻", 输出)
        self.assertIn("值日变卦：訟", 输出)
        self.assertIn("第一筮变卦：履", 输出)

    # 天一阁藏本《易林元籥十测》末页续冬至例，明记履三爻变为乾。 https://commons.wikimedia.org/wiki/File:Tianyige-330000-1705-0002252_焦氏易林十六卷_漢焦贛撰_易林元籥十測_明盛如林纂著_清刻本.pdf?page=307
    def test_元籥履变乾(self):
        输出 = 运行("焦氏易林.py", "5\n2023 12 22\n1\n3\n")
        self.assertIn("值日变卦：訟", 输出)
        self.assertIn("第一筮变卦：履", 输出)
        self.assertIn("第二筮变卦：乾", 输出)

    # 《易林元籥十测》第75页连续举乾自初爻起一至六爻变，依次为姤、遯、否、观、剥、坤。 https://commons.wikimedia.org/wiki/File:CADAL02032880_易林元籥十測.djvu?page=75
    def test_元籥乾自初爻起变(self):
        for 动爻数, 之卦 in enumerate(("姤", "遯", "否", "觀", "剝", "坤"), 1):
            with self.subTest(动爻数=动爻数):
                六爻 = " ".join(["9"] * 动爻数 + ["7"] * (6 - 动爻数))
                self.assertIn(f"乾之{之卦}\n", 运行("焦氏易林.py", f"1\n{六爻}\n"))

    # 《大易通變》躋新堂本卷首〈占儀〉举上乾下坤、六爻皆少，得天地否，读否卦本辞。 https://commons.wikimedia.org/wiki/File:Harvard_drs_53238009_大易通變_v.1%28seq.1~seq.85%29：序、凡例、卷之一~卷之二.pdf?page=17
    def test_通变否卦不动(self):
        输出 = 运行("焦氏易林.py", "1\n8 8 8 7 7 7\n")
        self.assertIn("否之否\n", 输出)

    # 《大易通變》躋新堂本卷首〈占儀〉续举下坤初画老阴，坤变震，得天地否之天雷无妄。 https://commons.wikimedia.org/wiki/File:Harvard_drs_53238009_大易通變_v.1%28seq.1~seq.85%29：序、凡例、卷之一~卷之二.pdf?page=17
    def test_通变否初爻变无妄(self):
        输出 = 运行("焦氏易林.py", "1\n6 8 8 7 7 7\n")
        self.assertIn("否之無妄\n", 输出)

    # 《大易通變》躋新堂本卷2否之否作「秦為虎狼」，否之无妄作「天運循環」并标「補」，二辞均异于文渊阁四库本。 https://commons.wikimedia.org/wiki/File:Harvard_drs_53238009_大易通變_v.1%28seq.1~seq.85%29：序、凡例、卷之一~卷之二.pdf?page=54

    # 《大易通變》躋新堂本卷首〈占儀〉另载逐节分卦，冬至坎一日、颐二日、中孚六日、复六日，与《笺释》的冬至分卦不同。 https://commons.wikimedia.org/wiki/File:Harvard_drs_53238009_大易通變_v.1%28seq.1~seq.85%29：序、凡例、卷之一~卷之二.pdf?page=19
