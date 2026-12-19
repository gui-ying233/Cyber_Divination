import unittest
from tests import 运行


class 古籍占例(unittest.TestCase):
    # 明嘉靖覆宋本《太玄经》卷8〈玄数〉范望注，旦筮逢阳家一五七皆从。以中首代阳家。 https://commons.wikimedia.org/wiki/File:NCL-06405_太玄經.pdf?page=184
    def test_阳家旦筮(self):
        输出 = 运行("太玄筮法.py", "3\n1 1 1 1\n旦\n")
        self.assertRegex(输出, r"(?m)^始：初一（[^\n]*昼，从）$")
        self.assertRegex(输出, r"(?m)^中：次五（[^\n]*昼，从）$")
        self.assertRegex(输出, r"(?m)^终：次七（[^\n]*昼，从）$")

    # 明嘉靖覆宋本《太玄经》卷8〈玄数〉范望注，中筮逢阴家，二六赞从、九赞违。以周首代阴家。 https://commons.wikimedia.org/wiki/File:NCL-06405_太玄經.pdf?page=184
    def test_阴家中筮(self):
        输出 = 运行("太玄筮法.py", "3\n1 1 1 2\n夜中\n")
        self.assertRegex(输出, r"(?m)^始：次二（[^\n]*昼，从）$")
        self.assertRegex(输出, r"(?m)^中：次六（[^\n]*昼，从）$")
        self.assertRegex(输出, r"(?m)^终：上九（[^\n]*夜，违）$")

    # 明嘉靖覆宋本《太玄经》卷8〈玄数〉范望注，夕筮逢阳家，三赞从、四八赞违。以中首代阳家。 https://commons.wikimedia.org/wiki/File:NCL-06405_太玄經.pdf?page=184
    def test_阳家夕筮(self):
        输出 = 运行("太玄筮法.py", "3\n1 1 1 1\n夕\n")
        self.assertRegex(输出, r"(?m)^始：次三（[^\n]*昼，从）$")
        self.assertRegex(输出, r"(?m)^中：次四（[^\n]*夜，违）$")
        self.assertRegex(输出, r"(?m)^终：次八（[^\n]*夜，违）$")

    # 明嘉靖覆宋本《太玄经》卷8《玄数》范望注，PDF第185页右举夕筮逢周首，三四八赞一违二从三从。 https://commons.wikimedia.org/wiki/File:NCL-06405_太玄經.pdf?page=185
    def test_周首夕筮(self):
        输出 = 运行("太玄筮法.py", "3\n1 1 1 2\n夕\n")
        self.assertIn("第2首：𝌇 周（阴家）", 输出)
        self.assertRegex(输出, r"(?m)^始：次三（[^\n]*夜，违）$")
        self.assertRegex(输出, r"(?m)^中：次四（[^\n]*昼，从）$")
        self.assertRegex(输出, r"(?m)^终：次八（[^\n]*昼，从）$")

    # 明嘉靖覆宋本《太玄经》卷8《玄数》范望注，PDF第185页右举中筮逢中首，二六九赞一违二违三从。 https://commons.wikimedia.org/wiki/File:NCL-06405_太玄經.pdf?page=185
    def test_中首中筮(self):
        输出 = 运行("太玄筮法.py", "3\n1 1 1 1\n日中\n")
        self.assertIn("第1首：𝌆 中（阳家）", 输出)
        self.assertRegex(输出, r"(?m)^始：次二（[^\n]*夜，违）$")
        self.assertRegex(输出, r"(?m)^中：次六（[^\n]*夜，违）$")
        self.assertRegex(输出, r"(?m)^终：上九（[^\n]*昼，从）$")

    # 明嘉靖覆宋本《太玄经》卷8《玄数》范望注，PDF第185页右举旦筮逢周首，一五七赞皆违。 https://commons.wikimedia.org/wiki/File:NCL-06405_太玄經.pdf?page=185
    def test_周首旦筮(self):
        输出 = 运行("太玄筮法.py", "3\n1 1 1 2\n旦\n")
        self.assertIn("第2首：𝌇 周（阴家）", 输出)
        self.assertRegex(输出, r"(?m)^始：初一（[^\n]*夜，违）$")
        self.assertRegex(输出, r"(?m)^中：次五（[^\n]*夜，违）$")
        self.assertRegex(输出, r"(?m)^终：次七（[^\n]*夜，违）$")

    # 明嘉靖覆宋本《太玄经》卷8《玄数》范望注，PDF第185页左载王莽筮遇干首，以一五七之七决。原揲数未载，由所载首、表唯一反推四画与旦表。 https://commons.wikimedia.org/wiki/File:NCL-06405_太玄經.pdf?page=185
    # def test_王莽筮遇干首(self):
    #     输出 = 运行("太玄筮法.py", "3\n1 1 3 2\n旦\n")
    #     self.assertIn("第8首：𝌍 干（阴家）", 输出)
    #     self.assertRegex(输出, r"(?m)^始：初一（[^\n]*夜，违）$")
    #     self.assertRegex(输出, r"(?m)^中：次五（[^\n]*夜，违）$")
    #     self.assertRegex(输出, r"(?m)^终：次七（[^\n]*夜，违）$")

    # 明嘉靖覆宋本《太玄经》卷8《玄数》范望注PDF第198～199页举应首四十一求初一，为第361赞、冬至起第181日之昼；《嘉祐集》卷7《太玄总例》PDF第64页同举此算例。 https://commons.wikimedia.org/wiki/File:NCL-06405_太玄經.pdf?page=198 https://commons.wikimedia.org/wiki/File:ZHSY000351_嘉祐集十五卷_(宋)蘇洵_撰_宋刻本.pdf?page=64
    def test_应首初一(self):
        输出 = 运行("太玄筮法.py", "3\n2 2 2 2\n1\n")
        self.assertIn("第41首：𝌮 应（阳家）", 输出)
        self.assertIn("所查：初一（第361赞，冬至起第181日昼，从）", 输出)

    # 明嘉靖覆宋本《太玄经》卷8〈玄数〉范望注，推应首未增一为第360赞，冬至起第180日法首之夜。 https://commons.wikimedia.org/wiki/File:NCL-06405_太玄經.pdf?page=198
    def test_法首上九(self):
        输出 = 运行("太玄筮法.py", "3\n2 2 2 1\n9\n")
        self.assertIn("第40首：𝌭 法（阴家）", 输出)
        self.assertIn("所查：上九（第360赞，冬至起第180日夜，违）", 输出)

    # 《翼玄》卷1《蓍数》国图PDF第23页，两少余27、两多余21、一多一少余24。分堆数取能产生原载各组归奇的等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-06jh007394-1905_翼玄.pdf?page=23
    def test_翼玄两揲归奇(self):
        输出 = 运行("太玄筮法.py", "1\n2\n1\n1\n2\n3\n1\n3\n2\n1\n旦\n")
        self.assertIn("归奇3、3，正策27，得9", 输出)
        self.assertIn("归奇6、6，正策21，得7", 输出)
        self.assertIn("归奇3、6，正策24，得8", 输出)
        self.assertIn("归奇6、3，正策24，得8", 输出)

    # 《易学象数论》卷4《太玄蓍法》国图抄本PDF第102页，原举一方三州二部三家为乐首第24，增次二为冬至起第105日。 https://commons.wikimedia.org/wiki/File:NCL-00125_易學象數論.pdf?page=102
    def test_乐首次二(self):
        输出 = 运行("太玄筮法.py", "3\n1 3 2 3\n2\n")
        self.assertIn("第24首：𝌝 乐（阴家）", 输出)
        self.assertIn("所查：次二（第209赞，冬至起第105日昼，从）", 输出)

    # 《易学象数论》卷4〈太玄蓍法〉国图抄本PDF第103页，乐首增一为第208赞，偶数为夜。 https://commons.wikimedia.org/wiki/File:NCL-00125_易學象數論.pdf?page=103
    def test_乐首初一(self):
        输出 = 运行("太玄筮法.py", "3\n1 3 2 3\n1\n")
        self.assertIn("第24首：𝌝 乐（阴家）", 输出)
        self.assertIn("所查：初一（第208赞，冬至起第104日夜，违）", 输出)

    # 《易学象数论》卷4所录王涯法，国图抄本PDF第104页，首揲正策仅30或27，不能得王氏取二所需的29策。 https://commons.wikimedia.org/wiki/File:NCL-00125_易學象數論.pdf?page=104

    # 《易学象数论》卷4所录胡双湖法，国图抄本PDF第104页，余一二三准七八九，但未定以哪一堆取余。 https://commons.wikimedia.org/wiki/File:NCL-00125_易學象數論.pdf?page=104

    # 《易学象数论》卷4所录季彭山法，国图抄本PDF第104～105页，左余一、二、三分别得七、八、九。分堆数取三种左余的等价输入。 https://commons.wikimedia.org/wiki/File:NCL-00125_易學象數論.pdf?page=105
    def test_季彭山左策归奇(self):
        输出 = 运行("太玄筮法.py", "2\n2\n1\n2\n3\n29\n夜中\n")
        self.assertIn("左余1，得7", 输出)
        self.assertIn("左余2，得8", 输出)
        self.assertIn("左余3，得9", 输出)

    # 《太玄本旨》卷8《玄数》国图书影PDF第186～187页，初揲余正策仍为3的倍数，合策不重分而逐三数至十以下只能余九。 https://commons.wikimedia.org/wiki/File:NCL-06418_太玄本旨.pdf?page=187
