import re
import unittest
from itertools import product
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

    # 《翼玄》卷1〈蓍数〉国图PDF第25页，四画都取两少、两多或一多一少，合用策依次为108、84、96；分堆数取等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-06jh007394-1905_翼玄.pdf?page=25
    def test_翼玄四画合策(self):
        for 左堆, 四画, 合策 in (
            ("1\n2\n", "3 3 3 3", 108),
            ("2\n3\n", "1 1 1 1", 84),
            ("3\n1\n", "2 2 2 2", 96),
        ):
            with self.subTest(四画=四画):
                输出 = 运行("太玄筮法.py", f"1\n2\n{左堆 * 4}旦\n")
                self.assertIn(f"方州部家：{四画}", 输出)
                self.assertEqual(sum(map(int, re.findall(r"正策(\d+)", 输出))), 合策)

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

    # 《太玄阐秘》卷首〈太玄拟卦日星节候图〉国图稿本第2册第4～10页，按原表先后核赞位、日序及昼夜。 https://commons.wikimedia.org/wiki/File:NLC892-412000003527-229577_太玄闡秘_第2冊.pdf?page=4
    def test_阐秘拟卦日星节候图(self):
        for 四画, 赞位, 赞名, 日序 in (
            ("1 1 1 1", 1, "初一", 1),
            ("1 1 2 1", 4, "次四", 16),
            ("1 1 2 3", 2, "次二", 24),
            ("1 3 1 1", 9, "上九", 86),
            ("1 3 1 2", 2, "次二", 87),
            ("1 3 2 3", 6, "次六", 107),
            ("2 1 2 1", 1, "初一", 136),
            ("2 1 2 3", 9, "上九", 149),
            ("2 1 3 1", 2, "次二", 150),
            ("2 2 2 2", 5, "次五", 183),
            ("2 3 1 2", 9, "上九", 212),
            ("2 3 1 3", 2, "次二", 213),
            ("2 3 2 3", 7, "次七", 229),
            ("3 1 3 1", 7, "次七", 274),
            ("3 1 3 2", 2, "次二", 276),
            ("3 2 2 2", 6, "次六", 305),
            ("3 2 3 3", 8, "次八", 324),
            ("3 3 1 3", 9, "上九", 338),
            ("3 3 2 1", 2, "次二", 339),
            ("3 3 2 3", 8, "次八", 351),
            ("3 3 3 3", 8, "次八", None),
            ("3 3 3 3", 9, "上九", 365),
        ):
            with self.subTest(四画=四画, 赞位=赞位):
                输出 = 运行("太玄筮法.py", f"3\n{四画}\n{赞位}\n")
                self.assertIn(f"所查：{赞名}（", 输出)
                self.assertIn("日夜，违）" if 日序 is None else f"冬至起第{日序}日昼，从）", 输出)

    # 《太玄阐秘》卷首〈太玄方州部家八十一首图〉及〈一玄都覆三方图〉国图稿本第2册第11～16页，符、杀、疆分别对应范望本𤕠、毅、彊。 https://commons.wikimedia.org/wiki/File:NLC892-412000003527-229577_太玄闡秘_第2冊.pdf?page=11
    def test_阐秘方州部家八十一首图(self):
        首名 = (
            "中周礥闲少戾上干符"
            "羡差童增锐达交耎徯"
            "从进释格夷乐争务事"
            "更断杀装众密亲敛疆"
            "睟盛居法应迎遇灶大"
            "廓文礼逃唐常度永昆"
            "减唫守翕聚积饰疑视"
            "沈内去晦瞢穷割止坚"
            "成阙失剧驯将难勤养"
        ).translate(str.maketrans("符杀疆", "𤕠毅彊"))
        for 首序, (四画, 名) in enumerate(zip(product("123", repeat=4), 首名, strict=True), 1):
            with self.subTest(四画=四画, 首名=名):
                输出 = 运行("太玄筮法.py", f"3\n{' '.join(四画)}\n1\n")
                self.assertIn(f"第{首序}首：{chr(0x1D305 + 首序)} {名}（", 输出)

    # 《太玄阐秘》卷8〈玄数〉国图稿本第10册第3页，一扐后合策不复中分而三数，余策必为3的倍数，无法按所列七、八、九三数起画。 https://commons.wikimedia.org/wiki/File:NLC892-412000003527-228012_太玄闡秘_第10冊.pdf?page=3

    # 《太玄阐秘》卷8〈玄数〉国图稿本第10册第5页，中首配牵牛为星从；冬至筮遇十月之前的首为时逆。两例各只说明一项从违，未载一占全例。 https://commons.wikimedia.org/wiki/File:NLC892-412000003527-228012_太玄闡秘_第10冊.pdf?page=5

    # 《太玄阐秘》卷8〈玄数〉国图稿本第10册第12～13页，应首次二为夜，稿本沿《太玄本旨》记第182日，与同段所说初一与次二合为一日相抵触。 https://commons.wikimedia.org/wiki/File:NLC892-412000003527-228012_太玄闡秘_第10冊.pdf?page=12 https://commons.wikimedia.org/wiki/File:NCL-06418_太玄本旨.pdf?page=197

    # 《太玄阐秘》卷8〈玄数〉国图稿本第10册第13页，周首初一是第十赞、偶，次二是第十一赞、奇；同书卷首日星表列初一为夜、次二为第六日昼。 https://commons.wikimedia.org/wiki/File:NLC892-412000003527-228012_太玄闡秘_第10冊.pdf?page=13 https://commons.wikimedia.org/wiki/File:NLC892-412000003527-229577_太玄闡秘_第2冊.pdf?page=4
    def test_阐秘周首初一与次二(self):
        初一 = 运行("太玄筮法.py", "3\n1 1 1 2\n1\n")
        次二 = 运行("太玄筮法.py", "3\n1 1 1 2\n2\n")
        self.assertIn("所查：初一（第10赞，冬至起第5日夜，违）", 初一)
        self.assertIn("所查：次二（第11赞，冬至起第6日昼，从）", 次二)

    # 《集注太玄》卷8〈玄数〉国图清抄本第4册第17页，举应首第41，次二为第362赞、第181日之夜。 https://commons.wikimedia.org/wiki/File:NLC892-411999009757-115228_集注太玄_第4冊.pdf?page=17
    def test_集注应首次二(self):
        输出 = 运行("太玄筮法.py", "3\n2 2 2 2\n2\n")
        self.assertIn("第41首：𝌮 应（阳家）", 输出)
        self.assertIn("所查：次二（第362赞，冬至起第181日夜，违）", 输出)
