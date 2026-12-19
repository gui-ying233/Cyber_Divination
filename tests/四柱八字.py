import unittest
from tests import 运行


class 古籍命例(unittest.TestCase):
    # 《三命通会》卷2〈论大运〉腊月巳至立春申共五日三时，折一岁九月；1925年输入取同节差至日计。 https://commons.wikimedia.org/wiki/File:NLC416-13jh000156-94145_三命通會.pdf?page=114
    def test_三命通会五日三时(self):
        输出 = 运行("四柱八字.py", "1925 01 30 09 36\n男\n1\n\n")
        self.assertIn("起运：顺行，1岁9月0日", 输出)

    # 《三命通会》卷2〈论小运〉原载男起丙寅顺行、女起壬申逆行。 https://commons.wikimedia.org/wiki/File:NLC416-13jh000156-94145_三命通會.pdf?page=120
    def test_三命通会男女定起小运(self):
        for 性别, 小运 in (("男", "丙寅 丁卯"), ("女", "壬申 辛未")):
            with self.subTest(性别=性别):
                输出 = 运行("四柱八字.py", f"1924 02 20 00\n{性别}\n\n1\n")
                self.assertIn(f"小运（1至10岁）：{小运}", 输出)

    # 《三命通会》卷2〈论小运〉引醉醒子例，阳命甲子时生，一岁乙丑、二岁丙寅；公历为等价的阳年甲子时。 https://commons.wikimedia.org/wiki/File:NLC416-13jh000156-94145_三命通會.pdf?page=120
    def test_醉醒子阳男甲子时小运(self):
        输出 = 运行("四柱八字.py", "1924 02 20 00\n男\n\n2\n")
        self.assertIn("四柱：甲子 丙寅 己巳 甲子", 输出)
        self.assertIn("小运（1至10岁）：乙丑 丙寅", 输出)

    # 《评注渊海子平》卷1五阳干通变表、地支藏遁歌；公历为甲日亥支的等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-15jh007754-99036_淵海子平_子平真詮.pdf?page=36 https://commons.wikimedia.org/wiki/File:NLC416-15jh007754-99036_淵海子平_子平真詮.pdf?page=54
    def test_渊海子平十神藏干(self):
        输出 = 运行("四柱八字.py", "2024 01 01 22\n\n")
        self.assertIn("日主：甲木", 输出)
        self.assertIn("年柱：癸卯 正印，藏干：乙劫财", 输出)
        self.assertIn("时柱：乙亥 劫财，藏干：壬偏印 甲比肩\n", 输出)

    # 文渊阁本《名义考》卷2〈夜子时〉载有子初即属来日之法；沿用袁氏夜子例之日时演算。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0856冊.djvu?page=319 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=87
    def test_名义考子初换日(self):
        输出 = 运行("四柱八字.py", "1914 02 04 23 35\n2\n\n")
        self.assertIn("四柱：甲寅 丙寅 壬戌 庚子", 输出)

    # 《新命理探原》〈起大运法〉第一例，壬子正月初九辰时男，原书按时辰折三岁欠十日。 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=83
    def test_袁氏阳男顺运(self):
        输出 = 运行("四柱八字.py", "1912 02 26 08\n男\n2\n\n")
        self.assertIn("四柱：壬子 壬寅 壬申 甲辰", 输出)
        self.assertIn("起运：顺行，2岁11月20日", 输出)
        self.assertIn("大运：癸卯 甲辰 乙巳 丙午 丁未 戊申 己酉 庚戌", 输出)

    # 《新命理探原》〈起大运法〉第二例，壬子腊月廿九戌时女，立春后入癸丑年，折十岁欠四十日。 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=84
    def test_袁氏阴女顺运(self):
        输出 = 运行("四柱八字.py", "1913 02 04 20\n女\n2\n\n")
        self.assertIn("四柱：癸丑 甲寅 丙辰 戊戌", 输出)
        self.assertIn("起运：顺行，9岁10月20日", 输出)
        self.assertIn("大运：乙卯 丙辰 丁巳 戊午 己未 庚申 辛酉 壬戌", 输出)

    # 《新命理探原》〈起大运法〉第三例沿第二例日时改男，距立春一时辰，折十日。 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=85
    def test_袁氏阴男逆运(self):
        输出 = 运行("四柱八字.py", "1913 02 04 20\n男\n2\n\n")
        self.assertIn("四柱：癸丑 甲寅 丙辰 戊戌", 输出)
        self.assertIn("起运：逆行，0岁0月10日", 输出)
        self.assertIn("大运：癸丑 壬子 辛亥 庚戌 己酉 戊申 丁未 丙午", 输出)

    # 《新命理探原》〈起大运法〉第四例沿第一例日时改女，原书折七岁欠二十日。 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=86
    def test_袁氏阳女逆运(self):
        输出 = 运行("四柱八字.py", "1912 02 26 08\n女\n2\n\n")
        self.assertIn("四柱：壬子 壬寅 壬申 甲辰", 输出)
        self.assertIn("起运：逆行，6岁11月10日", 输出)
        self.assertIn("大运：辛丑 庚子 己亥 戊戌 丁酉 丙申 乙未 甲午", 输出)

    # 《新命理探原》〈起小运法附夜子时说〉例一，民国3年交立春后夜子时。 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=87
    def test_袁氏交立春后夜子(self):
        输出 = 运行("四柱八字.py", "1914 02 04 23 35\n1\n男\n2\n\n")
        self.assertIn("四柱：甲寅 丙寅 辛酉 庚子", 输出)
        self.assertIn("起运：顺行，9岁11月5日", 输出)
        self.assertIn("大运：丁卯 戊辰 己巳 庚午 辛未 壬申 癸酉 甲戌", 输出)

    # 《新命理探原》〈起小运法附夜子时说〉例二，民国3年次日正子时。 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=88
    def test_袁氏次日正子(self):
        输出 = 运行("四柱八字.py", "1914 02 05 00 35\n女\n2\n\n")
        self.assertIn("四柱：甲寅 丙寅 壬戌 庚子", 输出)
        self.assertIn("起运：逆行，0岁0月5日", 输出)
        self.assertIn("大运：乙丑 甲子 癸亥 壬戌 辛酉 庚申 己未 戊午", 输出)

    # 《新命理探原》〈起小运法附夜子时说〉例三，民国3年立春前亥时，仍以上年及丑月排柱。 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=89
    def test_袁氏立春前亥时(self):
        输出 = 运行("四柱八字.py", "1914 02 04 21 35\n女\n2\n\n")
        self.assertIn("四柱：癸丑 乙丑 辛酉 己亥", 输出)
        self.assertIn("起运：顺行，0岁0月5日", 输出)
        self.assertIn("大运：丙寅 丁卯 戊辰 己巳 庚午 辛未 壬申 癸酉", 输出)

    # 《韦千里命学讲义》卷1〈起例问答〉，丁酉正月初二立春后亥时用丁酉，立春前酉时仍丙申。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=19
    def test_韦氏立春前后年柱(self):
        for 时刻, 年柱 in (("22", "丁酉"), ("18", "丙申")):
            with self.subTest(时刻=时刻):
                输出 = 运行("四柱八字.py", f"1897 02 03 {时刻}\n\n")
                self.assertIn(f"四柱：{年柱} ", 输出)

    # 《韦千里命学讲义》卷1〈起例问答〉，戊戌腊月廿四巳时已交立春，用来年己亥。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=20
    def test_韦氏腊月交立春后年柱(self):
        输出 = 运行("四柱八字.py", "1899 02 04 10\n\n")
        self.assertIn("四柱：己亥 ", 输出)

    # 《韦千里命学讲义》卷1〈起例问答〉列五类年干的寅、卯、辰月柱，公历各取交节后的同年干实例。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=21 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=22
    def test_韦氏五虎遁前三月(self):
        for 年, 年柱, 月柱表 in (
            (2024, "甲辰", ("丙寅", "丁卯", "戊辰")),
            (2025, "乙巳", ("戊寅", "己卯", "庚辰")),
            (2026, "丙午", ("庚寅", "辛卯", "壬辰")),
            (2027, "丁未", ("壬寅", "癸卯", "甲辰")),
            (2028, "戊申", ("甲寅", "乙卯", "丙辰")),
        ):
            for 月, 月柱 in enumerate(月柱表, 2):
                with self.subTest(年=年, 月=月):
                    输出 = 运行("四柱八字.py", f"{年} {月} 15 12\n\n")
                    self.assertIn(f"四柱：{年柱} {月柱} ", 输出)

    # 《韦千里命学讲义》卷1〈起例问答〉，癸卯三月初九卯时未交清明为乙卯月，辰时已交为丙辰月。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=23
    def test_韦氏清明前后月柱(self):
        for 时刻, 月柱 in (("06", "乙卯"), ("08", "丙辰")):
            with self.subTest(时刻=时刻):
                输出 = 运行("四柱八字.py", f"1903 04 06 {时刻}\n\n")
                self.assertIn(f"四柱：癸卯 {月柱} ", 输出)

    # 《韦千里命学讲义》卷1〈起例问答〉，癸卯十一月二十丑时已交小寒，用乙丑月。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=24
    def test_韦氏冬月交小寒后月柱(self):
        输出 = 运行("四柱八字.py", "1904 01 07 02\n\n")
        self.assertIn("四柱：癸卯 乙丑 ", 输出)

    # 《韦千里命学讲义》卷1〈起例问答〉例4、5，癸卯正月初八卯时未立春，辰时已立春，年柱和月柱并换。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=25
    def test_韦氏癸卯日内交立春(self):
        for 时, 年月柱 in (("06", "壬寅 癸丑"), ("08", "癸卯 甲寅")):
            with self.subTest(时=时):
                输出 = 运行("四柱八字.py", f"1903 02 05 {时}\n\n")
                self.assertIn(f"四柱：{年月柱} ", 输出)

    # 《韦千里命学讲义》卷1〈起例问答〉例6、7，癸卯腊月二十申时已进甲辰丙寅，午时仍癸卯乙丑。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=26 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=27
    def test_韦氏腊月二十立春前后(self):
        for 时, 年月柱 in (("16", "甲辰 丙寅"), ("12", "癸卯 乙丑")):
            with self.subTest(时=时):
                输出 = 运行("四柱八字.py", f"1904 02 05 {时}\n\n")
                self.assertIn(f"四柱：{年月柱} ", 输出)

    # 《韦千里命学讲义》卷1〈起例问答〉推日例，癸亥岁正月朔庚申，初八丁卯，列年、月、日柱。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=27 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=28
    def test_韦氏癸亥正月初八日柱(self):
        输出 = 运行("四柱八字.py", "1923 02 23 12\n\n")
        self.assertIn("四柱：癸亥 甲寅 丁卯 ", 输出)

    # 《韦千里命学讲义》卷1〈起例问答〉推时法列五类日干的子、丑、寅时柱，公历取相应日干。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=28 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=29
    def test_韦氏五鼠遁前三时(self):
        for 日, 时柱表 in (
            (1, ("甲子", "乙丑", "丙寅")),
            (2, ("丙子", "丁丑", "戊寅")),
            (3, ("戊子", "己丑", "庚寅")),
            (4, ("庚子", "辛丑", "壬寅")),
            (5, ("壬子", "癸丑", "甲寅")),
        ):
            for 小时, 时柱 in zip((0, 2, 4), 时柱表):
                with self.subTest(日=日, 小时=小时):
                    输出 = 运行("四柱八字.py", f"2024 01 {日} {小时}\n\n")
                    self.assertRegex(输出, rf"四柱：\S+ \S+ \S+ {时柱}\n")

    # 《韦千里命学讲义》卷1〈起例问答〉乙丑年戊寅月男逆女顺，两盘各列六部大运，公历取同年同月的等价日期。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=30 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=31
    def test_韦氏乙丑戊寅月男女运(self):
        for 性别, 大运 in (
            ("男", "丁丑 丙子 乙亥 甲戌 癸酉 壬申"),
            ("女", "己卯 庚辰 辛巳 壬午 癸未 甲申"),
        ):
            with self.subTest(性别=性别):
                输出 = 运行("四柱八字.py", f"1925 02 15 12\n{性别}\n3\n\n")
                self.assertIn("四柱：乙丑 戊寅 ", 输出)
                self.assertIn(f"大运：{大运}", 输出)

    # 《韦千里命学讲义》卷1〈起例问答〉男命例一，甲子正月十五子时，五岁一百四十日交首运。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=33
    def test_韦氏甲子年男运(self):
        输出 = 运行("四柱八字.py", "1924 02 19 00\n男\n3\n\n")
        self.assertIn("四柱：甲子 丙寅 戊辰 壬子", 输出)
        self.assertIn("起运：顺行，5岁4月20日", 输出)
        self.assertIn("大运：丁卯 戊辰 己巳 庚午 辛未 壬申", 输出)

    # 《韦千里命学讲义》卷1〈起例问答〉女命例一，甲子正月十五子时，四岁一百九十日交首运。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000368-10155_韋千里命學講義.pdf?page=36
    def test_韦氏甲子年女运(self):
        输出 = 运行("四柱八字.py", "1924 02 19 00\n女\n3\n\n")
        self.assertIn("四柱：甲子 丙寅 戊辰 壬子", 输出)
        self.assertIn("起运：逆行，4岁6月10日", 输出)
        self.assertIn("大运：乙丑 甲子 癸亥 壬戌 辛酉 庚申", 输出)

    # 《千里命稿》第1集蔣委員長，原盘午时，国史馆所载公历生日、韦本所排四柱与大运。 https://commons.wikimedia.org/wiki/File:NLC416-01jh000372-10197_千里命稿.pdf?page=4 https://tcmb.culture.tw/zh-tw/detail?id=002-060400-00026-001&indexCode=drnh
    def test_千里命稿蒋中正(self):
        输出 = 运行("四柱八字.py", "1887 10 31 12\n男\n3\n\n")
        self.assertIn("四柱：丁亥 庚戌 己巳 庚午", 输出)
        self.assertIn("大运：己酉 戊申 丁未 丙午 乙巳 甲辰 癸卯", 输出)

    # 《命谱》卷4王守仁，成化八年九月三十日亥时，生辰见《三命通会》，年月日时取公历回推。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=406
    def test_命谱王守仁(self):
        输出 = 运行("四柱八字.py", "1472 11 09 22\n男\n2\n\n")
        self.assertIn("四柱：壬辰 辛亥 癸亥 癸亥", 输出)
        self.assertIn("大运：壬子 癸丑 甲寅 乙卯 丙辰 丁巳 戊午 己未", 输出)

    # 《命谱》卷4杨继盛，正德十一年五月十七日辰时，生辰见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=422
    def test_命谱杨继盛(self):
        输出 = 运行("四柱八字.py", "1516 06 26 08\n男\n2\n\n")
        self.assertIn("四柱：丙子 甲午 丁酉 甲辰", 输出)
        self.assertIn("大运：乙未 丙申 丁酉 戊戌 己亥 庚子 辛丑 壬寅", 输出)

    # 《命谱》卷4戚继光，嘉靖七年闰十月初一亥时，生辰见年谱、《三命通会》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=430 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=431
    def test_命谱戚继光(self):
        输出 = 运行("四柱八字.py", "1528 11 22 22\n男\n2\n\n")
        self.assertIn("四柱：戊子 癸亥 己巳 乙亥", 输出)
        self.assertIn("大运：甲子 乙丑 丙寅 丁卯 戊辰 己巳 庚午 辛未", 输出)

    # 《命谱》卷5洪承畴，万历二十一年九月二十二日戌时，生辰见《三命通会》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=477
    def test_命谱洪承畴(self):
        输出 = 运行("四柱八字.py", "1593 10 16 20\n男\n2\n\n")
        self.assertIn("四柱：癸巳 壬戌 癸酉 壬戌", 输出)
        self.assertIn("大运：辛酉 庚申 己未 戊午 丁巳 丙辰 乙卯 甲寅", 输出)

    # 《命谱》卷5卢象升，万历二十八年三月初四，年谱载人定，原盘亥时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=484
    def test_命谱卢象升(self):
        输出 = 运行("四柱八字.py", "1600 04 16 22\n男\n2\n\n")
        self.assertIn("四柱：庚子 庚辰 丁未 辛亥", 输出)
        self.assertIn("大运：辛巳 壬午 癸未 甲申 乙酉 丙戌 丁亥 戊子", 输出)

    # 《命谱》卷5黄宗羲，万历三十八年八月初八日戌时，生辰见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=489 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=490
    def test_命谱黄宗羲(self):
        输出 = 运行("四柱八字.py", "1610 09 24 20\n男\n2\n\n")
        self.assertIn("四柱：庚戌 乙酉 庚辰 丙戌", 输出)
        self.assertIn("大运：丙戌 丁亥 戊子 己丑 庚寅 辛卯 壬辰 癸巳", 输出)

    # 《命谱》卷5崇祯，万历三十八年十二月二十四日卯时，生辰见《三命通会》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=500
    def test_命谱崇祯(self):
        输出 = 运行("四柱八字.py", "1611 02 06 06\n男\n2\n\n")
        self.assertIn("四柱：辛亥 庚寅 乙未 己卯", 输出)
        self.assertIn("大运：己丑 戊子 丁亥 丙戌 乙酉 甲申 癸未 壬午", 输出)

    # 《命谱》卷5朱用纯记天启七年四月十五日生，卷后明言原资料未详时辰，所排戊子来自作者推测。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=506

    # 《命谱》卷5张玉书，崇祯十五年六月二十六日辰时，生辰见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=511 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=512
    def test_命谱张玉书(self):
        输出 = 运行("四柱八字.py", "1642 07 22 08\n男\n2\n\n")
        self.assertIn("四柱：壬午 丁未 甲子 戊辰", 输出)
        self.assertIn("大运：戊申 己酉 庚戌 辛亥 壬子 癸丑 甲寅 乙卯", 输出)

    # 《命谱》卷6康熙，顺治十一年三月十八日巳时，生卒见《皇室四谱》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=520 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=521
    def test_命谱康熙(self):
        输出 = 运行("四柱八字.py", "1654 05 04 10\n男\n2\n\n")
        self.assertIn("四柱：甲午 戊辰 戊申 丁巳", 输出)
        self.assertIn("大运：己巳 庚午 辛未 壬申 癸酉 甲戌 乙亥 丙子", 输出)

    # 《命谱》卷6乾隆，康熙五十年八月十三日子时，生卒见《皇室四谱》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=546 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=547
    def test_命谱乾隆(self):
        输出 = 运行("四柱八字.py", "1711 09 25 00\n男\n2\n\n")
        self.assertIn("四柱：辛卯 丁酉 庚午 丙子", 输出)
        self.assertIn("大运：丙申 乙未 甲午 癸巳 壬辰 辛卯 庚寅 己丑", 输出)

    # 《命谱》卷6沈孝子，康熙六十一年三月二十一日未时，生卒见《碑传集》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=563
    def test_命谱沈孝子(self):
        输出 = 运行("四柱八字.py", "1722 05 06 14\n男\n2\n\n")
        self.assertIn("四柱：壬寅 乙巳 丙午 乙未", 输出)
        self.assertIn("大运：丙午 丁未 戊申 己酉 庚戌 辛亥 壬子 癸丑", 输出)

    # 《命谱》卷6纪昀，雍正二年六月十五日午时，生卒见《碑传集》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=567 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=568
    def test_命谱纪昀(self):
        输出 = 运行("四柱八字.py", "1724 08 03 12\n男\n2\n\n")
        self.assertIn("四柱：甲辰 辛未 丙戌 甲午", 输出)
        self.assertIn("大运：壬申 癸酉 甲戌 乙亥 丙子 丁丑 戊寅 己卯", 输出)

    # 《命谱》卷6毕沅，雍正八年八月十八日未时，生卒见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=580
    def test_命谱毕沅(self):
        输出 = 运行("四柱八字.py", "1730 09 29 14\n男\n2\n\n")
        self.assertIn("四柱：庚戌 乙酉 甲寅 辛未", 输出)
        self.assertIn("大运：丙戌 丁亥 戊子 己丑 庚寅 辛卯 壬辰 癸巳", 输出)

    # 《命谱》卷6汪辉祖，雍正八年十二月十四日寅时，生卒见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=589 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=590
    def test_命谱汪辉祖(self):
        输出 = 运行("四柱八字.py", "1731 01 21 04\n男\n2\n\n")
        self.assertIn("四柱：庚戌 己丑 戊申 甲寅", 输出)
        self.assertIn("大运：庚寅 辛卯 壬辰 癸巳 甲午 乙未 丙申 丁酉", 输出)

    # 《命谱》卷6罗聘，雍正十一年正月初七日子时，生卒见《碑传补》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=601 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=602
    def test_命谱罗聘(self):
        输出 = 运行("四柱八字.py", "1733 02 20 00\n男\n2\n\n")
        self.assertIn("四柱：癸丑 甲寅 己丑 甲子", 输出)
        self.assertIn("大运：癸丑 壬子 辛亥 庚戌 己酉 戊申 丁未 丙午", 输出)

    # 《命谱》卷7洪亮吉，乾隆十一年九月初三日子时，生卒见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=606
    def test_命谱洪亮吉(self):
        输出 = 运行("四柱八字.py", "1746 10 17 00\n男\n2\n\n")
        self.assertIn("四柱：丙寅 戊戌 丙申 戊子", 输出)
        self.assertIn("大运：己亥 庚子 辛丑 壬寅 癸卯 甲辰 乙巳 丙午", 输出)

    # 《命谱》卷7黄景仁，乾隆十四年正月初四日午时，生卒见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=613 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=614
    def test_命谱黄景仁(self):
        输出 = 运行("四柱八字.py", "1749 02 20 12\n男\n2\n\n")
        self.assertIn("四柱：己巳 丙寅 癸丑 戊午", 输出)
        self.assertIn("大运：乙丑 甲子 癸亥 壬戌 辛酉 庚申 己未 戊午", 输出)

    # 《命谱》卷7阮元，《阮氏宗谱》载乾隆二十九年正月二十日子时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=620
    def test_命谱阮元(self):
        输出 = 运行("四柱八字.py", "1764 02 21 00\n男\n2\n\n")
        self.assertIn("四柱：甲申 丙寅 壬申 庚子", 输出)
        self.assertIn("大运：丁卯 戊辰 己巳 庚午 辛未 壬申 癸酉 甲戌", 输出)

    # 《命谱》卷7林则徐，乾隆五十年七月二十六日子时，生卒见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=631 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=632
    def test_命谱林则徐(self):
        输出 = 运行("四柱八字.py", "1785 08 30 00\n男\n2\n\n")
        self.assertIn("四柱：乙巳 甲申 癸酉 壬子", 输出)
        self.assertIn("大运：癸未 壬午 辛巳 庚辰 己卯 戊寅 丁丑 丙子", 输出)

    # 《命谱》卷7曾国藩，嘉庆十六年十月十一日亥时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=650
    def test_命谱曾国藩(self):
        输出 = 运行("四柱八字.py", "1811 11 26 22\n男\n2\n\n")
        self.assertIn("四柱：辛未 己亥 丙辰 己亥", 输出)
        self.assertIn("大运：戊戌 丁酉 丙申 乙未 甲午 癸巳 壬辰 辛卯", 输出)

    # 《命谱》卷7胡林翼，嘉庆十七年六月初六日酉时，生卒见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=663 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=664
    def test_命谱胡林翼(self):
        输出 = 运行("四柱八字.py", "1812 07 14 18\n男\n2\n\n")
        self.assertIn("四柱：壬申 丁未 丁未 己酉", 输出)
        self.assertIn("大运：戊申 己酉 庚戌 辛亥 壬子 癸丑 甲寅 乙卯", 输出)

    # 《命谱》卷7左宗棠，嘉庆十七年十月初七寅时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=671
    def test_命谱左宗棠(self):
        输出 = 运行("四柱八字.py", "1812 11 10 04\n男\n2\n\n")
        self.assertIn("四柱：壬申 辛亥 丙午 庚寅", 输出)
        self.assertIn("大运：壬子 癸丑 甲寅 乙卯 丙辰 丁巳 戊午 己未", 输出)

    # 《命谱》卷7彭玉麟，嘉庆二十一年十二月十四日丑时，生卒见《续碑传集》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=681 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=682
    def test_命谱彭玉麟(self):
        输出 = 运行("四柱八字.py", "1817 01 30 02\n男\n2\n\n")
        self.assertIn("四柱：丙子 辛丑 戊子 癸丑", 输出)
        self.assertIn("大运：壬寅 癸卯 甲辰 乙巳 丙午 丁未 戊申 己酉", 输出)

    # 《命谱》卷8马新贻，道光元年十月初九日辰时，生卒见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=691 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=692
    def test_命谱马新贻(self):
        输出 = 运行("四柱八字.py", "1821 11 03 08\n男\n2\n\n")
        self.assertIn("四柱：辛巳 戊戌 丙戌 壬辰", 输出)
        self.assertIn("大运：丁酉 丙申 乙未 甲午 癸巳 壬辰 辛卯 庚寅", 输出)

    # 《命谱》卷8李鸿章，道光三年正月初五卯时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=696
    def test_命谱李鸿章(self):
        输出 = 运行("四柱八字.py", "1823 02 15 06\n男\n2\n\n")
        self.assertIn("四柱：癸未 甲寅 乙亥 己卯", 输出)
        self.assertIn("大运：癸丑 壬子 辛亥 庚戌 己酉 戊申 丁未 丙午", 输出)

    # 《命谱》卷8周烈女，道光十年十一月十二日寅时，生卒见《碑传补》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=703
    def test_命谱周烈女(self):
        输出 = 运行("四柱八字.py", "1830 12 26 04\n女\n2\n\n")
        self.assertIn("四柱：庚寅 戊子 丙寅 庚寅", 输出)
        self.assertIn("大运：丁亥 丙戌 乙酉 甲申 癸未 壬午 辛巳 庚辰", 输出)

    # 《命谱》卷8丁丙，道光十二年七月二十日卯时，生卒见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=708 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=709
    def test_命谱丁丙(self):
        输出 = 运行("四柱八字.py", "1832 08 15 06\n男\n2\n\n")
        self.assertIn("四柱：壬辰 戊申 甲子 丁卯", 输出)
        self.assertIn("大运：己酉 庚戌 辛亥 壬子 癸丑 甲寅 乙卯 丙辰", 输出)

    # 《命谱》卷8张之洞，道光十七年八月初三午时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=715
    def test_命谱张之洞(self):
        输出 = 运行("四柱八字.py", "1837 09 02 12\n男\n2\n\n")
        self.assertIn("四柱：丁酉 戊申 戊申 戊午", 输出)
        self.assertIn("大运：丁未 丙午 乙巳 甲辰 癸卯 壬寅 辛丑 庚子", 输出)

    # 《命谱》卷8武训，道光十八年九月初八日辰时，见澄源僧述。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=729
    def test_命谱武训(self):
        输出 = 运行("四柱八字.py", "1838 10 25 08\n男\n2\n\n")
        self.assertIn("四柱：戊戌 壬戌 丙午 壬辰", 输出)
        self.assertIn("大运：癸亥 甲子 乙丑 丙寅 丁卯 戊辰 己巳 庚午", 输出)

    # 《命谱》卷8康有为，咸丰八年二月初五日未时，见《南海先生传》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=733
    def test_命谱康有为(self):
        输出 = 运行("四柱八字.py", "1858 03 19 14\n男\n2\n\n")
        self.assertIn("四柱：戊午 乙卯 辛亥 乙未", 输出)
        self.assertIn("大运：丙辰 丁巳 戊午 己未 庚申 辛酉 壬戌 癸亥", 输出)

    # 《命谱》卷8端方，咸丰十一年三月十一日申时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=750
    def test_命谱端方(self):
        输出 = 运行("四柱八字.py", "1861 04 20 16\n男\n2\n\n")
        self.assertIn("四柱：辛酉 壬辰 己亥 壬申", 输出)
        self.assertIn("大运：辛卯 庚寅 己丑 戊子 丁亥 丙戌 乙酉 甲申", 输出)
