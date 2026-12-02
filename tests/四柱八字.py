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

    # 《命谱》卷7曾国藩，嘉庆十六年十月十一日亥时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=650
    def test_命谱曾国藩(self):
        输出 = 运行("四柱八字.py", "1811 11 26 22\n男\n2\n\n")
        self.assertIn("四柱：辛未 己亥 丙辰 己亥", 输出)
        self.assertIn("大运：戊戌 丁酉 丙申 乙未 甲午 癸巳 壬辰 辛卯", 输出)

    # 《命谱》卷7左宗棠，嘉庆十七年十月初七寅时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=671
    def test_命谱左宗棠(self):
        输出 = 运行("四柱八字.py", "1812 11 10 04\n男\n2\n\n")
        self.assertIn("四柱：壬申 辛亥 丙午 庚寅", 输出)
        self.assertIn("大运：壬子 癸丑 甲寅 乙卯 丙辰 丁巳 戊午 己未", 输出)

    # 《命谱》卷8李鸿章，道光三年正月初五卯时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=696
    def test_命谱李鸿章(self):
        输出 = 运行("四柱八字.py", "1823 02 15 06\n男\n2\n\n")
        self.assertIn("四柱：癸未 甲寅 乙亥 己卯", 输出)
        self.assertIn("大运：癸丑 壬子 辛亥 庚戌 己酉 戊申 丁未 丙午", 输出)

    # 《命谱》卷8张之洞，道光十七年八月初三午时。 https://commons.wikimedia.org/wiki/File:NLC416-07jh011618-5225_命譜.pdf?page=715
    def test_命谱张之洞(self):
        输出 = 运行("四柱八字.py", "1837 09 02 12\n男\n2\n\n")
        self.assertIn("四柱：丁酉 戊申 戊申 戊午", 输出)
        self.assertIn("大运：丁未 丙午 乙巳 甲辰 癸卯 壬寅 辛丑 庚子", 输出)
