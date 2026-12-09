import sky

CLUSTERS = [  # subject, cluster zh (天区), topic ids
    ('math', '数与运算', ['zahlen', 'brueche', 'prozentrechnung']),
    ('math', '几何', ['geometrie', 'groessen']),
    ('math', '方程与代数', ['gleichungen']),
    ('math', '数据与概率', ['daten']),
    ('english', '发音与语法', ['englisch-laute', 'englisch-woerter', 'englisch-verben', 'englisch-saetze']),
    ('english', '我与日常', ['englisch-ich', 'englisch-alltag', 'englisch-essen', 'englisch-gesundheit']),
    ('english', '学校、休闲与旅行', ['englisch-schule', 'englisch-freizeit', 'englisch-unterwegs']),
    ('english', '自然与世界', ['englisch-natur', 'englisch-gesellschaft', 'englisch-kommunizieren']),
    ('physics', '力学与热学', ['physik-praxis', 'physik-mechanik', 'physik-waerme']),
    ('physics', '电与磁', ['physik-elektrizitaet']),
    ('physics', '光、声与近代物理', ['physik-optik-akustik', 'physik-modern']),
    ('german', '词与词形', ['deutsch-woerter', 'deutsch-formen']),
    ('german', '句子与正字法', ['deutsch-saetze', 'deutsch-rechtschreibung']),
    ('german', '阅读与文学', ['deutsch-texte', 'deutsch-literatur']),
    ('german', '词汇与语言', ['deutsch-wortschatz', 'deutsch-sprache']),
]

# id: (de, zh, n, constellation, fit: theme | weak | cap, reason)
T = {
    'zahlen': ('Zahlen und Rechnen', '数与运算', 28, 'Ori', 'weak', '冬夜最好认的星座，留给最基础的主题。多出的知识点用界内暗星。'),
    'brueche': ('Brüche', '分数', 5, 'Cas', 'cap', 'W 形正好 5 颗连线星，一星一个知识点。在瑞士全年可见。'),
    'prozentrechnung': ('Prozent- und Verhältnisrechnung', '百分数与比例', 4, 'Ari', 'cap', '4 颗连线星正好够用。黄道星座，容易找到。'),
    'geometrie': ('Geometrie', '几何', 33, 'UMa', 'theme', '北斗七星是它的一部分。斗口两星的连线延长出去能找到北极星，本身就是一次几何作图。'),
    'groessen': ('Grössen und Masse', '量与计量', 6, 'Lib', 'theme', '天平对应称量与单位。6 颗连线星正好 6 个知识点。'),
    'gleichungen': ('Gleichungen', '方程', 25, 'Per', 'theme', '大陵五是著名的变星，亮度有规律地变化，对应方程里的变量。'),
    'daten': ('Daten und Kombinatorik', '数据与组合', 16, 'Oph', 'cap', '16 颗连线星正好 16 个知识点。主题上没有关联。'),
    'englisch-laute': ('Buchstaben und Aussprache', '字母与发音', 4, 'Sct', 'cap', '4 颗正好。星偏暗，主题上没有关联。'),
    'englisch-woerter': ('Wortarten', '词类', 4, 'Cnc', 'cap', '容量合适。主题上没有关联。'),
    'englisch-verben': ('Verben und Zeitformen', '动词与时态', 9, 'Tau', 'cap', '亮星毕宿五好找，容量合适。主题上没有关联。'),
    'englisch-saetze': ('Sätze bauen', '造句', 9, 'Dra', 'weak', '一长串首尾相接的星，像一句话。'),
    'englisch-ich': ('Ich und die anderen', '我和他人', 6, 'Gem', 'theme', '双子是并肩的两个人，对应我和他人。'),
    'englisch-alltag': ('Alltag und Zuhause', '日常与家', 7, 'Cep', 'theme', '主星连成的轮廓像一座尖顶小房子，对应家。'),
    'englisch-essen': ('Essen und Einkaufen', '饮食与购物', 5, 'Crt', 'theme', '巨爵是一只杯子，对应饮食。'),
    'englisch-gesundheit': ('Körper und Gesundheit', '身体与健康', 2, 'CMi', 'cap', '2 颗连线星正好 2 个知识点。主题上没有关联。'),
    'englisch-schule': ('Schule und Arbeit', '学校与工作', 6, 'Boo', 'weak', '牧夫是劳作的人，对应工作。'),
    'englisch-freizeit': ('Freizeit und Feste', '休闲与节日', 8, 'Cyg', 'weak', '夏季大三角的一角，对应夏夜与假期。'),
    'englisch-unterwegs': ('Unterwegs', '出行', 7, 'Lyn', 'cap', '7 颗正好。星偏暗，主题上没有关联。'),
    'englisch-natur': ('Natur und Umwelt', '自然与环境', 6, 'Leo', 'theme', '狮子，对应动物与自然。'),
    'englisch-gesellschaft': ('Gesellschaft und Wissen', '社会与知识', 9, 'Vir', 'theme', '常被看作正义女神，对应社会。'),
    'englisch-kommunizieren': ('Sich verständigen', '沟通表达', 1, 'Tri', 'cap', '只有 1 个知识点，放进最小的图形里。'),
    'physik-praxis': ('Messen und Experimentieren', '测量与实验', 1, 'Sex', 'theme', '六分仪是测量角度的仪器。星都偏暗。'),
    'physik-mechanik': ('Mechanik', '力学', 13, 'Peg', 'weak', '飞马对应运动。秋季四边形好认。'),
    'physik-waerme': ('Wärme und Materie', '热与物质', 4, 'For', 'theme', '星座名就是炉子。位置偏南，在瑞士贴近地平线。'),
    'physik-elektrizitaet': ('Elektrizität und Magnetismus', '电与磁', 11, 'UMi', 'theme', '北极星所在的星座，对应指南针与磁。'),
    'physik-optik-akustik': ('Schall und Licht', '声与光', 4, 'Lyr', 'theme', '琴对应声。织女星是夏夜最亮的星之一，对应光。'),
    'physik-modern': ('Moderne Physik', '近代物理', 2, 'CVn', 'cap', '2 颗连线星正好 2 个知识点。主题上没有关联。'),
    'deutsch-woerter': ('Wörter und Wortarten', '词与词类', 6, 'CrB', 'cap', '半圆形的小星座，容量合适。主题上没有关联。'),
    'deutsch-formen': ('Formen von Verb und Nomen', '动词与名词的变形', 5, 'Crv', 'cap', '四边形好认，5 颗正好。'),
    'deutsch-saetze': ('Sätze untersuchen', '句子分析', 8, 'Aql', 'cap', '8 颗正好。牛郎星在这里。'),
    'deutsch-rechtschreibung': ('Rechtschreibung', '正字法', 8, 'Aur', 'cap', '亮星五车二好找，容量合适。'),
    'deutsch-texte': ('Texte verstehen', '文本理解', 6, 'Ser', 'cap', '6 颗正好。主题上没有关联。'),
    'deutsch-literatur': ('Literatur und Stil', '文学与文体', 11, 'And', 'theme', '安德洛墨达公主的希腊神话。这个主题里正好有「古代神话」知识点。'),
    'deutsch-wortschatz': ('Wortschatz', '词汇', 4, 'Sge', 'cap', '4 颗正好，小而清楚。'),
    'deutsch-sprache': ('Sprache und Kommunikation', '语言与交流', 4, 'Del', 'weak', '海豚以声音互相交流著称。'),
}
assert len(T) == 35 and len({v[3] for v in T.values()}) == 35

FACT = {  # one checked sentence per constellation used on screens
    'Ori': '猎户座是冬季夜空最容易辨认的星座，腰带上的三颗星排成一条直线。',
    'UMa': '北斗七星是大熊座的一部分。把斗口两颗星的连线延长约五倍，就能找到北极星。',
    'Per': '大陵五是一颗食变星，大约每 2.9 天变暗一次。每年八月有英仙座流星雨。',
    'Cas': '仙后座的五颗亮星排成 W 形，在瑞士全年都不会落到地平线下。',
    'Lib': '天秤座是黄道十二星座里唯一不是生物的一个。',
    'Tri': '三角座是一个细长的小三角形，在仙女座旁边。',
    'CVn': '猎犬座在北斗斗柄的下方，最亮的一颗叫常陈一。',
    'Lyr': '织女星在天琴座，它和牛郎星、天津四组成夏季大三角。',
}

VIS = {'full': '可见', 'part': '部分可见', 'none': '不可见'}
FIT = {'theme': '贴切', 'weak': '勉强', 'cap': '凑容量'}


def rows():
    out = []
    for subj, cl, ids in CLUSTERS:
        for tid in ids:
            de, zh, n, cid, fit, why = T[tid]
            c = sky.con(cid)
            out.append(dict(subject=subj, cluster=cl, id=tid, de=de, zh=zh, n=n, con=c, fit=fit, why=why, borrow=max(0, n - c['n_line'])))
    return out


USED = {v[3]: v[1] for v in T.values()}
CAT = {
    '器物与仪器': 'Ant Cae Cir For Hor Mic Nor Oct Pic Pyx Ret Scl Sex Tel Lib Lyr Crt CrA CrB Sge Sct Tri TrA Cru Ara'.split(),
    '动物': 'Aps Aql Ari Cam Cnc CVn CMa CMi Cap Cet Cha Col Crv Cyg Del Dor Dra Equ Gru Hya Hyi Lac Leo LMi Lep Lup Lyn Mon Mus Pav Peg Phe Psc PsA Sco Ser Tau Tuc UMa UMi Vol Vul'.split(),
    '人物与神话': 'And Aqr Aur Boo Cas Cen Cep Gem Her Ind Oph Ori Per Sgr Vir Com'.split(),
    '船与山河': 'Car Pup Vel Eri Men'.split(),
}
SUGGEST = {'器物与仪器': '化学、信息技术、技术与设计', '动物': '生物、自然与环境', '人物与神话': '历史、文学、法语和意大利语', '船与山河': '地理'}
assert sum(len(v) for v in CAT.values()) == 88 and len({x for v in CAT.values() for x in v}) == 88

PLANET_WHY = {
    'english': '学生最熟悉的一颗行星，配日常用得最多的外语。',
    'german': '地球的近邻。锈红色和另外三颗一眼能分开。这一项主要是为了配色区分，主题关联弱。',
    'physics': '太阳系里质量最大的行星，引力最强，对应力学。',
    'math': '光环是太阳系里最显眼的几何图形。知识点最多的学科，配辨识度最高的行星。',
}
CAP_WHY = '凑容量。主题上没有关联。'
# body: (zh, status, suggested subject, alternative, one-sentence reason, [(constellation, fit, reason)])
SPARE = {
    'mercury': ('水星', '备用', '信息学与编程', '', '公转最快的行星，88 天绕太阳一圈。名字来自罗马神话里的信使，对应信息的传递。', [
        ('Scl', 'weak', '玉夫座原名是雕刻家的工作室，对应动手做东西。'), ('Cae', 'weak', '雕具座是一把刻刀，对应工具。'), ('Mic', 'weak', '显微镜座，对应把问题拆细了看。'),
        ('Lac', 'cap', CAP_WHY), ('CrA', 'cap', CAP_WHY), ('Equ', 'cap', CAP_WHY)]),
    'venus': ('金星', '备用', '法语', '意大利语', '夜空里最亮的行星，也是离地球轨道最近的行星，对应德语区学生最先接触的邻居语言。', [
        ('Her', 'weak', '武仙是希腊神话里的英雄，对应故事与文学。'), ('Sgr', 'weak', '人马是神话里的射手。位置偏南，在瑞士只能看到一部分。'), ('Cen', 'weak', '半人马也是神话人物。在瑞士只能看到一部分。'),
        ('Com', 'cap', CAP_WHY), ('LMi', 'cap', CAP_WHY), ('Vul', 'cap', CAP_WHY)]),
    'uranus': ('天王星', '备用', '化学', '生物', '大气里的甲烷让它呈青色。化学元素铀就是以天王星命名的。', [
        ('Ant', 'theme', '唧筒座是一台抽气泵，是做气体实验的仪器。'), ('Aqr', 'weak', '宝瓶是倒水的人，对应液体与溶液。'),
        ('Lep', 'cap', CAP_WHY), ('Mon', 'cap', CAP_WHY), ('Cam', 'cap', CAP_WHY), ('Col', 'cap', CAP_WHY)]),
    'neptune': ('海王星', '备用', '地理', '', '以罗马神话里的海神命名，深蓝色，对应海洋与地球表面。', [
        ('Eri', 'theme', '波江座是一条河。'), ('Pup', 'theme', '船尾座是南船的一部分，对应航海。'), ('Pyx', 'theme', '罗盘座是航海用的罗盘。'),
        ('Cet', 'weak', '鲸鱼座是海里的巨兽。'), ('Psc', 'weak', '双鱼，对应水域。'), ('PsA', 'weak', '南鱼，对应水域。'), ('Hya', 'weak', '长蛇是水蛇，全天面积最大的星座。')]),
    'pluto': ('冥王星', '可选', '历史', '', '2006 年被重新归类为矮行星，说明分类会随认识改变。表面有一块心形的浅色平原。', [
        ('Sco', 'cap', CAP_WHY), ('Lup', 'cap', CAP_WHY), ('CMa', 'cap', '凑容量。夜空中最亮的恒星天狼星在这里。'), ('Cap', 'cap', CAP_WHY), ('Gru', 'cap', CAP_WHY)]),
    'moon': ('月球', '可选', '入门引导或复习', '', '离地球最近的天体，大约每 29.5 天盈亏一轮，对应反复出现的复习。它不是学科，不预留星座。', []),
}
RESERVED = {cid: body for body, v in SPARE.items() for cid, _, _ in v[5]}
assert len(RESERVED) == 30 and not set(RESERVED) & set(USED)
FREE = [c for c in sky.ZH if c not in USED and c not in RESERVED]
assert len(FREE) == 23

if __name__ == '__main__':
    for r in rows():
        c = r['con']
        assert r['borrow'] <= c['n_field'], r['id']
        print(r['subject'], r['cluster'], r['zh'], r['n'], c['zh'], c['n_line'], 'borrow', r['borrow'], c['vis'], r['fit'])
    import collections
    print(collections.Counter(r['fit'] for r in rows()), sum(r['borrow'] for r in rows()))
