import unittest
from tests import 运行


class 古籍命例(unittest.TestCase):
    # 《三命通会》卷2〈论大运〉腊月巳至立春申共五日三时，折一岁九月；1925年输入取同节差至日计。 https://commons.wikimedia.org/wiki/File:NLC416-13jh000156-94145_三命通會.pdf?page=114
    def test_三命通会五日三时(self):
        输出 = 运行("四柱八字.py", "1925 01 30 09 36\n男\n1\n\n")
        self.assertIn("起运：顺行，1岁9月0日", 输出)

    # 明万历戊寅本《三命通会》卷2〈论大运〉，离立春三日足一岁，增减一时折十日，公历取同节差。 https://commons.wikimedia.org/wiki/File:NCL-06589_1_三命通會.pdf?page=151
    def test_三命通会大运零借(self):
        for 日时, 起运 in (
            ("2025 01 31 22", "1岁0月0日"),
            ("2025 01 31 20", "1岁0月10日"),
            ("2025 02 01 00", "0岁11月20日"),
        ):
            with self.subTest(日时=日时):
                输出 = 运行("四柱八字.py", f"{日时}\n男\n2\n\n")
                self.assertIn(f"起运：顺行，{起运}\n", 输出)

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

    # 《评注渊海子平》卷1〈论起大运法〉甲子正月初十生女，自初一立春逆数九日，三岁起乙丑；公历取同日序、节差。 https://commons.wikimedia.org/wiki/File:NLC416-15jh007754-99036_淵海子平_子平真詮.pdf?page=51
    def test_渊海子平甲子年女运(self):
        输出 = 运行("四柱八字.py", "1924 02 14 10\n女\n2\n\n")
        self.assertIn("四柱：甲子 丙寅 ", 输出)
        self.assertIn("起运：逆行，3岁0月0日\n", 输出)
        self.assertIn("大运：乙丑 ", 输出)

    # 文渊阁本《名义考》卷2〈夜子时〉载有子初即属来日之法；沿用袁氏夜子例之日时演算。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0856冊.djvu?page=319 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=87
    def test_名义考子初换日(self):
        输出 = 运行("四柱八字.py", "1914 02 04 23 35\n2\n\n")
        self.assertIn("四柱：甲寅 丙寅 壬戌 庚子", 输出)

    # 《新命理探原》〈推月法〉光绪三十二年正月十二子时例作丙午庚寅，按定气及北京时间立春在公历1906-02-05丑初，该日子时尚未交节。 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=73 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=74

    # 《新命理探原》〈推月法〉例二，光绪三十二年腊月廿三辰时已交立春，按次年丁未、壬寅起柱。 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=74
    def test_袁氏丙午腊月交立春(self):
        输出 = 运行("四柱八字.py", "1907 02 05 08\n\n")
        self.assertIn("四柱：丁未 壬寅 ", 输出)

    # 《新命理探原》〈推月法〉例三、四，光绪三十四年正月初四巳、未时分在立春前后，年、月柱依次为丁未癸丑与戊申甲寅。 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=74 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=75
    def test_袁氏戊申正月立春前后(self):
        节前 = 运行("四柱八字.py", "1908 02 05 10\n\n")
        节后 = 运行("四柱八字.py", "1908 02 05 14\n\n")
        self.assertIn("四柱：丁未 癸丑 ", 节前)
        self.assertIn("四柱：戊申 甲寅 ", 节后)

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

    # 《新命理探原》〈起小运法附夜子时说〉例四，民国3年正月初十夜子时坤造，以当日夜子时交立春，逆数节差为零。 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=90
    def test_袁氏交立春后夜子坤造(self):
        输出 = 运行("四柱八字.py", "1914 02 04 23 35\n1\n女\n2\n\n")
        self.assertIn("四柱：甲寅 丙寅 辛酉 庚子", 输出)
        self.assertIn("起运：逆行，0岁0月0日", 输出)
        self.assertIn("大运：乙丑 甲子 癸亥 壬戌 辛酉 庚申 己未 戊午", 输出)

    # 《新命理探原》〈推命宫法〉民国13年三月十六、十七两例，历日对应公历4月19、20日，日柱为戊辰、己巳；原书作戊戌、己亥，后篇仍重录戊戌。 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=108 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=109 https://commons.wikimedia.org/wiki/File:NCL-000002203_新命理探原.pdf?page=114

    # 《命理探源》卷上丙午正月初九午时男命，折十岁欠三十日；历日对应道光二十六年。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011647-5318_命理探源.pdf?page=60 https://commons.wikimedia.org/wiki/File:NLC416-07jh011647-5318_命理探源.pdf?page=61
    def test_袁氏道光丙午立春后乾造(self):
        输出 = 运行("四柱八字.py", "1846 02 04 12\n男\n2\n\n")
        self.assertIn("四柱：丙午 庚寅 乙丑 壬午\n", 输出)
        self.assertIn("起运：顺行，9岁11月0日\n", 输出)
        self.assertIn("大运：辛卯 壬辰 癸巳 甲午 乙未 丙申 丁酉 戊戌\n", 输出)

    # 《命理探源》卷上丙午腊月十九戌时女命，已交立春用丁未年，折十岁欠四十日。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011647-5318_命理探源.pdf?page=61 https://commons.wikimedia.org/wiki/File:NLC416-07jh011647-5318_命理探源.pdf?page=62
    def test_袁氏道光丙午腊月立春后坤造(self):
        输出 = 运行("四柱八字.py", "1847 02 04 20\n女\n2\n\n")
        self.assertIn("四柱：丁未 壬寅 庚午 丙戌\n", 输出)
        self.assertIn("起运：顺行，9岁10月20日\n", 输出)
        self.assertIn("大运：癸卯 甲辰 乙巳 丙午 丁未 戊申 己酉 庚戌\n", 输出)

    # 《命理探源》卷上丁卯正月初一子时男命，逆数至立春五时，折一岁欠三百一十日；公历取符合原例的1867年。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011647-5318_命理探源.pdf?page=62
    def test_袁氏丁卯正月阴男(self):
        输出 = 运行("四柱八字.py", "1867 02 05 00\n男\n2\n\n")
        self.assertIn("四柱：丁卯 壬寅 丙辰 戊子\n", 输出)
        self.assertIn("起运：逆行，0岁1月20日\n", 输出)
        self.assertIn("大运：辛丑 庚子 己亥 戊戌 丁酉 丙申 乙未 甲午\n", 输出)

    # 《命理探源》卷上道光二十六年腊月十九申时坤造。前月十九为小寒，十一月为小月，两日实际相距二十九日，书作三十日。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011647-5318_命理探源.pdf?page=62 https://commons.wikimedia.org/wiki/File:NLC416-07jh011647-5318_命理探源.pdf?page=63 https://commons.wikimedia.org/wiki/File:NLC416-07jh011647-5318_命理探源.pdf?page=77
    def test_袁氏道光丙午腊月立春前坤造(self):
        输出 = 运行("四柱八字.py", "1847 02 04 16\n女\n2\n\n")
        self.assertIn("四柱：丙午 辛丑 庚午 甲申\n", 输出)
        self.assertIn("大运：庚子 己亥 戊戌 丁酉 丙申 乙未 甲午 癸巳\n", 输出)

    # 《命理探源》卷上同治三年六月十五寅时乾造，起运七岁欠六十日。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011647-5318_命理探源.pdf?page=72
    def test_袁氏同治三年乾造(self):
        输出 = 运行("四柱八字.py", "1864 07 18 04\n男\n2\n\n")
        self.assertIn("四柱：甲子 辛未 甲申 丙寅\n", 输出)
        self.assertIn("起运：顺行，6岁10月0日\n", 输出)
        self.assertIn("大运：壬申 癸酉 甲戌 乙亥 丙子 丁丑 戊寅 己卯\n", 输出)

    # 《命理探源》卷上光绪五年三月十二戌时坤造，起运一岁欠一百六十日。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011647-5318_命理探源.pdf?page=74
    def test_袁氏光绪五年坤造(self):
        输出 = 运行("四柱八字.py", "1879 04 03 20\n女\n2\n\n")
        self.assertIn("四柱：己卯 丁卯 丙辰 戊戌\n", 输出)
        self.assertIn("起运：顺行，0岁6月20日\n", 输出)
        self.assertIn("大运：戊辰 己巳 庚午 辛未 壬申 癸酉 甲戌 乙亥\n", 输出)

    # 《命理探源》卷上宣统三年四月廿九酉时坤造，起运三岁多一百七十日。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011647-5318_命理探源.pdf?page=75
    def test_袁氏宣统三年坤造(self):
        输出 = 运行("四柱八字.py", "1911 05 27 18\n女\n2\n\n")
        self.assertIn("四柱：辛亥 癸巳 丁酉 己酉\n", 输出)
        self.assertIn("起运：顺行，3岁5月20日\n", 输出)
        self.assertIn("大运：甲午 乙未 丙申 丁酉 戊戌 己亥 庚子 辛丑\n", 输出)

    # 《子平命术要诀》〈推年法〉的丙申年两例将前、后一年写成乙丑、丁卯，当为乙未、丁酉。 https://commons.wikimedia.org/wiki/File:NLC416-13jh000981-42624_子平命術要訣.pdf?page=16

    # 《子平命术要诀》〈推大运法〉式1，丙申十月十八日申时男命，1896年与所载朔日、节差相合，折四岁九月。 https://commons.wikimedia.org/wiki/File:NLC416-13jh000981-42624_子平命術要訣.pdf?page=18
    def test_邹氏丙申年男运(self):
        输出 = 运行("四柱八字.py", "1896 11 22 16\n男\n2\n\n")
        self.assertIn("四柱：丙申 己亥 己卯 壬申\n", 输出)
        self.assertIn("起运：顺行，4岁9月0日\n", 输出)
        self.assertIn("大运：庚子 辛丑 壬寅 癸卯 甲辰 乙巳 丙午 丁未\n", 输出)

    # 《子平命术要诀》〈推大运法〉式2，同一日时改女，原书折五岁五十日。 https://commons.wikimedia.org/wiki/File:NLC416-13jh000981-42624_子平命術要訣.pdf?page=18 https://commons.wikimedia.org/wiki/File:NLC416-13jh000981-42624_子平命術要訣.pdf?page=19
    def test_邹氏丙申年女运(self):
        输出 = 运行("四柱八字.py", "1896 11 22 16\n女\n2\n\n")
        self.assertIn("四柱：丙申 己亥 己卯 壬申\n", 输出)
        self.assertIn("起运：逆行，5岁1月20日\n", 输出)
        self.assertIn("大运：戊戌 丁酉 丙申 乙未 甲午 癸巳 壬辰 辛卯\n", 输出)

    # 《子平命术要诀》〈八字生尅格式〉以上一例四柱列十神及藏干。 https://commons.wikimedia.org/wiki/File:NLC416-13jh000981-42624_子平命術要訣.pdf?page=19
    def test_邹氏丙申例十神藏干(self):
        输出 = 运行("四柱八字.py", "1896 11 22 16\n\n")
        self.assertIn("年柱：丙申 正印，藏干：庚伤官 壬正财 戊劫财\n", 输出)
        self.assertIn("月柱：己亥 比肩，藏干：壬正财 甲正官\n", 输出)
        self.assertIn("日柱：己卯 日主，藏干：乙七杀\n", 输出)
        self.assertIn("时柱：壬申 正财，藏干：庚伤官 壬正财 戊劫财\n", 输出)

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

    # 《滴天髓阐微》卷2〈官杀〉任铁樵自载乾隆三十八年四月十八辰时及四柱、大运，袁序作廿八年，与年柱及正文不合。 https://commons.wikimedia.org/wiki/File:SSID-11335994_滴天髓闡微.pdf?page=210 https://commons.wikimedia.org/wiki/File:SSID-11335994_滴天髓闡微.pdf?page=5
    def test_滴天髓任铁樵自造(self):
        输出 = 运行("四柱八字.py", "1773 06 07 08\n男\n3\n\n")
        self.assertIn("四柱：癸巳 戊午 丙午 壬辰\n", 输出)
        self.assertIn("大运：丁巳 丙辰 乙卯 甲寅 癸丑 壬子 辛亥 庚戌\n", 输出)

    # 《命谱》卷1孔子，载周灵王二十一年夏历八月廿八日申时及四柱，公历日期早于脚本可输入的年份。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=76

    # 《命谱》卷1光武帝，《后汉书》仅载甲子夜，袁氏取寅时，并列子时异盘。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=89 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=90

    # 《命谱》卷1张道陵，引《天师世家》只载建武十年正月十五夜，排盘另取子时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=98 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=99

    # 《命谱》卷1关羽，生时由碑记所述生平推为申时，所载延熹三年六月廿四按朔闰表为丙辰日，原盘作戊午日。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=106

    # 《命谱》卷1诸葛亮，以《名人生日表》与年谱、墓志互补年月日，巳时由生平推得。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=116 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=117

    # 《命谱》卷1石崇，两书所载纪年互异，袁氏取年谱的己巳年，并据《三命通会》月日时所载重排。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=133 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=134 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=136 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=137
    # def test_命谱石崇(self):
    #     输出 = 运行("四柱八字.py", "0249 08 04 08\n男\n3\n\n")
    #     self.assertIn("四柱：己巳 辛未 甲午 戊辰\n", 输出)
    #     self.assertIn("大运：庚午 己巳 戊辰 丁卯 丙寅 乙丑 甲子 癸亥\n", 输出)

    # 《命谱》卷1陶弘景，《茅山志》记生于夏至之日未晓，丑时是袁氏据昼夜长短所推。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=142

    # 《命谱》卷1张巡，景龙三年由卒年与年龄倒推，卯时据生平拟定。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=150
    # def test_命谱张巡(self):
    #     输出 = 运行("四柱八字.py", "0709 07 03 06\n男\n3\n\n")
    #     self.assertIn("四柱：己酉 庚午 癸酉 乙卯\n", 输出)
    #     self.assertIn("大运：己巳 戊辰 丁卯 丙寅 乙丑 甲子 癸亥 壬戌\n", 输出)

    # 《命谱》卷2吕岩，《吕祖汇集》记贞元十四年四月十四日巳时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=166 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=167
    def test_命谱吕岩(self):
        输出 = 运行("四柱八字.py", "0798 05 08 10\n男\n3\n\n")
        self.assertIn("四柱：戊寅 丁巳 甲子 己巳\n", 输出)
        self.assertIn("大运：戊午 己未 庚申 辛酉 壬戌 癸亥 甲子 乙丑\n", 输出)

    # 《命谱》卷2范仲淹，端拱二年八月初二丑时，袁氏另注历代名人年谱所记干支有误。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=182 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=185
    def test_命谱范仲淹(self):
        输出 = 运行("四柱八字.py", "0989 09 09 02\n男\n3\n\n")
        self.assertIn("四柱：己丑 癸酉 庚戌 丁丑\n", 输出)
        self.assertIn("大运：壬申 辛未 庚午 己巳 戊辰 丁卯 丙寅 乙丑\n", 输出)

    # 《命谱》卷2欧阳修，景德四年六月廿一日寅时，生辰见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=194 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=195
    def test_命谱欧阳修(self):
        输出 = 运行("四柱八字.py", "1007 08 12 04\n男\n3\n\n")
        self.assertIn("四柱：丁未 戊申 乙卯 戊寅\n", 输出)
        self.assertIn("大运：丁未 丙午 乙巳 甲辰 癸卯 壬寅 辛丑 庚子\n", 输出)

    # 《命谱》卷2邵雍，大中祥符四年十二月廿五日戌时，生辰见《击壤集》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=203 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=204
    def test_命谱邵雍(self):
        输出 = 运行("四柱八字.py", "1012 01 27 20\n男\n3\n\n")
        self.assertIn("四柱：辛亥 辛丑 甲子 甲戌\n", 输出)
        self.assertIn("大运：庚子 己亥 戊戌 丁酉 丙申 乙未 甲午 癸巳\n", 输出)

    # 《命谱》卷2王安石，天禧五年十一月十二日辰时，生辰见历代名人年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=219 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=220
    def test_命谱王安石(self):
        输出 = 运行("四柱八字.py", "1021 12 24 08\n男\n3\n\n")
        self.assertIn("四柱：辛酉 庚子 癸未 丙辰\n", 输出)
        self.assertIn("大运：己亥 戊戌 丁酉 丙申 乙未 甲午 癸巳 壬辰\n", 输出)

    # 《命谱》卷2释了元，袁氏据《高僧生卒表》改《三命通会》的年柱，再据原书日时干支求年月日时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=233 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=234 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=236
    # def test_命谱释了元(self):
    #     输出 = 运行("四柱八字.py", "1032 07 05 02\n男\n3\n\n")
    #     self.assertIn("四柱：壬申 丙午 己丑 乙丑\n", 输出)
    #     self.assertIn("大运：丁未 戊申 己酉 庚戌 辛亥 壬子 癸丑 甲寅\n", 输出)

    # 《命谱》卷2苏轼，景祐三年十二月十九日卯时，生辰与四柱见《东坡先生年谱》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=240
    def test_命谱苏轼(self):
        输出 = 运行("四柱八字.py", "1037 01 14 06\n男\n3\n\n")
        self.assertIn("四柱：丙子 辛丑 癸亥 乙卯\n", 输出)
        self.assertIn("大运：壬寅 癸卯 甲辰 乙巳 丙午 丁未 戊申 己酉\n", 输出)

    # 《命谱》卷2黄庭坚，庆历五年六月十二日辰时，生辰见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=264
    def test_命谱黄庭坚(self):
        输出 = 运行("四柱八字.py", "1045 08 03 08\n男\n3\n\n")
        self.assertIn("四柱：乙酉 癸未 丙寅 壬辰\n", 输出)
        self.assertIn("大运：壬午 辛巳 庚辰 己卯 戊寅 丁丑 丙子 乙亥\n", 输出)

    # 《命谱》卷3张邦昌，元丰四年七月十六日亥时，生辰据《三命通会》及名人生卒录。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=275 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=276
    def test_命谱张邦昌(self):
        输出 = 运行("四柱八字.py", "1081 08 29 22\n男\n3\n\n")
        self.assertIn("四柱：辛酉 丙申 辛丑 己亥\n", 输出)
        self.assertIn("大运：乙未 甲午 癸巳 壬辰 辛卯 庚寅 己丑 戊子\n", 输出)

    # 《命谱》卷3秦桧，元祐五年十二月廿五日午时，命例见《三命通会》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=285
    def test_命谱秦桧(self):
        输出 = 运行("四柱八字.py", "1091 01 23 12\n男\n3\n\n")
        self.assertIn("四柱：庚午 己丑 乙卯 壬午\n", 输出)
        self.assertIn("大运：庚寅 辛卯 壬辰 癸巳 甲午 乙未 丙申 丁酉\n", 输出)

    # 《命谱》卷3岳飞，崇宁二年二月十五日巳时，生辰见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=300
    def test_命谱岳飞(self):
        输出 = 运行("四柱八字.py", "1103 03 31 10\n男\n3\n\n")
        self.assertIn("四柱：癸未 乙卯 甲子 己巳\n", 输出)
        self.assertIn("大运：甲寅 癸丑 壬子 辛亥 庚戌 己酉 戊申 丁未\n", 输出)

    # 《命谱》卷3朱熹，建炎四年九月十五日午时，生辰见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=312 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=313
    def test_命谱朱熹(self):
        输出 = 运行("四柱八字.py", "1130 10 25 12\n男\n3\n\n")
        self.assertIn("四柱：庚戌 丙戌 甲寅 庚午\n", 输出)
        self.assertIn("大运：丁亥 戊子 己丑 庚寅 辛卯 壬辰 癸巳 甲午\n", 输出)

    # 《命谱》卷3真德秀，淳熙五年九月十五日卯时，生辰见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=326
    def test_命谱真德秀(self):
        输出 = 运行("四柱八字.py", "1178 11 03 06\n男\n3\n\n")
        self.assertIn("四柱：戊戌 壬戌 乙亥 己卯\n", 输出)
        self.assertIn("大运：癸亥 甲子 乙丑 丙寅 丁卯 戊辰 己巳 庚午\n", 输出)

    # 《命谱》卷3谢枋得，宝庆二年二月廿四日亥时，生辰见《历代名人生卒录》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=334
    def test_命谱谢枋得(self):
        输出 = 运行("四柱八字.py", "1226 03 30 22\n男\n3\n\n")
        self.assertIn("四柱：丙戌 辛卯 己酉 乙亥\n", 输出)
        self.assertIn("大运：壬辰 癸巳 甲午 乙未 丙申 丁酉 戊戌 己亥\n", 输出)

    # 《命谱》卷3文天祥，端平三年五月初二日子时，生辰见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=342
    def test_命谱文天祥(self):
        输出 = 运行("四柱八字.py", "1236 06 13 00\n男\n3\n\n")
        self.assertIn("四柱：丙申 甲午 丁巳 庚子\n", 输出)
        self.assertIn("大运：乙未 丙申 丁酉 戊戌 己亥 庚子 辛丑 壬寅\n", 输出)

    # 《命谱》卷3陆秀夫，嘉熙二年十月初八日寅时，生辰见年谱。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=354 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=355
    def test_命谱陆秀夫(self):
        输出 = 运行("四柱八字.py", "1238 11 22 04\n男\n3\n\n")
        self.assertIn("四柱：戊戌 癸亥 己酉 丙寅\n", 输出)
        self.assertIn("大运：甲子 乙丑 丙寅 丁卯 戊辰 己巳 庚午 辛未\n", 输出)

    # 《命谱》卷4赵孟頫，宝祐二年九月初十日巳时，生辰见《松雪斋集》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=360
    def test_命谱赵孟頫(self):
        输出 = 运行("四柱八字.py", "1254 10 29 10\n男\n3\n\n")
        self.assertIn("四柱：甲寅 甲戌 己酉 己巳\n", 输出)
        self.assertIn("大运：乙亥 丙子 丁丑 戊寅 己卯 庚辰 辛巳 壬午\n", 输出)

    # 《命谱》卷4刘基，年谱仅记至大四年六月十五，袁氏据生平拟午时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=368
    # def test_命谱刘基(self):
    #     输出 = 运行("四柱八字.py", "1311 07 09 12\n男\n3\n\n")
    #     self.assertIn("四柱：辛亥 乙未 乙卯 壬午\n", 输出)
    #     self.assertIn("大运：甲午 癸巳 壬辰 辛卯 庚寅 己丑 戊子 丁亥\n", 输出)

    # 《命谱》卷4朱元璋，天历元年九月十八日未时，参《明史纪事本末》与《三命通会》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=381 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=382
    def test_命谱朱元璋(self):
        输出 = 运行("四柱八字.py", "1328 10 29 14\n男\n3\n\n")
        self.assertIn("四柱：戊辰 壬戌 丁丑 丁未\n", 输出)
        self.assertIn("大运：癸亥 甲子 乙丑 丙寅 丁卯 戊辰 己巳 庚午\n", 输出)

    # 《命谱》卷4商辂，永乐十二年二月廿五日未时，生辰、四柱见《三命通会》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=399 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=400
    def test_命谱商辂(self):
        输出 = 运行("四柱八字.py", "1414 03 25 14\n男\n3\n\n")
        self.assertIn("四柱：甲午 丁卯 己巳 辛未\n", 输出)
        self.assertIn("大运：戊辰 己巳 庚午 辛未 壬申 癸酉 甲戌", 输出)

    # 《命谱》卷4王守仁，成化八年九月三十日亥时，生辰见《三命通会》，年月日时取公历回推。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=406
    def test_命谱王守仁(self):
        输出 = 运行("四柱八字.py", "1472 11 09 22\n男\n2\n\n")
        self.assertIn("四柱：壬辰 辛亥 癸亥 癸亥", 输出)
        self.assertIn("大运：壬子 癸丑 甲寅 乙卯 丙辰 丁巳 戊午 己未", 输出)

    # 《命谱》卷4严嵩，成化十六年正月廿二日酉时，命例见《三命通会》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=415 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=416
    def test_命谱严嵩(self):
        输出 = 运行("四柱八字.py", "1480 03 12 18\n男\n3\n\n")
        self.assertIn("四柱：庚子 己卯 癸卯 辛酉\n", 输出)
        self.assertIn("大运：庚辰 辛巳 壬午 癸未 甲申 乙酉 丙戌 丁亥", 输出)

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

    # 《命谱》卷5王肯堂，嘉靖二十八年九月十二日申时，生辰据《三命通会》及王氏著作。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=443 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=444
    def test_命谱王肯堂(self):
        输出 = 运行("四柱八字.py", "1549 10 12 16\n男\n3\n\n")
        self.assertIn("四柱：己酉 甲戌 戊寅 庚申\n", 输出)
        self.assertIn("大运：癸酉 壬申 辛未 庚午 己巳 戊辰 丁卯 丙寅", 输出)

    # 《命谱》卷5董其昌，嘉靖三十四年正月十九日辰时，命例见《三命通会》。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=465 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=466
    def test_命谱董其昌(self):
        输出 = 运行("四柱八字.py", "1555 02 20 08\n男\n3\n\n")
        self.assertIn("四柱：乙卯 戊寅 乙卯 庚辰\n", 输出)
        self.assertIn("大运：丁丑 丙子 乙亥 甲戌 癸酉 壬申 辛未 庚午", 输出)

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

    # 《命谱》卷6孝圣宪皇后，《皇室四谱》缺生时，袁氏补推为庚辰时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=540 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=541
    # def test_命谱孝圣宪皇后(self):
    #     输出 = 运行("四柱八字.py", "1693 01 01 08\n女\n3\n\n")
    #     self.assertIn("四柱：壬申 壬子 庚午 庚辰\n", 输出)
    #     self.assertIn("大运：辛亥 庚戌 己酉 戊申 丁未 丙午 乙巳 甲辰", 输出)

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
