# Study order data: (title, grammar_note, [(word, pinyin, meaning), ...])
H1 = [
("Hello and you/me", "", [
 ("你","nǐ","you"),("我","wǒ","I, me"),("他","tā","he, him"),("她","tā","she, her"),
 ("好","hǎo","good, well"),("你好","nǐ hǎo","hello"),("您","nín","you (polite)"),
 ("谢谢","xièxie","thank you"),("不客气","bú kèqi","you're welcome"),("再见","zàijiàn","goodbye")]),
("Numbers 1 to 10", "", [
 ("一","yī","one"),("二","èr","two"),("三","sān","three"),("四","sì","four"),("五","wǔ","five"),
 ("六","liù","six"),("七","qī","seven"),("八","bā","eight"),("九","jiǔ","nine"),("十","shí","ten")]),
("We, they, who", "们 for plural people", [
 ("们","men","plural ending for people"),("我们","wǒmen","we, us"),("你们","nǐmen","you (plural)"),
 ("他们","tāmen","they, them (men or mixed)"),("她们","tāmen","they, them (women)"),
 ("它","tā","it"),("它们","tāmen","they, them (things, animals)"),("大家","dàjiā","everyone"),
 ("人","rén","person, people"),("谁","shéi","who")]),
("Yes, no, questions", "吗 questions; 呢 'what about...?'; 不 for 'not'; 也 and 都 placement", [
 ("是","shì","to be (am, is, are)"),("不","bù","not, no"),("吗","ma","question particle (turns a sentence into a yes/no question)"),
 ("呢","ne","'and you?', 'what about...?'"),("什么","shénme","what"),("很","hěn","very"),
 ("也","yě","also, too"),("都","dōu","all, both"),("对","duì","right, correct"),("吧","ba","softener: 'let's...', 'right?', 'OK?'")]),
("Sorry and meeting people", "Name questions: 你叫什么名字？", [
 ("对不起","duìbuqǐ","sorry"),("没关系","méi guānxi","it's OK, never mind"),("没事","méishì","it's nothing, I'm fine"),
 ("请","qǐng","please; to invite"),("请问","qǐngwèn","excuse me, may I ask"),("叫","jiào","to be called; to call (someone)"),
 ("名字","míngzi","name"),("认识","rènshi","to know (a person), to meet"),("高兴","gāoxìng","happy, glad"),("朋友","péngyou","friend")]),
("Counting and age", "Number + measure word + noun (两个人); 几 vs 多少", [
 ("零","líng","zero"),("两","liǎng","two (before a measure word)"),("百","bǎi","hundred"),("千","qiān","thousand"),
 ("几","jǐ","how many (small numbers)"),("多少","duōshao","how many, how much"),("个","gè","general measure word"),
 ("岁","suì","years old"),("第","dì","ordinal prefix (第一 = first)"),("号","hào","day of the month; number")]),
("Family", "的 for possession (我的书); close family can drop it (我妈妈)", [
 ("爸爸","bàba","dad"),("妈妈","māma","mum"),("哥哥","gēge","older brother"),("姐姐","jiějie","older sister"),
 ("弟弟","dìdi","younger brother"),("妹妹","mèimei","younger sister"),("儿子","érzi","son"),("女儿","nǚ'ér","daughter"),
 ("孩子","háizi","child"),("的","de","possessive particle ('s): 我的 = my")]),
("More people", "", [
 ("家人","jiārén","family members"),("口","kǒu","mouth; measure word for family members (三口人)"),
 ("男","nán","male"),("女","nǚ","female"),("男朋友","nánpéngyou","boyfriend"),("女朋友","nǚpéngyou","girlfriend"),
 ("先生","xiānsheng","Mr., sir; husband"),("女士","nǚshì","Ms., madam"),("小朋友","xiǎopéngyou","kid, child"),("老师","lǎoshī","teacher")]),
("Days and years", "Date order: year, month, day (2027年3月14日)", [
 ("天","tiān","day; sky"),("今天","jīntiān","today"),("明天","míngtiān","tomorrow"),("昨天","zuótiān","yesterday"),
 ("年","nián","year"),("今年","jīnnián","this year"),("明年","míngnián","next year"),("去年","qùnián","last year"),
 ("月","yuè","month; moon"),("日","rì","day of the month (written)")]),
("Week and clock time", "Time words go before the verb (我明天去)", [
 ("星期","xīngqī","week"),("星期日","xīngqīrì","Sunday"),("星期天","xīngqītiān","Sunday (spoken)"),
 ("点","diǎn","o'clock; a little; to order (food)"),("分","fēn","minute (clock time); cent"),
 ("分钟","fēnzhōng","minute(s) (how long)"),("小时","xiǎoshí","hour"),("半","bàn","half"),
 ("时候","shíhou","time, when (…的时候)"),("现在","xiànzài","now")]),
("Parts of the day", "", [
 ("早上","zǎoshang","early morning"),("上午","shàngwǔ","morning (before noon)"),("中午","zhōngwǔ","noon"),
 ("下午","xiàwǔ","afternoon"),("晚上","wǎnshang","evening, night"),("白天","báitiān","daytime"),
 ("早","zǎo","early; good morning"),("晚","wǎn","late"),("时间","shíjiān","time (free time, time needed)")]),
("Food", "", [
 ("吃","chī","to eat"),("饭","fàn","meal; cooked rice"),("米饭","mǐfàn","cooked rice"),("菜","cài","dish; vegetables"),
 ("面条儿","miàntiáor","noodles"),("包子","bāozi","steamed stuffed bun"),("饺子","jiǎozi","dumplings"),
 ("鸡蛋","jīdàn","egg"),("面包","miànbāo","bread"),("好吃","hǎochī","tasty")]),
("Drinks, fruit, meals", "", [
 ("喝","hē","to drink"),("水","shuǐ","water"),("茶","chá","tea"),("牛奶","niúnǎi","milk"),
 ("水果","shuǐguǒ","fruit"),("苹果","píngguǒ","apple"),("做饭","zuò fàn","to cook"),
 ("早饭","zǎofàn","breakfast"),("午饭","wǔfàn","lunch"),("晚饭","wǎnfàn","dinner")]),
("Shopping and money", "Prices: 多少钱？ 十块钱", [
 ("买","mǎi","to buy"),("卖","mài","to sell"),("钱","qián","money"),("块","kuài","yuan (spoken); piece"),
 ("元","yuán","yuan (written)"),("贵","guì","expensive"),("便宜","piányi","cheap"),("东西","dōngxi","thing, stuff"),
 ("商店","shāngdiàn","shop"),("超市","chāoshì","supermarket")]),
("Want, have, like", "有 / 没有 (never 不有); 不 vs 没 (don't vs didn't); 太…了; 了 for things that happened", [
 ("要","yào","to want; to need; will"),("想","xiǎng","to want to; to think; to miss"),("喜欢","xǐhuan","to like"),
 ("爱","ài","to love"),("有","yǒu","to have; there is"),("没有","méiyǒu","not have; there isn't; didn't"),
 ("和","hé","and, with (between nouns only)"),("太","tài","too (much)"),("一点儿","yìdiǎnr","a little (bit)"),("了","le","particle: action done, or a change")]),
("Describing things", "Adjective after 很 (她很漂亮), no 是", [
 ("大","dà","big; old (age)"),("小","xiǎo","small; young"),("多","duō","many, a lot; how (多大)"),
 ("少","shǎo","few, little"),("新","xīn","new"),("真","zhēn","really; real"),("非常","fēicháng","very, extremely"),
 ("漂亮","piàoliang","pretty, beautiful"),("好看","hǎokàn","good-looking; nice to watch")]),
("This, that, which", "这/那/哪 + measure word + noun (这个人)", [
 ("这","zhè","this"),("那","nà","that"),("哪","nǎ","which"),("这个","zhège","this one"),("那个","nàge","that one"),
 ("哪个","nǎge","which one"),("这些","zhèxiē","these"),("那些","nàxiē","those"),("哪些","nǎxiē","which ones"),("些","xiē","some (a few)")]),
("Here, there, where", "在 + place (我在家); 住在", [
 ("这儿","zhèr","here"),("那儿","nàr","there"),("哪儿","nǎr","where"),("这里","zhèli","here"),("那里","nàli","there"),
 ("哪里","nǎli","where"),("这边","zhèbiān","this side, over here"),("那边","nàbiān","that side, over there"),
 ("在","zài","to be at (a place); at, in"),("住","zhù","to live (somewhere); to stay")]),
("Position and countries", "Place + 上/里/外 (桌子上)", [
 ("上","shàng","on, above, up; last (上个月)"),("下","xià","under, below, down; next (下个月)"),
 ("前","qián","front; before"),("后","hòu","back; after"),("里","lǐ","inside"),("外","wài","outside"),
 ("外边","wàibian","outside"),("边","biān","side"),("中国","Zhōngguó","China"),("国","guó","country")]),
("Getting around", "坐 + vehicle; 去 + place", [
 ("去","qù","to go"),("来","lái","to come"),("回","huí","to go back, return"),("到","dào","to arrive; to (a place)"),
 ("坐","zuò","to sit; to take (bus, plane)"),("车","chē","car, vehicle"),("开车","kāichē","to drive"),
 ("出租车","chūzūchē","taxi"),("火车","huǒchē","train"),("飞机","fēijī","plane")]),
("Places in town", "", [
 ("医院","yīyuàn","hospital"),("饭店","fàndiàn","restaurant; hotel"),("书店","shūdiàn","bookshop"),
 ("电影院","diànyǐngyuàn","cinema"),("公司","gōngsī","company"),("店","diàn","shop, store"),
 ("房间","fángjiān","room"),("找","zhǎo","to look for"),("家","jiā","home; family")]),
("School and students", "", [
 ("学校","xuéxiào","school"),("大学","dàxué","university"),("中学","zhōngxué","secondary school"),("小学","xiǎoxué","primary school"),
 ("学生","xuéshēng","student"),("大学生","dàxuéshēng","university student"),("中学生","zhōngxuéshēng","secondary school student"),
 ("小学生","xiǎoxuéshēng","primary school pupil"),("同学","tóngxué","classmate"),("上学","shàngxué","to go to school")]),
("Studying", "", [
 ("学","xué","to learn"),("学习","xuéxí","to study"),("课","kè","class, lesson"),("上课","shàngkè","to have class; class starts"),
 ("下课","xiàkè","class ends"),("书","shū","book"),("本","běn","measure word for books"),
 ("读","dú","to read (aloud); to study"),("读书","dúshū","to read; to study"),("写","xiě","to write")]),
("Language and talking", "", [
 ("汉语","Hànyǔ","Chinese (language)"),("中文","Zhōngwén","Chinese (language)"),("汉字","Hànzì","Chinese character"),
 ("字","zì","character, written word"),("说","shuō","to speak, say"),("说话","shuōhuà","to talk"),
 ("听","tīng","to listen"),("问","wèn","to ask"),("问题","wèntí","question; problem")]),
("Daily routine and work", "", [
 ("起床","qǐchuáng","to get up"),("睡","shuì","to sleep"),("睡觉","shuìjiào","to go to bed, sleep"),
 ("休息","xiūxi","to rest"),("工作","gōngzuò","to work; job"),("上班","shàngbān","to go to work"),
 ("下班","xiàbān","to finish work"),("忙","máng","busy"),("事","shì","thing to do, matter"),("做","zuò","to do, make")]),
("Weather and clothes", "有点儿 + adjective for a bit too much (有点儿冷)", [
 ("天气","tiānqì","weather"),("冷","lěng","cold"),("热","rè","hot"),("雨","yǔ","rain"),("下雨","xià yǔ","to rain"),
 ("雪","xuě","snow"),("有点儿","yǒudiǎnr","a bit (often a bit too)"),("穿","chuān","to wear, put on"),
 ("衣服","yīfu","clothes"),("件","jiàn","measure word for clothes, matters")]),
("Fun and free time", "", [
 ("看","kàn","to look, watch, read"),("电影","diànyǐng","film, movie"),("电视","diànshì","TV"),
 ("唱","chàng","to sing"),("歌","gē","song"),("玩","wán","to play, have fun"),("好玩儿","hǎowánr","fun"),
 ("好听","hǎotīng","nice to hear"),("狗","gǒu","dog"),("猫","māo","cat")]),
("Phones and home", "给 + person (给妈妈打电话)", [
 ("电话","diànhuà","phone (call)"),("打电话","dǎ diànhuà","to make a phone call"),("手机","shǒujī","mobile phone"),
 ("电脑","diànnǎo","computer"),("喂","wéi","hello (on the phone)"),("给","gěi","to give; for, to (someone)"),
 ("桌子","zhuōzi","table, desk"),("椅子","yǐzi","chair"),("杯子","bēizi","cup, glass"),("只","zhī","measure word for animals (一只猫)")]),
("Health, seeing, hearing", "Result verbs: 看 vs 看见, 听 vs 听见", [
 ("病","bìng","illness; to be ill"),("生病","shēngbìng","to get sick"),("看病","kànbìng","to see a doctor"),
 ("医生","yīshēng","doctor"),("开","kāi","to open; to turn on; to drive"),("见","jiàn","to see, meet"),
 ("看见","kànjiàn","to see (and notice)"),("听见","tīngjiàn","to hear")]),
("Can, know, think", "能 vs 会 vs 可以; 不要 for 'don't'", [
 ("能","néng","can, be able to"),("会","huì","can (learned skill); will"),("可以","kěyǐ","can, may (allowed)"),
 ("知道","zhīdào","to know (a fact)"),("觉得","juéde","to think, feel"),("不要","búyào","don't"),
 ("怎么","zěnme","how; why (surprised)"),("怎么样","zěnmeyàng","how is it? how about...?")]),
("Small useful words", "正在 + verb for -ing; 还 (still) vs 再 (again)", [
 ("还","hái","still; also"),("再","zài","again"),("正在","zhèngzài","in the middle of (doing)"),
 ("一下","yíxià","(do something) a bit, quickly"),("有的","yǒude","some (of them)"),("一些","yìxiē","some"),
 ("有些","yǒuxiē","some"),("一半","yíbàn","half (of something)")]),
]

H2 = [
("Colours and drinks", "", [
 ("颜色","yánsè","colour"),("白色","báisè","white"),("黑色","hēisè","black"),("红色","hóngsè","red"),("绿色","lǜsè","green"),
 ("红茶","hóngchá","black tea (literally 'red tea')"),("绿茶","lǜchá","green tea"),("奶茶","nǎichá","milk tea"),
 ("咖啡","kāfēi","coffee"),("花","huā","flower; to spend (money, time)")]),
("Family and names", "", [
 ("爷爷","yéye","grandpa (dad's father)"),("奶奶","nǎinai","grandma (dad's mother)"),("丈夫","zhàngfu","husband"),
 ("妻子","qīzi","wife"),("男孩儿","nánháir","boy"),("女孩儿","nǚháir","girl"),("小孩儿","xiǎoháir","child, kid"),
 ("姓","xìng","surname; to be surnamed (我姓王)"),("姓名","xìngmíng","full name"),("介绍","jièshào","to introduce")]),
("The body", "", [
 ("身体","shēntǐ","body; health"),("手","shǒu","hand"),("头","tóu","head"),("眼睛","yǎnjing","eye(s)"),
 ("个子","gèzi","height, build (他个子很高)"),("高","gāo","tall, high"),("长","cháng","long"),
 ("笑","xiào","to laugh, smile"),("洗","xǐ","to wash"),("洗手间","xǐshǒujiān","toilet, restroom")]),
("Feeling ill or OK", "别 + verb for 'don't'", [
 ("疼","téng","to hurt, ache"),("舒服","shūfu","comfortable; feeling well"),("累","lèi","tired"),
 ("药","yào","medicine"),("药店","yàodiàn","pharmacy"),("坏","huài","bad; broken"),("不错","búcuò","pretty good, not bad"),
 ("不好意思","bù hǎoyìsi","sorry, excuse me (a bit embarrassed)"),("别","bié","don't"),("啊","a","ah, oh (adds feeling at the end of a sentence)")]),
("Eating out and shops", "每 + measure word (每天, 每个人)", [
 ("肉","ròu","meat"),("鱼","yú","fish"),("饭馆","fànguǎn","restaurant"),("商场","shāngchǎng","shopping mall"),
 ("万","wàn","ten thousand"),("每","měi","every"),("位","wèi","polite measure word for people (您几位？)"),
 ("包","bāo","bag; to wrap")]),
("Left, right, sides", "Place words: 桌子上面, 学校旁边", [
 ("左","zuǒ","left"),("左边","zuǒbian","left side"),("右","yòu","right"),("右边","yòubian","right side"),
 ("旁边","pángbiān","next to, beside"),("前面","qiánmiàn","in front"),("后面","hòumiàn","behind"),
 ("上面","shàngmiàn","on top, above"),("下面","xiàmiàn","under, below"),("面","miàn","side (as in 前面); face")]),
("Near, far, the way", "A 离 B 很远/很近; 往 + direction", [
 ("里面","lǐmiàn","inside"),("外面","wàimiàn","outside"),("离","lí","(distance) from (我家离学校很近)"),
 ("远","yuǎn","far"),("近","jìn","near, close"),("往","wǎng","towards (往前走)"),("路","lù","road; route (bus number)"),
 ("路上","lùshang","on the way"),("走","zǒu","to walk; to leave"),("走路","zǒulù","to walk (on foot)")]),
("Bus, metro, taxi", "", [
 ("车站","chēzhàn","station, bus stop"),("站","zhàn","to stand; station, stop"),("地铁","dìtiě","metro, subway"),
 ("公交车","gōngjiāochē","bus"),("打车","dǎchē","to take a taxi"),("快","kuài","fast; soon"),("慢","màn","slow"),
 ("门","mén","door"),("门口","ménkǒu","doorway, entrance")]),
("Travel", "", [
 ("机场","jīchǎng","airport"),("机票","jīpiào","plane ticket"),("票","piào","ticket"),("门票","ménpiào","entrance ticket"),
 ("飞","fēi","to fly"),("鸟","niǎo","bird"),("旅游","lǚyóu","to travel (for fun)"),("出国","chūguó","to go abroad"),
 ("外国","wàiguó","foreign country; foreign"),("酒店","jiǔdiàn","hotel")]),
("Sport", "", [
 ("运动","yùndòng","sport, exercise; to exercise"),("跑","pǎo","to run"),("跑步","pǎobù","to go running, jog"),
 ("游泳","yóuyǒng","to swim"),("游","yóu","to swim; to tour"),("球","qiú","ball"),("篮球","lánqiú","basketball"),
 ("足球","zúqiú","football (soccer)"),("踢","tī","to kick (踢足球 = play football)"),("打","dǎ","to hit; to play (打篮球)")]),
("Hobbies, internet, weather", "", [
 ("爱好","àihào","hobby"),("跳舞","tiàowǔ","to dance"),("画","huà","to draw, paint; picture"),
 ("上网","shàngwǎng","to go online"),("网上","wǎngshang","online"),("有意思","yǒu yìsi","interesting, fun"),
 ("没意思","méi yìsi","boring"),("晴","qíng","sunny, clear"),("阴","yīn","cloudy, overcast")]),
("Home and things", "", [
 ("床","chuáng","bed"),("楼","lóu","building; floor (storey)"),("间","jiān","measure word for rooms (一间房间)"),
 ("条","tiáo","measure word for long thin things (trousers, roads, fish)"),("裤子","kùzi","trousers"),
 ("手表","shǒubiǎo","watch"),("打开","dǎkāi","to open; to turn on"),("事情","shìqing","matter, thing (to deal with)"),
 ("自己","zìjǐ","oneself (myself, yourself)")]),
("School things", "", [
 ("班","bān","class (group of students)"),("教室","jiàoshì","classroom"),("高中","gāozhōng","high school"),
 ("开学","kāixué","school term starts"),("笔","bǐ","pen, pencil"),("本子","běnzi","notebook"),("书包","shūbāo","school bag"),
 ("词","cí","word"),("题","tí","question (on a test), exercise"),("名","míng","measure word for people (五名学生); place (第一名)")]),
("Teaching and exams", "", [
 ("教","jiāo","to teach"),("考","kǎo","to take (an exam)"),("考试","kǎoshì","exam; to take an exam"),
 ("懂","dǒng","to understand"),("错","cuò","wrong; mistake"),("意思","yìsi","meaning"),("记得","jìde","to remember"),
 ("忘","wàng","to forget"),("准备","zhǔnbèi","to prepare; to plan to")]),
("Time and celebrations", "次 for 'times' (去过两次); 快要…了", [
 ("周","zhōu","week"),("生日","shēngrì","birthday"),("过年","guònián","to celebrate (Chinese) New Year"),
 ("快乐","kuàilè","happy (生日快乐)"),("次","cì","time(s) (一次 = once)"),("时","shí","time, when (written)"),
 ("开始","kāishǐ","to begin"),("完","wán","to finish; (after a verb) done"),("一会儿","yíhuìr","a little while, a moment"),
 ("快要","kuàiyào","about to (快要…了)")]),
("How often, since when", "从…到…; 已经…了; 就 'right away'; 最", [
 ("已经","yǐjīng","already"),("经常","jīngcháng","often"),("有时","yǒushí","sometimes"),
 ("小时候","xiǎoshíhou","when I was little, childhood"),("从小","cóngxiǎo","since childhood"),("从","cóng","from"),
 ("就","jiù","then; right away; just"),("一起","yìqǐ","together"),("跟","gēn","with; to follow"),("最","zuì","most (最好 = best)")]),
("Help, tell, give", "让 + person + verb (妈妈让我睡觉)", [
 ("帮","bāng","to help"),("帮忙","bāngmáng","to help, do a favour"),("告诉","gàosu","to tell"),
 ("让","ràng","to let; to make (someone do)"),("希望","xīwàng","to hope"),("送","sòng","to give (a gift); to take or see someone off"),
 ("拿","ná","to take, hold, carry"),("等","děng","to wait")]),
("In and out", "Direction verbs: 来 = towards me, 去 = away from me", [
 ("出","chū","to go out, come out"),("出来","chūlai","to come out"),("出去","chūqu","to go out"),
 ("出门","chūmén","to go out, leave home"),("进","jìn","to enter"),("进来","jìnlai","to come in"),
 ("进去","jìnqu","to go in"),("回来","huílai","to come back"),("回去","huíqu","to go back")]),
("Up, down, over", "Verb + direction (拿出来, 走过去)", [
 ("上来","shànglai","to come up"),("上去","shàngqu","to go up"),("下来","xiàlai","to come down"),
 ("下去","xiàqu","to go down"),("过来","guòlai","to come over"),("过去","guòqu","to go over; the past"),
 ("起来","qǐlai","to get up, stand up"),("动","dòng","to move"),("可能","kěnéng","maybe, possible")]),
("Because, but, so, than", "因为…所以…; 虽然…但是…; A 比 B + adjective; 还是 in questions", [
 ("因为","yīnwèi","because"),("所以","suǒyǐ","so, therefore"),("虽然","suīrán","although"),("但是","dànshì","but"),
 ("但","dàn","but"),("为什么","wèi shénme","why"),("还是","háishi","or (in questions); still"),
 ("比","bǐ","than (A 比 B 大); to compare")]),
("Grammar particles", "得 (说得很好); 地 (慢慢地走); 着 (门开着); 过 (我去过中国)", [
 ("得","de","particle for how well something is done (说得很好)"),("地","de","particle that makes an adverb (慢慢地走)"),
 ("着","zhe","particle for an ongoing state (门开着)"),("过","guò","to cross, pass; after a verb: have done before"),
 ("正","zhèng","just, right in the middle of (正在)"),("这么","zhème","so, this (much)"),("那么","nàme","so, that (much); then"),
 ("这样","zhèyàng","like this"),("那样","nàyàng","like that")]),
]
