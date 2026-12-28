import unittest
from tests import 运行


class 古籍局例(unittest.TestCase):
    # 《遁甲演义》卷1〈时家奇门〉阳遁一局，甲辰旬首在中五，天禽为值符，死门为值使，寄坤。公历取同局同时的等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=930
    def test_演义阳一局甲辰寄坤(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2024 01 04 08\n")
        self.assertIn("冬至上元，阳遁1局", 输出)
        self.assertIn("甲辰时，旬首甲辰壬", 输出)
        self.assertIn("值符：天禽2宫，值使：死门2宫", 输出)
        self.assertIn("坤2宫 地盘己 天盘天芮己 天禽壬 死门 值符", 输出)

    # 《遁甲演义》卷1〈八门九星逐时移宫诀〉阳遁一局甲子、乙丑、丙寅三式，公历取同局同时的等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=933
    def test_演义阳一局逐时移宫(self):
        for 时, 符使, 丙奇, 乙奇, 丁奇 in (
            ("00", "天蓬1宫，值使：休门1宫", "艮8宫 地盘丙 天盘天任丙 生门", "离9宫 地盘乙 天盘天英乙", "兑7宫 地盘丁 天盘天柱丁"),
            ("02", "天蓬9宫，值使：休门2宫", "坤2宫 地盘己 天盘天任丙 休门", "坎1宫 地盘戊 天盘天英乙", "震3宫 地盘庚 天盘天柱丁"),
            ("04", "天蓬8宫，值使：休门3宫", "震3宫 地盘庚 天盘天任丙 休门", "坤2宫 地盘己 天盘天英乙", "乾6宫 地盘癸 天盘天柱丁"),
        ):
            with self.subTest(时=时):
                输出 = 运行("奇门遁甲.py", f"1\n1\n2024 01 01 {时}\n")
                self.assertIn("冬至上元，阳遁1局", 输出)
                self.assertIn(f"值符：{符使}", 输出)
                for 位置 in (丙奇, 乙奇, 丁奇):
                    self.assertIn(位置, 输出)

    # 《遁甲演义》卷1阴逆局表的七宫抄作甲寅庚，同卷〈时家奇门〉明确七宫为甲申，卷3又载甲申与庚同仪。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=933

    # 《遁甲演义》卷1阴阳遁歌，按节序检验七十二局；夏至、白露与小暑的抄本异文取《奇门遁甲秘笈大全》卷29所载，并与《演义》卷2小暑例和卷3夏至例互证。公历取三元等价日。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=933 https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301014061-266338_奇門遁甲秘笈大全_三十卷_第8冊.pdf?page=29
    def test_二十四气七十二局(self):
        for 气, 三元用局, 日期 in (
            ("冬至", "阳174", "12-26 12-31 12-22"),
            ("小寒", "阳285", "01-16 01-07 01-11"),
            ("大寒", "阳396", "01-31 01-21 01-26"),
            ("立春", "阳852", "02-15 02-05 02-10"),
            ("雨水", "阳963", "03-01 02-20 02-25"),
            ("惊蛰", "阳174", "03-16 03-06 03-11"),
            ("春分", "阳396", "03-31 03-21 03-26"),
            ("清明", "阳417", "04-15 04-05 04-10"),
            ("谷雨", "阳528", "04-30 04-20 04-25"),
            ("立夏", "阳417", "05-15 05-06 05-10"),
            ("小满", "阳528", "05-30 05-21 05-25"),
            ("芒种", "阳639", "06-14 06-06 06-09"),
            ("夏至", "阴936", "06-29 06-22 06-24"),
            ("小暑", "阴825", "07-14 07-07 07-09"),
            ("大暑", "阴714", "07-29 07-23 07-24"),
            ("立秋", "阴258", "08-13 08-18 08-08"),
            ("处暑", "阴147", "08-28 09-02 08-23"),
            ("白露", "阴936", "09-12 09-17 09-08"),
            ("秋分", "阴714", "09-27 10-02 09-23"),
            ("寒露", "阴693", "10-12 10-17 10-09"),
            ("霜降", "阴582", "10-27 11-01 10-24"),
            ("立冬", "阴693", "11-11 11-16 11-08"),
            ("小雪", "阴582", "11-26 12-01 11-23"),
            ("大雪", "阴471", "12-11 12-16 12-07"),
        ):
            for 元, 局, 月日 in zip("上中下", 三元用局[1:], 日期.split()):
                with self.subTest(气=气, 元=元):
                    输出 = 运行("奇门遁甲.py", f"1\n1\n2024-{月日} 12\n")
                    self.assertIn(f"{气}{元}元，{三元用局[0]}遁{局}局", 输出)

    # 《遁甲演义》卷1〈超接引例〉淳祐6年立夏超神、7年清明接气及立秋正授均有原载局元，需宋淳祐历节气，现行大统历模式起于明代。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=938

    # 《遁甲演义》卷1〈又引证〉万历24年初九子时仍用大寒下局，丑时交立春改下局，十二、十七、廿二依次起立春上、中、下局。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=938
    def test_演义万历立春拆补(self):
        for 时刻, 局 in (
            ("1596 02 06 00 30", "大寒下元，阳遁6局"),
            ("1596 02 06 02 35", "立春下元，阳遁2局"),
            ("1596 02 09 00", "立春上元，阳遁8局"),
            ("1596 02 14 00", "立春中元，阳遁5局"),
            ("1596 02 19 00", "立春下元，阳遁2局"),
        ):
            with self.subTest(时刻=时刻):
                self.assertIn(局, 运行("奇门遁甲.py", f"4\n1\n{时刻}\n"))

    # 《遁甲演义》卷1〈又引证〉先举万历27年小暑正授、秋分超神，继举26年雨水超神、大雪闰奇及29年芒种闰奇。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=939
    def test_演义万历超神正授置闰(self):
        for 时刻, 局 in (
            ("1599 07 08 00", "小暑上元，阴遁8局（正授）"),
            ("1599 09 21 00", "秋分上元，阴遁7局（超神）"),
            ("1598 02 13 00", "雨水上元，阳遁9局（超神）"),
            ("1598 11 25 00", "大雪上元，阴遁4局（超神）"),
            ("1598 12 10 00", "闰大雪上元，阴遁4局"),
            ("1601 05 28 00", "芒种上元，阳遁6局（超神）"),
            ("1601 06 12 00", "闰芒种上元，阳遁6局"),
        ):
            with self.subTest(时刻=时刻):
                self.assertIn(局, 运行("奇门遁甲.py", f"3\n1\n{时刻}\n"))

    # 《遁甲演义》卷2〈天遁〉阳四局乙庚日乙酉，天心为值符、开门至七宫，坎一生门合丙丁。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=941 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=942
    def test_演义天遁阳四(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 01 02 18\n")
        self.assertRegex(输出, r"(?m)^值符：天心\d宫，值使：开门7宫$")
        self.assertRegex(输出, r"(?m)^坎1宫 地盘丁 天盘天芮丙.* 生门 ")

    # 《遁甲演义》卷2〈天遁〉阴六局戊癸日庚申，天蓬和休门均加四宫，离九生门合丙丁。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=942
    def test_演义天遁阴六(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 07 04 16\n")
        self.assertIn("值符：天蓬4宫，值使：休门4宫", 输出)
        self.assertRegex(输出, r"(?m)^离9宫 地盘丁 天盘天任丙 生门 ")

    # 《遁甲演义》卷2〈地遁〉阳一局辛卯、阴九局丙寅，分别在坤二、艮八合乙、己、开门。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=942
    def test_演义地遁阴阳两局(self):
        for 时刻, 符使, 宫位 in (
            ("2023 03 09 06", "值符：天冲4宫，值使：伤门1宫", "坤2宫 地盘己 天盘天英乙 开门"),
            ("2023 07 05 04", "值符：天英2宫，值使：景门7宫", "艮8宫 地盘己 天盘天蓬乙 开门"),
        ):
            with self.subTest(时刻=时刻):
                输出 = 运行("奇门遁甲.py", f"1\n1\n{时刻}\n")
                self.assertIn(符使, 输出)
                self.assertIn(宫位, 输出)

    # 《遁甲演义》卷2〈人遁〉阳七局乙庚日丙子时，太阴、休门与天丁同在乾六。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=942
    def test_演义阳七局时干寄坤(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2024 03 07 00\n")
        self.assertIn("丙子时，旬首甲戌己", 输出)
        self.assertIn("值符：天任2宫，值使：生门1宫", 输出)
        self.assertRegex(输出, r"(?m)^乾6宫 地盘. 天盘天辅丁 休门 太阴$")

    # 《遁甲演义》卷2〈人遁〉阳一局、阴九局丙寅时各举九天、九地、太阴、六合落宫。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=942 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=943
    def test_演义丙寅八神顺逆(self):
        for 时刻, 神位 in (
            ("2024 01 01 04", (("坎1", "九天"), ("乾6", "九地"), ("巽4", "太阴"), ("离9", "六合"))),
            ("2023 07 05 04", (("兑7", "九天"), ("乾6", "九地"), ("巽4", "太阴"), ("震3", "六合"))),
        ):
            with self.subTest(时刻=时刻):
                输出 = 运行("奇门遁甲.py", f"1\n1\n{时刻}\n")
                for 宫, 神 in 神位:
                    self.assertRegex(输出, rf"(?m)^{宫}宫 .* {神}$")

    # 《遁甲演义》卷2〈飞鸟跌穴〉大寒中元辛未、上元丁卯，分别为离九、震三天丙加地戊。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=944
    def test_演义大寒两局丙加甲(self):
        for 时刻, 符, 宫位 in (
            ("2023 01 26 14", "天英3", "离9宫 地盘戊 天盘天柱丙"),
            ("2023 01 21 06", "天冲9", "震3宫 地盘戊 天盘天蓬丙"),
        ):
            with self.subTest(时刻=时刻):
                输出 = 运行("奇门遁甲.py", f"1\n1\n{时刻}\n")
                self.assertIn(f"值符：{符}宫", 输出)
                self.assertIn(宫位, 输出)

    # 《遁甲演义》卷2〈玉女守门〉阳一局甲己日庚午时，休门值使加兑七地丁。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=944
    def test_演义玉女守门(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 03 07 12\n")
        self.assertIn("值使：休门7宫", 输出)
        self.assertRegex(输出, r"(?m)^兑7宫 地盘丁 .* 休门 ")

    # 《遁甲演义》卷2〈三奇得使〉阳九局庚午天乙加震三甲午辛。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=944
    def test_演义阳九局乙奇得使(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 01 26 12\n")
        self.assertIn("震3宫 地盘辛 天盘天任乙", 输出)

    # 《遁甲演义》卷2〈三奇得使〉阴三局壬辰，乙奇加离九甲午辛可复见；原书题离九杜门，依卷1逐时移宫为开门。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=944

    # 《遁甲演义》卷2〈三奇得使〉阳九局戊寅天丁加巽四甲辰壬。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=945
    def test_演义阳九局丁奇得使(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 01 27 04\n")
        self.assertIn("巽4宫 地盘壬 天盘天心丁", 输出)

    # 《遁甲演义》卷2阴七局甲己日丙寅时，惊门入中五寄坤，九天坤、九地兑，生门坎。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=952
    def test_演义阴七局值使寄坤(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2024 07 29 04\n")
        self.assertIn("值符：天柱9宫，值使：惊门2宫", 输出)
        self.assertRegex(输出, r"(?m)^坤2宫 .* 惊门 九天$")
        self.assertRegex(输出, r"(?m)^兑7宫 .* 九地$")
        self.assertRegex(输出, r"(?m)^坎1宫 .* 生门 ")

    # 《遁甲演义》卷2〈青龙逃走〉立秋上元己亥，天任加坎一，乙加艮八地辛。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=953
    def test_演义立秋乙加辛(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 08 21 22\n")
        self.assertIn("立秋上元，阴遁2局", 输出)
        self.assertIn("值符：天任1宫", 输出)
        self.assertIn("艮8宫 地盘辛 天盘天冲乙", 输出)

    # 《遁甲演义》卷2〈白虎猖狂〉小暑中元壬申，天芮值符，天辛加震三地乙。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=953
    def test_演义小暑辛加乙(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 07 10 16\n")
        self.assertIn("小暑中元，阴遁2局", 输出)
        self.assertIn("值符：天芮", 输出)
        self.assertIn("震3宫 地盘乙 天盘天任辛", 输出)

    # 《遁甲演义》卷2〈朱雀入江〉夏至中元壬申，天冲加艮八，天丁加兑七地癸。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=953
    def test_演义夏至丁加癸(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 06 25 16\n")
        self.assertIn("夏至中元，阴遁3局", 输出)
        self.assertIn("值符：天冲8宫", 输出)
        self.assertIn("兑7宫 地盘癸 天盘天心丁", 输出)

    # 《遁甲演义》卷2〈螣蛇跃蹻〉冬至下元戊子，天心加巽四，坎一天英癸加地丁。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=954
    def test_演义冬至癸加丁(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 01 03 00\n")
        self.assertIn("冬至下元，阳遁4局", 输出)
        self.assertIn("值符：天心4宫", 输出)
        self.assertIn("坎1宫 地盘丁 天盘天英癸", 输出)

    # 《遁甲演义》卷2〈大隔〉秋分下元丙寅，天辅加乾六，艮八天芮庚加地癸。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=954
    def test_演义秋分庚加癸(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 09 28 04\n")
        self.assertIn("秋分下元，阴遁4局", 输出)
        self.assertIn("值符：天辅6宫", 输出)
        self.assertIn("艮8宫 地盘癸 天盘天芮庚", 输出)

    # 《遁甲演义》卷2〈论时格〉小寒上元己丑，天辅庚随时干加震三地己。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=954
    def test_演义小寒时格(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 01 08 02\n")
        self.assertIn("小寒上元，阳遁2局", 输出)
        self.assertIn("值符：天辅3宫", 输出)
        self.assertIn("震3宫 地盘己 天盘天辅庚", 输出)

    # 《遁甲演义》卷2〈刑隔〉大寒上元丙寅，天冲加坎一，中五所寄天禽庚转到巽四地己。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=955
    def test_演义大寒天禽随转(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 01 21 04\n")
        self.assertIn("值符：天冲1宫", 输出)
        self.assertRegex(输出, r"(?m)^巽4宫 地盘己 天盘.* 天禽庚 ")

    # 《遁甲演义》卷2〈飞干格〉小满上元庚午，甲子寄坤二，天禽戊转至兑七地庚。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=956
    def test_演义小满天禽为值符(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 06 05 12\n")
        self.assertIn("小满上元，阳遁5局", 输出)
        self.assertIn("值符：天禽7宫", 输出)
        self.assertRegex(输出, r"(?m)^兑7宫 地盘庚 天盘.* 天禽戊 ")

    # 《遁甲演义》卷2〈飞宫格〉春分中元庚午，天英直符下临坤二地庚。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=957
    def test_演义春分天英加庚(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 03 27 12\n")
        self.assertIn("春分中元，阳遁9局", 输出)
        self.assertIn("值符：天英2宫", 输出)
        self.assertIn("坤2宫 地盘庚 天盘天英戊", 输出)

    # 《遁甲演义》卷2立春中元戊辰例，时干戊居中五寄坤二，天戊亦临坤二。公历取等价输入。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=960
    def test_演义立春戊辰寄坤(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2023 02 10 08\n")
        self.assertIn("立春中元，阳遁5局", 输出)
        self.assertIn("中5宫 地盘戊", 输出)
        self.assertRegex(输出, r"(?m)^坤2宫 地盘丁 天盘.* 天禽戊 ")

    # 《遁甲演义》卷3万历25年四月十二壬申丙午，小满中元超神阳二局。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=976
    def test_演义万历小满超神(self):
        输出 = 运行("奇门遁甲.py", "2\n1\n1597 05 27 12\n")
        self.assertIn("小满中元，阳遁2局（超神）", 输出)
        self.assertIn("壬申日，丙午时，旬首甲辰壬", 输出)
        self.assertIn("值符：天心9宫，值使：开门8宫", 输出)
        for 宫位 in ("坤2宫 地盘戊 天盘天蓬乙", "兑7宫 地盘癸 天盘天任丁", "艮8宫 地盘丁 天盘天英丙 开门"):
            self.assertIn(宫位, 输出)

    # 《遁甲演义》卷3万历25年五月十一辛丑丙申，夏至中元超神阴三局。 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=977
    def test_演义万历夏至超神(self):
        输出 = 运行("奇门遁甲.py", "2\n1\n1597 06 25 16\n")
        self.assertIn("夏至中元，阴遁3局（超神）", 输出)
        self.assertIn("辛丑日，丙申时，旬首甲午辛", 输出)
        self.assertIn("值符：天英2宫，值使：景门7宫", 输出)
        self.assertIn("坎1宫 地盘庚 天盘天心丁", 输出)
        self.assertIn("兑7宫 地盘癸 天盘天芮己 天禽丙 景门", 输出)
        self.assertIn("离9宫 地盘辛 天盘天辅乙", 输出)
        self.assertRegex(输出, r"(?m)^艮8宫 .* 开门 ")

    # 《遁甲符应经》〈气应变局〉甲子日巳时交冬至，辰时仍为大雪阴遁上局，巳时换冬至阳遁上局；万历本「立冬／大寒」与阳阴遁冲突。公历取等价输入。 https://commons.wikimedia.org/wiki/File:CADAL02119797_遁甲符應經.djvu?page=14 https://commons.wikimedia.org/wiki/File:NLC892-411999032180-229182_遁甲應符經_第3冊.pdf?page=15
    def test_符应经冬至交时换局(self):
        辰时 = 运行("奇门遁甲.py", "1\n1\n2002 12 22 08\n")
        巳时 = 运行("奇门遁甲.py", "1\n1\n2002 12 22 10\n")
        self.assertIn("大雪上元，阴遁4局\n甲子日，戊辰时", 辰时)
        self.assertIn("冬至上元，阳遁1局\n甲子日，己巳时", 巳时)

    # 明万历刻本《遁甲符应经》〈三奇之灵〉冬至下元戊午时，天英与景门均加四宫，休门与天丁同乾六。CADAL本把景门四宫抄作六宫。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC892-411999032180-229182_遁甲應符經_第3冊.pdf?page=21
    def test_符应经冬至下元戊午(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2000 12 31 12\n")
        self.assertIn("冬至下元，阳遁4局", 输出)
        self.assertIn("戊午时，旬首甲寅癸", 输出)
        self.assertIn("值符：天英4宫，值使：景门4宫", 输出)
        self.assertIn("乾6宫 地盘庚 天盘天蓬丁 休门", 输出)

    # 明万历刻本《遁甲符应经》〈三奇之灵〉夏至上元戊癸日己未时，天辅、杜门均加八宫，休门与天乙同兑七。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC892-411999032180-229182_遁甲應符經_第3冊.pdf?page=22
    def test_符应经夏至上元己未(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2026 06 23 14\n")
        self.assertIn("夏至上元，阴遁9局", 输出)
        self.assertIn("己未时，旬首甲寅癸", 输出)
        self.assertIn("值符：天辅8宫，值使：杜门8宫", 输出)
        self.assertRegex(输出, r"(?m)^兑7宫 地盘庚 天盘天蓬乙 休门 ")

    # 《遁甲符应经》上卷〈三奇得使〉四例中，阴三壬辰所载乙加甲午在离九可复核，所记杜门与逐时移宫不合。余三例所指的甲午、甲子、甲辰与六仪落宫不合。 https://commons.wikimedia.org/wiki/File:CADAL02094365_遁甲符應經.djvu?page=24 https://commons.wikimedia.org/wiki/File:CADAL02119797_遁甲符應經.djvu?page=23

    # 同本中卷阴六局甲己日丙寅，六丙在艮八，天心加时丙，天盘丙下临巽四地庚。公历取等价输入。 https://commons.wikimedia.org/wiki/File:CADAL02094365_遁甲符應經.djvu?page=45 https://commons.wikimedia.org/wiki/File:CADAL02119797_遁甲符應經.djvu?page=44
    def test_符应经阴六局丙加庚(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2024 06 24 04\n")
        self.assertIn("夏至下元，阴遁6局", 输出)
        self.assertIn("己未日，丙寅时，旬首甲子戊", 输出)
        self.assertIn("值符：天心8宫", 输出)
        self.assertIn("艮8宫 地盘丙 天盘天心", 输出)
        self.assertIn("巽4宫 地盘庚 天盘天任丙", 输出)

    # 同本下卷立春下元阳二局甲己日丁卯，六丁原在艮八，天芮加丁，天丁下临坤二。公历取等价输入。 https://commons.wikimedia.org/wiki/File:CADAL02094365_遁甲符應經.djvu?page=67 https://commons.wikimedia.org/wiki/File:CADAL02119797_遁甲符應經.djvu?page=65
    def test_符应经立春阳二丁卯(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2024 02 10 06\n")
        self.assertIn("立春下元，阳遁2局", 输出)
        self.assertIn("甲辰日，丁卯时，旬首甲子戊", 输出)
        self.assertIn("艮8宫 地盘丁 天盘天芮", 输出)
        self.assertIn("坤2宫 地盘戊 天盘天任丁", 输出)

    # 《遁甲奇门符应经》台北藏本〈人遁〉冬至阳七乙庚日子时载天任加时丙、生门加一，另指休丁同太阴在一宫，与按转盘所得在乾六不合。此例只核所载符使，公历取等价输入。 https://commons.wikimedia.org/wiki/File:NCL-06583_遁甲奇門符應經.pdf?page=107
    def test_台北符应经冬至阳七丙子(self):
        输出 = 运行("奇门遁甲.py", "1\n2\n2025 01 01 00\n")
        self.assertIn("冬至中元，阳遁7局", 输出)
        self.assertIn("庚午日，丙子时", 输出)
        self.assertIn("值符：天任5宫，值使：生门1宫", 输出)
        self.assertIn("中5宫 地盘丙 天盘天任", 输出)

    # 同篇夏至阴九甲己日巳时载天英加时己、景门加四，休丁会于太阴六宫。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NCL-06583_遁甲奇門符應經.pdf?page=107
    def test_台北符应经夏至阴九己巳(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2024 06 29 10\n")
        self.assertIn("夏至上元，阴遁9局", 输出)
        self.assertIn("甲子日，己巳时", 输出)
        self.assertIn("值符：天英8宫，值使：景门4宫", 输出)
        self.assertIn("艮8宫 地盘己 天盘天英", 输出)
        self.assertIn("乾6宫 地盘辛 天盘天冲丁 休门 太阴", 输出)

    # 《易学象数论》卷6〈超神接气直指〉万历己丑正月初二庚戌辛巳，原载雨水超神阳九局及八诈盘。 https://commons.wikimedia.org/wiki/File:NCL-00125_易學象數論.pdf?page=153
    def test_象数论万历雨水超神(self):
        输出 = 运行("奇门遁甲.py", "2\n3\n1589 02 16 10\n")
        self.assertIn("雨水上元，阳遁9局（超神）", 输出)
        self.assertIn("庚戌日，辛巳时，旬首甲戌己", 输出)
        self.assertIn("值符：天蓬3宫，值使：休门8宫", 输出)
        for 宫位 in (
            "坎1宫 地盘己 天盘天柱丙 开门 九地",
            "坤2宫 地盘庚 天盘天辅壬 景门 六合",
            "震3宫 地盘辛 天盘天蓬己 生门 值符",
            "巽4宫 地盘壬 天盘天任乙 伤门 螣蛇",
            "兑7宫 地盘丙 天盘天英戊 死门 勾陈",
            "艮8宫 地盘乙 天盘天心丁 休门 九天",
            "离9宫 地盘戊 天盘天冲辛 杜门 太阴",
        ):
            self.assertIn(宫位, 输出)
        self.assertIn("中5宫 地盘癸", 输出)
        self.assertRegex(输出, r"(?m)^乾6宫 地盘丁 天盘天芮庚.* 惊门 朱雀$")

    # 《易学象数论》卷6〈超神接气直指〉万历己丑十一月初六庚戌戊寅，大雪闰奇阴四局。案首在154左，盘法续在152左至153右。 https://commons.wikimedia.org/wiki/File:NCL-00125_易學象數論.pdf?page=154
    def test_象数论万历大雪闰奇(self):
        输出 = 运行("奇门遁甲.py", "2\n3\n1589 12 13 04\n")
        self.assertIn("闰大雪上元，阴遁4局", 输出)
        self.assertIn("庚戌日，戊寅时，旬首甲戌己", 输出)
        self.assertIn("值符：天冲4宫，值使：伤门8宫", 输出)
        for 宫位 in (
            "坎1宫 地盘辛 天盘天心丙 生门 六合",
            "坤2宫 地盘庚 天盘天英壬 惊门 九地",
            "震3宫 地盘己 天盘天任癸 杜门 螣蛇",
            "巽4宫 地盘戊 天盘天冲己 景门 值符",
            "中5宫 地盘乙",
            "乾6宫 地盘丙 天盘天柱丁 休门 勾陈",
            "兑7宫 地盘丁 天盘天芮庚 天禽乙 开门 朱雀",
            "艮8宫 地盘癸 天盘天蓬辛 伤门 太阴",
            "离9宫 地盘壬 天盘天辅戊 死门 九天",
        ):
            self.assertIn(宫位, 输出)

    # 《钦定协纪辨方书》卷35上元举例写小暑坤二，与同段阴遁逆推及《遁甲演义》小暑八二五不同。 https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-285037_欽定協紀辨方書_三十六卷_第23冊.pdf?page=55 https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_0810冊.djvu?page=933

    # 《钦定协纪辨方书》卷35阳遁一局甲子、乙丑时图，乙丑时九星飞布，天心癸居中。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-285037_欽定協紀辨方書_三十六卷_第23冊.pdf?page=57
    def test_协纪阳一局飞星(self):
        甲子 = 运行("奇门遁甲.py", "1\n2\n2024 01 01 00\n")
        self.assertIn("值符：天蓬1宫，值使：休门1宫", 甲子)
        self.assertIn("中5宫 地盘壬 天盘天禽壬", 甲子)
        乙丑 = 运行("奇门遁甲.py", "1\n2\n2024 01 01 02\n")
        self.assertIn("值符：天蓬9宫，值使：休门2宫", 乙丑)
        for 宫位 in (
            "坎1宫 地盘戊 天盘天芮己", "坤2宫 地盘己 天盘天冲庚 休门",
            "震3宫 地盘庚 天盘天辅辛", "巽4宫 地盘辛 天盘天禽壬",
            "中5宫 地盘壬 天盘天心癸", "乾6宫 地盘癸 天盘天柱丁",
            "兑7宫 地盘丁 天盘天任丙 生门", "艮8宫 地盘丙 天盘天英乙",
            "离9宫 地盘乙 天盘天蓬戊 开门 值符",
        ):
            self.assertIn(宫位, 乙丑)

    # 《钦定协纪辨方书》卷35阴遁九局甲子时图，星门伏吟，八神阴逆，天禽居中。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-285037_欽定協紀辨方書_三十六卷_第23冊.pdf?page=58
    def test_协纪阴九局甲子伏吟(self):
        输出 = 运行("奇门遁甲.py", "1\n2\n2024 06 29 00\n")
        self.assertIn("夏至上元，阴遁9局", 输出)
        self.assertIn("值符：天英9宫，值使：景门9宫", 输出)
        for 宫位 in (
            "坎1宫 地盘乙 天盘天蓬乙 休门 白虎",
            "坤2宫 地盘丙 天盘天芮丙 死门 九天",
            "震3宫 地盘丁 天盘天冲丁 伤门 太阴",
            "巽4宫 地盘癸 天盘天辅癸 杜门 螣蛇",
            "中5宫 地盘壬 天盘天禽壬",
            "乾6宫 地盘辛 天盘天心辛 开门 玄武",
            "兑7宫 地盘庚 天盘天柱庚 惊门 九地",
            "艮8宫 地盘己 天盘天任己 生门 六合",
            "离9宫 地盘戊 天盘天英戊 景门 值符",
        ):
            self.assertIn(宫位, 输出)

    # 《钦定协纪辨方书》卷35阴遁九局丙寅时图，天英坤、景门兑、天冲居中。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC892-GBZX0301011955-285037_欽定協紀辨方書_三十六卷_第23冊.pdf?page=58
    def test_协纪阴九局飞星(self):
        输出 = 运行("奇门遁甲.py", "1\n2\n2024 06 29 04\n")
        self.assertIn("夏至上元，阴遁9局", 输出)
        self.assertIn("值符：天英2宫，值使：景门7宫", 输出)
        self.assertIn("震3宫 地盘丁 天盘天蓬乙 休门 六合", 输出)
        self.assertIn("中5宫 地盘壬 天盘天冲丁", 输出)
        self.assertIn("兑7宫 地盘庚 天盘天禽壬 景门 九天", 输出)

    # 《奇门遁甲统宗》卷2〈直符加时干法〉〈直使加时支法〉阳一局前三时同《演义》，续举丁卯，地丁在七，天蓬加七，休门加四。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-12jh003951-48665_奇門遁甲統宗.pdf?page=45 https://commons.wikimedia.org/wiki/File:NLC416-12jh003951-48665_奇門遁甲統宗.pdf?page=46
    def test_统宗阳一局丁卯(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2024 01 01 06\n")
        self.assertIn("阳遁1局", 输出)
        self.assertIn("丁卯时，旬首甲子戊", 输出)
        self.assertIn("值符：天蓬7宫，值使：休门4宫", 输出)
        self.assertIn("兑7宫 地盘丁 天盘天蓬", 输出)

    # 《奇门遁甲统宗》卷3〈直符直使演卦例〉阳一局甲戌旬辛巳时，地下直符在坤二，天上直使在离九，合火地晋。公历取等价输入，只核演卦所用两宫。 https://commons.wikimedia.org/wiki/File:NLC416-12jh003951-48665_奇門遁甲統宗.pdf?page=81
    def test_统宗阳一局辛巳演卦(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2024 01 02 10\n")
        self.assertIn("阳遁1局", 输出)
        self.assertIn("辛巳时，旬首甲戌己", 输出)
        self.assertIn("坤2宫 地盘己", 输出)
        self.assertIn("值使：死门9宫", 输出)

    # 《奇门遁甲统宗》卷3〈门方演卦例〉阳一局丁卯时列八门所到之宫。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-12jh003951-48665_奇門遁甲統宗.pdf?page=82
    def test_统宗阳一局丁卯八门(self):
        输出 = 运行("奇门遁甲.py", "1\n5\n2024 01 01 06\n")
        self.assertIn("阳遁1局", 输出)
        self.assertIn("丁卯时，旬首甲子戊", 输出)
        for 宫, 门 in ((4, "休"), (6, "死"), (7, "伤"), (8, "杜"), (9, "开"), (1, "惊"), (2, "生"), (3, "景")):
            self.assertRegex(输出, rf"{宫}宫 地盘[^\n]* {门}门 ")

    # 《奇门遁甲统宗》卷3〈节候〉仅举阳遁一局乙未时演成雷地豫，未载用了符使还是门方，也未载所取之方。 https://commons.wikimedia.org/wiki/File:NLC416-12jh003951-48665_奇門遁甲統宗.pdf?page=83 https://commons.wikimedia.org/wiki/File:NLC416-12jh003951-48665_奇門遁甲統宗.pdf?page=84

    # 《奇门元灵经》卷上〈奇门起例〉芒种下元癸亥日丙辰，天禽加兑后顺布天心、天柱，死门借坤加兑。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=11
    def test_元灵经芒种顺布九星(self):
        输出 = 运行("奇门遁甲.py", "1\n4\n2016 06 10 08\n")
        self.assertIn("芒种下元，阳遁9局", 输出)
        self.assertIn("癸亥日，丙辰时，旬首甲寅癸", 输出)
        self.assertIn("值符：天禽7宫，值使：死门7宫", 输出)
        for 宫, 干 in enumerate("己庚辛壬癸丁丙乙戊", 1):
            self.assertIn(f"{宫}宫 地盘{干}", 输出)
        self.assertIn("兑7宫 地盘丙 天盘天禽癸 死门", 输出)
        self.assertIn("艮8宫 地盘乙 天盘天心丁", 输出)
        self.assertIn("离9宫 地盘戊 天盘天柱丙", 输出)

    # 《奇门元灵经》卷上〈奇门起例〉霜降后甲寅日辛未，阴八局，天任入中后逆布天英、天蓬，生门加坎。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=11 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=12
    def test_元灵经霜降天任入中(self):
        输出 = 运行("奇门遁甲.py", "1\n4\n2009 11 05 14\n")
        self.assertIn("霜降中元，阴遁8局", 输出)
        self.assertIn("甲寅日，辛未时，旬首甲子戊", 输出)
        self.assertIn("值符：天任5宫，值使：生门1宫", 输出)
        for 宫, 干 in enumerate("丙丁癸壬辛庚己戊乙", 1):
            self.assertIn(f"{宫}宫 地盘{干}", 输出)
        self.assertIn("中5宫 地盘辛 天盘天任戊", 输出)
        self.assertIn("巽4宫 地盘壬 天盘天英乙", 输出)
        self.assertIn("震3宫 地盘癸 天盘天蓬丙", 输出)

    # 《奇门元灵经》卷上〈八门直事〉闰四月廿九癸亥日丙辰，与〈奇门起例〉同盘，未记年。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=19 https://commons.wikimedia.org/wiki/File:NTL-9900007901_奇門元靈經.pdf?page=12

    # 《奇门元灵经》卷上〈八门直事〉崇祯辛巳四月十八癸亥日亥时问兵，得冲、伤，宜出东方，记当夜大破之。
    # 原日1641-05-27四法均得小满下元阳八，与两本所载立夏下元阳七不合。时干癸由日干推出，取同干支、同原载节局的等价日核伏吟。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=20 https://commons.wikimedia.org/wiki/File:NTL-9900007901_奇門元靈經.pdf?page=13
    def test_元灵经立夏问兵(self):
        输出 = 运行("奇门遁甲.py", "1\n2\n2009 05 18 22\n")
        self.assertIn("立夏下元，阳遁7局", 输出)
        self.assertIn("癸亥日，癸亥时，旬首甲寅癸", 输出)
        self.assertIn("值符：天冲3宫，值使：伤门3宫", 输出)
        self.assertIn("震3宫 地盘癸 天盘天冲癸 伤门", 输出)

    # 《奇门元灵经》卷上占等第，立夏阴一与本书阳遁节序相冲突，秋分中元阴一与卷首秋分一七四表相冲突。后例按原载阴一等价日，核天辅、六丁在艮八。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=12 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=50
    def test_元灵经秋分等第(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2000 09 26 10\n")
        self.assertIn("秋分中元，阴遁1局", 输出)
        self.assertIn("丁亥日，乙巳时", 输出)
        self.assertIn("艮8宫 地盘庚 天盘天辅丁", 输出)

    # 《奇门元灵经》卷上〈占殿试甲第〉戊年正月立春丙辛日乙未，阳八局，芮七死三，日丙在六、岁戊在四，断三甲后。公历取戊年正月节内等价日。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=51
    def test_元灵经立春殿试(self):
        输出 = 运行("奇门遁甲.py", "1\n2\n2028 02 11 14\n")
        self.assertIn("立春上元，阳遁8局", 输出)
        self.assertIn("丙寅日，乙未时", 输出)
        self.assertIn("值符：天芮7宫，值使：死门3宫", 输出)
        self.assertIn("乾6宫 地盘丙", 输出)
        self.assertRegex(输出, r"巽4宫 .*天盘天.戊 ")

    # 同篇复举戊年正月雨水上元己日丁卯，日己在一，景门、星奇同在震三，断二甲。公历取等价日。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=51
    def test_元灵经雨水殿试(self):
        输出 = 运行("奇门遁甲.py", "1\n2\n2028 02 24 06\n")
        self.assertIn("雨水上元，阳遁9局", 输出)
        self.assertIn("己卯日，丁卯时", 输出)
        self.assertIn("坎1宫 地盘己", 输出)
        self.assertRegex(输出, r"震3宫 .*天盘天.丁 景门")

    # 《奇门元灵经》卷上〈占升迁〉己年大寒上元丙申日乙未，开门在七，天辅带己到离九，主升。次例乙庚日丁巳与时干不合。公历取等价日。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=53
    def test_元灵经大寒升迁(self):
        输出 = 运行("奇门遁甲.py", "1\n2\n1980 01 24 14\n")
        self.assertIn("大寒上元，阳遁3局", 输出)
        self.assertIn("丙申日，乙未时", 输出)
        self.assertIn("值使：开门7宫", 输出)
        self.assertIn("离9宫 地盘丁 天盘天辅己", 输出)

    # 《奇门元灵经》卷上占上任，丁壬日阳一丙午坐北朝南，癸、杜在九主降调。阳四癸卯坐南朝北，天任临丁合休门、白虎主升。公历取等价日。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=54
    def test_元灵经上任南北两向(self):
        南向 = 运行("奇门遁甲.py", "1\n2\n2000 03 10 12\n")
        self.assertIn("阳遁1局", 南向)
        self.assertIn("丁卯日，丙午时", 南向)
        self.assertRegex(南向, r"离9宫 .*天盘天.癸 杜门")
        北向 = 运行("奇门遁甲.py", "1\n2\n2000 01 05 06\n")
        self.assertIn("阳遁4局", 北向)
        self.assertIn("壬戌日，癸卯时", 北向)
        self.assertRegex(北向, r"坎1宫 地盘丁 天盘天任. 休门 白虎")

    # 《奇门元灵经》卷下〈占水陆〉惊蛰中元阳七甲己日丁卯，惊门值使加坎，休门到震，生门到巽。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=70
    def test_元灵经惊蛰水陆(self):
        输出 = 运行("奇门遁甲.py", "1\n4\n2025 03 16 06\n")
        self.assertIn("惊蛰中元，阳遁7局", 输出)
        self.assertIn("甲申日，丁卯时", 输出)
        self.assertIn("值使：惊门1宫", 输出)
        self.assertRegex(输出, r"震3宫 [^\n]* 休门 ")
        self.assertRegex(输出, r"巽4宫 [^\n]* 生门 ")

    # 《奇门元灵经》卷下〈占求财〉惊蛰中元丁壬日壬寅，坤二得天蓬、生门，辛加壬，断所得微。公历取等价日。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=73
    def test_元灵经惊蛰求财(self):
        输出 = 运行("奇门遁甲.py", "1\n2\n2000 03 15 04\n")
        self.assertIn("惊蛰中元，阳遁7局", 输出)
        self.assertIn("壬申日，壬寅时", 输出)
        self.assertIn("坤2宫 地盘壬 天盘天蓬辛 生门", 输出)

    # 同篇立秋上元甲己日壬申，时干在地盘七宫，甲子戊、生门亦在七，断八月到手。未记具体事主，按演算取等价日。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=74
    def test_元灵经立秋求财(self):
        输出 = 运行("奇门遁甲.py", "1\n2\n2000 08 19 16\n")
        self.assertIn("立秋上元，阴遁2局", 输出)
        self.assertIn("己酉日，壬申时，旬首甲子戊", 输出)
        self.assertRegex(输出, r"兑7宫 地盘壬 天盘天.戊 生门")

    # 《奇门元灵经》卷下〈占走失〉大寒中元乙庚日庚辰，时干在震三，六合在坎一，断有人潜藏。公历取等价日。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=80
    def test_元灵经大寒寻人(self):
        输出 = 运行("奇门遁甲.py", "1\n2\n2000 01 28 08\n")
        self.assertIn("大寒中元，阳遁9局", 输出)
        self.assertIn("乙酉日，庚辰时", 输出)
        self.assertRegex(输出, r"震3宫 .*天盘天.庚 ")
        self.assertRegex(输出, r"坎1宫 .* 六合")

    # 同页〈占失物〉大暑中元壬戌，甲子戊到三而不见玄武；转盘戊到三却见玄武，飞星戊到二。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=80 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=81

    # 《奇门元灵经》卷下〈占伏兵有无〉大暑中元戊癸日戊午，天禽、死门俱加一宫，断无伏兵。公历取等价日。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=105
    def test_元灵经大暑伏兵(self):
        输出 = 运行("奇门遁甲.py", "1\n2\n2000 07 29 12\n")
        self.assertIn("大暑中元，阴遁1局", 输出)
        self.assertIn("戊子日，戊午时", 输出)
        self.assertIn("值符：天禽1宫，值使：死门1宫", 输出)

    # 《奇门元灵经》卷下清明上元乙庚日丙子，天禽值符加坤丙，援兵取天英在离，六庚在乾，依天禽寄坤随天芮同转复核。公历取等价日。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005343-45282_奇門元靈經.pdf?page=107
    def test_元灵经清明援兵(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2000 04 07 00\n")
        self.assertIn("清明上元，阳遁4局", 输出)
        self.assertIn("乙未日，丙子时", 输出)
        self.assertIn("值符：天禽2宫", 输出)
        self.assertRegex(输出, r"坤2宫 地盘丙 .*天禽")
        self.assertRegex(输出, r"离9宫 .*天盘天英")
        self.assertRegex(输出, r"乾6宫 .*天盘天.庚 ")

    # 《奇门五总龟》卷1〈八门九星逐时移宫明诀〉阳遁一局举甲子、乙丑、丙寅三时，载蓬、休及丙奇所临宫。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005332-45161_奇門五總龜.pdf?page=43
    def test_五总龟阳一局逐时移宫(self):
        for 小时, 干支, 蓬宫, 休宫, 丙宫 in (
            (0, "甲子", 1, 1, 8), (2, "乙丑", 9, 2, 2), (4, "丙寅", 8, 3, 3),
        ):
            with self.subTest(时=干支):
                输出 = 运行("奇门遁甲.py", f"1\n1\n2024 01 01 {小时}\n")
                self.assertIn(f"{干支}时，旬首甲子戊", 输出)
                self.assertIn(f"值符：天蓬{蓬宫}宫，值使：休门{休宫}宫", 输出)
                self.assertRegex(输出, rf"{丙宫}宫 地盘. 天盘天任丙 ")

    # 同页丙寅时丁奇在一，与内轮移宫不合。甲戌旬又记禽、休，而卷2阳遁一局表作芮、死。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005332-45161_奇門五總龜.pdf?page=43 https://commons.wikimedia.org/wiki/File:NLC416-12jh005332-45161_奇門五總龜.pdf?page=46

    # 《奇门五总龟》卷2阳遁一局逐时表，壬申时蓬五、休九。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005332-45161_奇門五總龜.pdf?page=46
    def test_五总龟阳一局壬申天蓬居中(self):
        输出 = 运行("奇门遁甲.py", "1\n2\n2024 01 01 16\n")
        self.assertIn("阳遁1局", 输出)
        self.assertIn("壬申时，旬首甲子戊", 输出)
        self.assertIn("值符：天蓬5宫，值使：休门9宫", 输出)

    # 《奇门五总龟》卷2第45～125页各局首页，甲己日自甲子至丁卯。阳四丁卯刻辅三，阳九丁卯星名残，故仅核这两时的门位。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005332-45161_奇門五總龜.pdf?page=45
    def test_五总龟阳九局逐时表(self):
        for 局, (日期, 星门, 符位, 使位) in enumerate((
            ("2024-01-01", "蓬休", "1987", "1234"),
            ("2024-01-16", "芮死", "2198", "2345"),
            ("2024-01-31", "冲伤", "3219", "3456"),
            ("2025-01-05", "辅杜", "432?", "4567"),
            ("2024-01-11", "禽死", "5432", "5678"),
            ("2024-01-26", "心开", "6543", "6789"),
            ("2024-12-31", "柱惊", "7654", "7891"),
            ("2025-01-15", "任生", "8765", "8912"),
            ("2024-01-21", "英景", "987?", "9123"),
        ), 1):
            for 时序, (干支, 符, 使) in enumerate(zip(("甲子", "乙丑", "丙寅", "丁卯"), 符位, 使位, strict=True)):
                with self.subTest(书影页=35 + 10 * 局, 时=干支):
                    输出 = 运行("奇门遁甲.py", f"1\n2\n{日期} {2 * 时序}\n")
                    self.assertIn(f"阳遁{局}局", 输出)
                    self.assertIn(f"{干支}时，旬首甲子戊", 输出)
                    if 符 != "?":
                        self.assertIn(f"值符：天{星门[0]}{符}宫", 输出)
                    门位 = "2宫（数至中5宫）" if 使 == "5" else f"{使}宫"
                    self.assertIn(f"值使：{星门[1]}门{门位}", 输出)

    # 《奇门五总龟》卷3第135～215页各局首页，甲己日自甲子至丁卯。阴九丁卯刻英二、阴七丙寅刻柱五，阴八丙寅刻生八、阴三乙丑刻伤三，四处只核同栏可复算的一项。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC416-12jh005332-45161_奇門五總龜.pdf?page=135
    def test_五总龟阴九局逐时表(self):
        for 局, (日期, 星门, 符位, 使位) in enumerate((
            ("2024-06-29", "英景", "912?", "9876"),
            ("2024-07-14", "任生", "8912", "87?5"),
            ("2024-07-29", "柱惊", "78?1", "7654"),
            ("2024-06-24", "心开", "6789", "6543"),
            ("2024-07-09", "禽死", "5678", "5432"),
            ("2024-07-24", "辅杜", "4567", "4321"),
            ("2024-07-04", "冲伤", "3456", "3?19"),
            ("2024-07-19", "芮死", "2345", "2198"),
            ("2024-08-03", "蓬休", "1234", "1987"),
        ), 1):
            for 时序, (干支, 符, 使) in enumerate(zip(("甲子", "乙丑", "丙寅", "丁卯"), 符位, 使位, strict=True)):
                with self.subTest(书影页=125 + 10 * 局, 时=干支):
                    输出 = 运行("奇门遁甲.py", f"1\n2\n{日期} {2 * 时序}\n")
                    self.assertIn(f"阴遁{10 - 局}局", 输出)
                    self.assertIn(f"{干支}时，旬首甲子戊", 输出)
                    if 符 != "?":
                        self.assertIn(f"值符：天{星门[0]}{符}宫", 输出)
                    if 使 != "?":
                        门位 = "2宫（数至中5宫）" if 使 == "5" else f"{使}宫"
                        self.assertIn(f"值使：{星门[1]}门{门位}", 输出)

    # 清隐山房本《奇门遁甲元机》符使表明确载《五总龟》异读的五时，各按表中星、门所临二数核验。公历取等价输入。 https://commons.wikimedia.org/wiki/File:叢書集成續編（台）044.pdf?page=363
    def test_元机逐时表互校五总龟(self):
        for 页, 输入, 节局, 干支, 符使 in (
            (363, "2025 01 05 06", "冬至下元，阳遁4局", "丁卯", "天辅1宫，值使：杜门7宫"),
            (365, "2024 06 29 06", "夏至上元，阴遁9局", "丁卯", "天英3宫，值使：景门6宫"),
            (366, "2024 07 14 04", "小暑上元，阴遁8局", "丙寅", "天任1宫，值使：生门6宫"),
            (367, "2024 07 29 04", "大暑上元，阴遁7局", "丙寅", "天柱9宫，值使：惊门2宫（数至中5宫）"),
            (369, "2024 07 04 02", "夏至中元，阴遁3局", "乙丑", "天冲4宫，值使：伤门2宫"),
        ):
            with self.subTest(书影页=页, 时=干支):
                输出 = 运行("奇门遁甲.py", f"1\n2\n{输入}\n")
                self.assertIn(节局, 输出)
                self.assertIn(f"{干支}时，旬首甲子戊", 输出)
                self.assertIn(f"值符：{符使}", 输出)

    # 明刻《遁甲日用涓吉奇门五总龟》〈阴阳遁甲万一诀〉举冬、夏至上元甲己日，甲戌时各换芮、死与任、生。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NLC892-2636-210118_遁甲日用涓吉奇門五總龜_第1冊.pdf?page=5 https://commons.wikimedia.org/wiki/File:NCL-06617_遁甲日用涓吉奇門五總龜.pdf?page=5
    def test_涓吉五总龟二至甲戌换符使(self):
        for 日期, 节局, 符使 in (
            ("2024-01-01", "冬至上元，阳遁1局", "天芮2宫，值使：死门2宫"),
            ("2024-06-29", "夏至上元，阴遁9局", "天任8宫，值使：生门8宫"),
        ):
            with self.subTest(节局=节局):
                输出 = 运行("奇门遁甲.py", f"1\n2\n{日期} 20\n")
                self.assertIn(节局, 输出)
                self.assertIn("甲戌时，旬首甲戌己", 输出)
                self.assertIn(f"值符：{符使}", 输出)

    # 明蓝格抄本《遁甲日用涓吉奇门》卷1举冬至下元阳四丙寅天丙临六、立春下元阳二甲子天丁临八、立春中元阳五戊辰天戊寄坤。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NCL-06637_遁甲日用涓吉奇門.pdf?page=21
    def test_涓吉奇门三局时加(self):
        for 输入, 节局, 时, 奇仪 in (
            ("2025 01 05 04", "冬至下元，阳遁4局", "丙寅", "乾6宫 地盘庚 天盘天芮丙"),
            ("2024 02 10 00", "立春下元，阳遁2局", "甲子", "艮8宫 地盘丁 天盘天任丁"),
            ("2024 02 05 08", "立春中元，阳遁5局", "戊辰", "坤2宫 地盘丁 天盘天芮丁 天禽戊"),
        ):
            with self.subTest(节局=节局, 时=时):
                输出 = 运行("奇门遁甲.py", f"1\n1\n{输入}\n")
                self.assertIn(节局, 输出)
                self.assertIn(f"{时}时，旬首甲子戊", 输出)
                self.assertIn(奇仪, 输出)

    # 同抄本卷1〈吉凶〉阳一局甲子旬壬申时，六壬在中，天蓬寄坤，休门在九。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NCL-06637_遁甲日用涓吉奇門.pdf?page=22
    def test_涓吉奇门阳一局壬申寄坤(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2024 01 01 16\n")
        self.assertIn("阳遁1局", 输出)
        self.assertIn("壬申时，旬首甲子戊", 输出)
        self.assertIn("中5宫 地盘壬", 输出)
        self.assertIn("值符：天蓬2宫，值使：休门9宫", 输出)

    # 《奇门阴遁九局》阴一局甲己日图，戊辰天蓬加一、休门加六，己巳天蓬加九、休门数至五。公历取等价输入。 https://commons.wikimedia.org/wiki/File:GGZBCK433_奇門陰遁九局_奇門陽遁_許眞君萬全玉匣記_欽定修造吉方立成_選擇書_蕫氏諏吉新書續編.pdf?page=3
    def test_阴遁九局阴一戊辰己巳图(self):
        for 小时, 干支, 符使 in (
            (8, "戊辰", "天蓬1宫，值使：休门6宫"),
            (10, "己巳", "天蓬9宫，值使：休门2宫（数至中5宫）"),
        ):
            with self.subTest(时=干支):
                输出 = 运行("奇门遁甲.py", f"1\n1\n2024 08 03 {小时}\n")
                self.assertIn("大暑中元，阴遁1局", 输出)
                self.assertIn(f"{干支}时，旬首甲子戊", 输出)
                self.assertIn(f"值符：{符使}", 输出)

    # 《五要宝典阴阳发秘》夏至上元丙寅日亥时例，时为己亥，旬首甲午在乾，开门直使临坎。公历取等价输入。 https://commons.wikimedia.org/wiki/File:NDL760339_五要宝典陰陽発秘.pdf?page=24
    def test_五要宝典夏至丙寅己亥(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2024 07 01 22\n")
        self.assertIn("夏至上元，阴遁9局", 输出)
        self.assertIn("丙寅日，己亥时，旬首甲午辛", 输出)
        self.assertIn("乾6宫 地盘辛", 输出)
        self.assertIn("值使：开门1宫", 输出)

    # 《甘氏奇门一得》上册〈上掌诀〉阳一局甲己日丙寅时，天蓬加艮、天芮加兑、天冲加乾，直使休门加三宫。公历取等价输入。 https://commons.wikimedia.org/wiki/File:CNTS-00047996356_1_甘氏奇門一得.pdf?page=21
    def test_甘氏阳一局丙寅飞星(self):
        输出 = 运行("奇门遁甲.py", "1\n6\n2024 01 01 04\n")
        self.assertIn("阳遁1局", 输出)
        self.assertIn("丙寅时，旬首甲子戊", 输出)
        self.assertIn("值符：天蓬8宫，值使：休门3宫", 输出)
        self.assertIn("艮8宫 地盘丙 天盘天蓬戊", 输出)
        self.assertIn("兑7宫 地盘丁 天盘天芮己", 输出)
        self.assertIn("乾6宫 地盘癸 天盘天冲庚", 输出)

    # 《甘氏奇门一得》上册〈上掌诀〉阴九局甲己日壬申时，天英加中、天任加乾、天柱加兑，直使景门加一宫。公历取等价输入。 https://commons.wikimedia.org/wiki/File:CNTS-00047996356_1_甘氏奇門一得.pdf?page=21 https://commons.wikimedia.org/wiki/File:CNTS-00047996356_1_甘氏奇門一得.pdf?page=22
    def test_甘氏阴九局壬申飞星(self):
        输出 = 运行("奇门遁甲.py", "1\n6\n2024 06 29 16\n")
        self.assertIn("阴遁9局", 输出)
        self.assertIn("壬申时，旬首甲子戊", 输出)
        self.assertIn("值符：天英5宫，值使：景门1宫", 输出)
        self.assertIn("中5宫 地盘壬 天盘天英戊", 输出)
        self.assertIn("乾6宫 地盘辛 天盘天任己", 输出)
        self.assertIn("兑7宫 地盘庚 天盘天柱庚", 输出)

    # 《南阳掌珍遁甲》三月丙午日壬辰时，清明下元阳七局，甲申起九宫，壬辰数到八，壬同甲辰在二。公历取等价日。 https://commons.wikimedia.org/wiki/File:CNTS-00047979064_南陽掌珍遁甲.pdf?page=48
    def test_南阳掌珍清明下元(self):
        输出 = 运行("奇门遁甲.py", "1\n1\n2000 04 18 08\n")
        self.assertIn("清明下元，阳遁7局", 输出)
        self.assertIn("丙午日，壬辰时，旬首甲申庚", 输出)
        self.assertIn("离9宫 地盘庚", 输出)
        self.assertIn("坤2宫 地盘壬", 输出)
        self.assertIn("值符：天英2宫，值使：景门8宫", 输出)


    # 《奇门遁甲启悟》「假如布全局」光绪乙未三月十一壬午日辛亥时，原载辰刻交清明，定气算在巳时，亥时均用上局。
    # 原文「勾白在震、朱玄在巽」取八诈名，天芮带丙到震，未另记天禽。 https://commons.wikimedia.org/wiki/File:叢書集成三編022.pdf?page=647 https://commons.wikimedia.org/wiki/File:叢書集成三編022.pdf?page=648
    def test_启悟光绪清明布全局(self):
        输出 = 运行("奇门遁甲.py", "1\n3\n1895 04 05 22\n")
        self.assertIn("清明上元，阳遁4局", 输出)
        self.assertIn("壬午日，辛亥时，旬首甲辰壬", 输出)
        self.assertIn("值符：天任7宫，值使：生门6宫", 输出)
        for 宫位 in (
            "坎1宫 地盘丁 天盘天辅戊 伤门 太阴",
            "坤2宫 地盘丙 天盘天蓬丁 开门 九天",
            "巽4宫 地盘戊 天盘天柱辛 死门 朱雀",
            "中5宫 地盘己",
            "乾6宫 地盘庚 天盘天冲乙 生门 螣蛇",
            "兑7宫 地盘辛 天盘天任壬 休门 值符",
            "艮8宫 地盘壬 天盘天英癸 杜门 六合",
            "离9宫 地盘癸 天盘天心庚 惊门 九地",
        ):
            self.assertIn(宫位, 输出)
        self.assertRegex(输出, r"(?m)^震3宫 地盘乙 天盘天芮丙.* 景门 勾陈$")
