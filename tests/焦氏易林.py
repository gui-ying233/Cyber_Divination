import unittest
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

    # 文渊阁本《焦氏易林》卷4叶40背在比、履之间题「小过」，后文另有小过。该处按全书卦序唯一对应小畜。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0808冊.djvu?page=409
    # def test_艮之小畜错题(self):
    #     输出 = 运行("焦氏易林.py", "1\n艮 小畜\n")
    #     self.assertIn("艮之小畜", 输出)
    #     self.assertIn("辰次降婁王駕巡狩廣施德惠國安無憂", 输出)

    # 《经义考》卷6引项安世，原书明举甲子乾、乙丑坤、癸亥未济及坎直冬至。公历为同干支、节日的等价输入。 https://commons.wikimedia.org/wiki/File:SSID-12521415_經義考_2.pdf?page=93
    def test_项安世直日(self):
        for 日期, 值日 in (("2024 01 01", "䷀ 乾为天"), ("2024 01 02", "䷁ 坤为地"), ("2024 02 29", "䷿ 火水未济"), ("2023 12 22", "䷜ 坎为水")):
            with self.subTest(日期=日期):
                self.assertIn(f"值日卦：{值日}", 运行("焦氏易林.py", f"2\n{日期}\n乾\n"))

    # 聚珍仿宋印本〈焦林直日〉PDF第6～7页，立春起依次小过、蒙，各六日，冬至寄坎一日。公历为表中相应日位的等价输入。 https://commons.wikimedia.org/wiki/File:SSID-13003479_易林_卷1-4.pdf?page=6
    def test_焦林直日节气表(self):
        for 日期, 值日 in (("2024 02 04", "䷽ 雷山小过"), ("2024 02 09", "䷽ 雷山小过"), ("2024 02 10", "䷃ 山水蒙"), ("2023 12 22", "䷜ 坎为水")):
            with self.subTest(日期=日期):
                self.assertIn(f"值日卦：{值日}", 运行("焦氏易林.py", f"3\n{日期}\n乾\n"))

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

    # 《易林元籥十测》影印第40～41页〈卦气消长〉载一岁多用六爻，却举弘治17年冬至涣四、次年未济三；按六爻顺移应为未济四，例与规则差一位。 https://commons.wikimedia.org/wiki/File:CADAL02032880_易林元籥十測.djvu?page=41

    # 《易林元籥十测》影印第74页例举冬至涣四爻变讼，讼初爻变履。公历仅为等价的冬至日输入。 https://commons.wikimedia.org/wiki/File:CADAL02032880_易林元籥十測.djvu?page=74
    def test_元籥涣四变讼初变履(self):
        输出 = 运行("焦氏易林.py", "5\n2023 12 22\n1\n\n")
        self.assertIn("值日爻：渙第4爻", 输出)
        self.assertIn("值日变卦：訟", 输出)
        self.assertIn("第一筮变卦：履", 输出)

    # 《易林元籥十测》影印第74～75页同例续言履爻变为乾，未标爻位，按两卦之差唯一反推第三爻。 https://commons.wikimedia.org/wiki/File:CADAL02032880_易林元籥十測.djvu?page=75
    # def test_元籥履变乾(self):
    #     输出 = 运行("焦氏易林.py", "5\n2023 12 22\n1\n3\n")
    #     self.assertIn("值日变卦：訟", 输出)
    #     self.assertIn("第一筮变卦：履", 输出)
    #     self.assertIn("第二筮变卦：乾", 输出)
