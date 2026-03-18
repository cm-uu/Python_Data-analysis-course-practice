#注：可以用IDEL打开

import seaborn as sns
import jieba
from wordcloud import WordCloud
import jieba.analyse
import numpy as np
import matplotlib.pyplot as plt
import string
plt.rcParams['font.sans-serif']='SimHei'
plt.rcParams['axes.unicode_minus']=False
import pandas as pd
#数据导入
t = pd.read_csv("获奖名单2019——2023.csv")

with open("获奖名单2019——2023.csv",'r',encoding = 'utf-8') as f:
    l = []
    for line in f:
        line = line.strip().split(',')
        l.append(line)
l = l[1:]



# 1.统计每个年份的获奖名单

renshu = {2019:0,2020:0,2021:0,2022:0,2023:0}
for i in l:
    a = int(i[8])
    renshu[a] = renshu[a] + 1
#print(renshu)
#结果是 ： {2019: 8779, 2020: 6704, 2021: 6547, 2022: 5725, 2023: 11765}

#可视化展示
x = np.arange(1,6)
y = [8779,6704,6547,5725,11765]
plt.bar(x,y,tick_label = ["2019年","2020年","2021年","2022年","2023年"],width = 0.4)
plt.title("2019——2023年CSP-S获奖人数数量柱状图")
plt.show()

x = np.arange(1,6)
y = [8779,6704,6547,5725,11765]
plt.plot(x,y,marker = '.',markersize = 10,color = 'green',label = '数量')
plt.title("2019——2023年CSP-S获奖人数数量曲线变化图")
plt.xticks(x,labels = ["2019年","2020年","2021年","2022年","2023年"] )
plt.legend()
plt.grid()
plt.show()


#2.分析每年各等奖的获得人数

d6 = {'2019年一等奖':0,'2019年二等奖':0,'2019年三等奖':0,'2020年一等奖':0,'2020年二等奖':0,'2020年三等奖':0,'2021年一等奖':0,'2021年二等奖':0,'2021年三等奖':0,'2022年一等奖':0,'2022年二等奖':0,'2022年三等奖':0,'2023年一等奖':0,'2023年二等奖':0,'2023年三等奖':0}
for i in l:
    if i[-2] == '2019' and i[-1] == '一等奖':
        d6['2019年一等奖'] = d6['2019年一等奖'] + 1
    elif i[-2] == '2019' and i[-1] == '二等奖':
        d6['2019年二等奖'] = d6['2019年二等奖'] + 1
    elif i[-2] == '2019' and i[-1] == '三等奖':
        d6['2019年三等奖'] = d6['2019年三等奖'] + 1
    elif i[-2] == '2020' and i[-1] == '一等奖':
        d6['2020年一等奖'] = d6['2020年一等奖'] + 1
    elif i[-2] == '2020' and i[-1] == '二等奖':
        d6['2020年二等奖'] = d6['2020年二等奖'] + 1
    elif i[-2] == '2020' and i[-1] == '三等奖':
        d6['2020年三等奖'] = d6['2020年三等奖'] + 1
    elif i[-2] == '2021' and i[-1] == '一等奖':
        d6['2021年一等奖'] = d6['2021年一等奖'] + 1
    elif i[-2] == '2021' and i[-1] == '二等奖':
        d6['2021年二等奖'] = d6['2021年二等奖'] + 1
    elif i[-2] == '2021' and i[-1] == '三等奖':
        d6['2021年三等奖'] = d6['2021年三等奖'] + 1
    elif i[-2] == '2022' and i[-1] == '一等奖':
        d6['2022年一等奖'] = d6['2022年一等奖'] + 1
    elif i[-2] == '2022' and i[-1] == '二等奖':
        d6['2022年二等奖'] = d6['2022年二等奖'] + 1
    elif i[-2] == '2022' and i[-1] == '三等奖':
        d6['2022年三等奖'] = d6['2022年三等奖'] + 1
    elif i[-2] == '2023' and i[-1] == '一等奖':
        d6['2023年一等奖'] = d6['2023年一等奖'] + 1
    elif i[-2] == '2023' and i[-1] == '二等奖':
        d6['2023年二等奖'] = d6['2023年二等奖'] + 1
    elif i[-2] == '2023' and i[-1] == '三等奖':
        d6['2023年三等奖'] = d6['2023年三等奖'] + 1

print(d6)
print(d6.values())
print(d6.keys())
#[2865, 4351, 1563, 2393, 2752, 1559, 2354, 3523, 670, 1964, 3141, 620, 3898, 6572, 1295]
#['2019年一等奖', '2019年二等奖', '2019年三等奖', '2020年一等奖', '2020年二等奖', '2020年三等奖', '2021年一等奖', '2021年二等奖', '2021年三等奖', '2022年一等奖', '2022年二等奖', '2022年三等奖', '2023年一等奖', '2023年二等奖', '2023年三等奖']




y = np.array([1,2,3,4,5])
name = ['2019','2020','2021','2022','2023']
jiang1 = np.array([2865,2393,2354,1964,3898])
jiang2 = np.array([4351,2752,3523,3141,6572])
jiang3 = np.array([1563,1559,670,620,1295])
plt.barh(y,jiang1,label = '一等奖',height = 0.3)
plt.barh(y,jiang2,label = '二等奖',left = jiang1,height = 0.3)
plt.barh(y,jiang3,label = '三等奖',left = jiang1 + jiang2,height = 0.3)

plt.ylabel('年份')
plt.xlabel('获奖人数')
plt.yticks(y,name)
plt.title('2019——2023年各等奖的获得情况')
plt.legend()
plt.grid(axis = 'x')
plt.show()




#3.年级与人数分布
g = []
for i in l:
    g = g + [i[-3]]
gd = {}
for i in g:
    gd[i] = gd.get(i,0) + 1
gd = sorted(gd.items(),key = lambda x:x[1],reverse = True)
for i in gd:
    print(i)

#可视化展示
x5 = ['高二','高一','初三','初二','初一','高三','小学/无','初四','小学', '六年级']
y5 = [10276,9927,7786,5779,2432,2332,687,182,118,2]

z5 = np.arange(1,11)
plt.bar(z5,y5,width = 0.5,tick_label = ['高二','高一','初三','初二','初一','高三','小学/无','初四','小学', '六年级'])
plt.ylabel("人数")
plt.xlabel("年级")
plt.title("获奖人数在各年级的人数分布柱状图")
plt.show()


#绘制圆环饼图
x5 = ['高二','高一','初三','初二','初一','高三','小学/无','初四']
y5 = [10276,9927,7786,5779,2432,2332,807,182]
fig = plt.figure()
ax = fig.add_subplot(111)
ax.pie(y5,labels=x5,autopct='%3.1f%%',radius=1.3,wedgeprops={'width':0.7},pctdistance=0.75)
plt.title("各年级人数分布圆环饼图",x = 0.5,y = 1.05)
plt.show()




#4.统计各个省份五年内的获奖总人数
#print(t.columns.values)
#d = t['省份'].values
#d = set(d)

shengfen = {'辽宁':0, '吉林':0, '云南':0, '天津':0, '江苏':0, '安徽':0, '陕西':0, '宁夏':0, '浙江':0, '重庆':0, '江西':0, '山西':0, '湖南':0, '山东':0, '贵州':0, '北京':0, '广西':0, '新疆':0, '湖北':0, '内蒙古':0, '澳门':0, '四川':0, '上海':0, '甘肃':0, '河北':0, '河南':0, '香港':0, '海南':0, '福建':0, '广东':0, '黑龙江':0}
for i in l:
    a = i[1]
    shengfen[a] = shengfen[a] + 1
print(shengfen)

#计算东部，西部，中部省份人数以及占比
dong = ['北京','天津','河北','辽宁','上海','江苏','浙江','福建','山东','广东','海南']
zhong = ['山西','内蒙古','吉林','黑龙江','安徽','江西','河南','湖北','湖南','广西']
xi = ['四川','贵州','云南','西藏','陕西','甘肃','青海','宁夏','新疆']
dong1 = []
xi1 = []
zhong1 = []
for i in shengfen:
    if i in dong:
        dong1 = dong1 + [shengfen[i]]
    elif i in xi:
        xi1 = xi1 + [shengfen[i]]
    elif i in zhong:
        zhong1 = zhong1 + [shengfen[i]]
s = sum(dong1) + sum(xi1) + sum(zhong1)
print(sum(dong1) / s )
print(sum(xi1) / s)
print(sum(zhong1) / s)


#可视化展示
labels = ['辽', '吉', '云', '津', '苏', '皖', '陕', '宁', '浙', '渝', '赣', '晋', '湘', '鲁', '贵', '京', '桂', '新', '鄂', '蒙', '川', '沪', '甘', '冀', '豫', '琼', '闽', '粤', '黑']
out = [0,0,0,0,0.05,0,0,0,0.05,0,0,0,0,0,0,0.05,0,0,0,0,0,0,0,0,0,0,0,0.05,0]
x = [1.39,1.05,0.46,0.84,8.30,4.23,1.84,0.07,12.6,4.07,2.00,1.28,5.63,6.87,0.57,7.38,1.40,0.41,2.04,0.21,5.59,5.72,0.15,2.75,1.80,0.44,6.90,12.64,0.87]
plt.pie(x,explode = out,labels = labels,labeldistance = 1.1,startangle=90)
plt.legend(loc="upper left",bbox_to_anchor = (-0.3,1.1))
plt.show()

d = {'辽宁': 551, '吉林': 415, '云南': 184, '天津': 331, '江苏': 3254, '安徽': 1675, '陕西': 726, '宁夏': 28, '浙江': 4979, '重庆': 1611, '江西': 788, '山西': 509, '湖南': 2227, '山东': 2718, '贵州': 227, '北京': 2920, '广西': 554, '新疆': 164, '湖北': 807, '内蒙古': 85, '澳门': 42, '四川': 2212, '上海': 2261, '甘肃': 62, '河北': 1087, '河南': 713, '香港': 118, '海南': 176, '福建': 2750, '广东': 4999, '黑龙江': 347}
d1 = sorted(d.items(),key = lambda x:x[1],reverse = True)
#print(d1)
sheng = []
ren = []
for i in d1:
    sheng = sheng + [i[0]]
    ren = ren + [i[1]]
#print(sheng)
#print(ren)
x1 = np.arange(1,32)
plt.bar(x1,ren,tick_label = ['广东', '浙江', '江苏', '北京', '福建', '山东', '上海', '湖南', '四川', '安徽', '重庆', '河北', '湖北', '江西', '陕西', '河南', '广西', '辽宁', '山西', '吉林', '黑龙江', '天津', '贵州', '云南', '海南', '新疆', '香港', '内蒙古', '甘肃', '澳门', '宁夏'])
plt.title("2019——2023年各省份获奖总人数柱状图")
plt.show()

#5.统计每年的男女生及比例
#print(t)
d = {"2019男生":0,"2019女生":0,"2020男生":0,"2020女生":0,"2021男生":0,"2021女生":0,"2022男生":0,"2022女生":0,"2023男生":0,"2023女生":0}
for i in l:
    if i[-2] == "2019" and i[-6] == "男":
        d["2019男生"] = d["2019男生"] + 1
    elif i[-2] == "2019" and i[-6] == "女":
        d["2019女生"] = d["2019女生"] + 1
    if i[-2] == "2020" and i[-6] == "男":
        d["2020男生"] = d["2020男生"] + 1
    elif i[-2] == "2020" and i[-6] == "女":
        d["2020女生"] = d["2020女生"] + 1
    if i[-2] == "2021" and i[-6] == "男":
        d["2021男生"] = d["2021男生"] + 1
    elif i[-2] == "2021" and i[-6] == "女":
        d["2021女生"] = d["2021女生"] + 1
    if i[-2] == "2022" and i[-6] == "男":
        d["2022男生"] = d["2022男生"] + 1
    elif i[-2] == "2022" and i[-6] == "女":
        d["2022女生"] = d["2022女生"] + 1
    if i[-2] == "2023" and i[-6] == "男":
        d["2023男生"] = d["2023男生"] + 1
    elif i[-2] == "2019" and i[-6] == "女":
        d["2023女生"] = d["2023女生"] + 1
#print(d)
#结果 {'2019男生': 8113, '2019女生': 666, '2020男生': 6294, '2020女生': 410, '2021男生': 6153, '2021女生': 394, '2022男生': 5392, '2022女生': 333, '2023男生': 11079, '2023女生': 666}

#可视化展示
nan = [8113,6294,6153,5392,11079]
nv = [666,410,394,333,666]
rate = []
for i in range(5):
    a3 = (f"{nv[i] / (nan[i] + nv[i]):.4f}")
    rate = rate + [float(a3)]
#print(sum(rate) / 5)

x3 = np.array([1,2,3,4,5])

plt.bar(x3,nan,width = 0.3,tick_label = ["2019年","2020年","2021年","2022年","2023年"])
plt.bar(x3 + 0.3,nv,width = 0.3)
plt.title("2019——2023年历年男女生人数柱状图")
plt.ylabel("人数")
plt.show()

x10 = np.array([1,2,3,4,5])
plt.plot(x10,rate,label = '比例',marker = '.',markersize  = 15,color = 'pink',linewidth = 3)
plt.title("2019——2023年女生获奖人数占比")
plt.ylabel("比例")
plt.xlabel("年份")
plt.xticks(x10,labels = ["2019年","2020年","2021年","2022年","2023年"])
plt.grid()
plt.legend()
plt.show()


#6.学校与词云

soo = []
for i in l:
    soo = soo + [i[-4]]

sood = {}
for i in soo:
    sood[i] = sood.get(i,0) + 1
sood = sorted(sood.items(),key = lambda x:x[1],reverse = True)
print(sood)

sood = sood[:80]
t = {}
for a,b in sood:
    t[a] = b

#可视化展示
wc = WordCloud(width = 800,height = 800,max_font_size = 300,font_path = 'msyh.ttc',scale = 4,background_color = 'white')
wc.generate_from_frequencies(t)
plt.axis('off')
plt.imshow(wc)
plt.show()


#7.分析每年的比赛得分情况

l19 = []
l20 = []
l21 = []
l22 = []
l23 = []
for i in l:
    if i[-2] == '2019':
        l19 = l19 + [i[-5]]
    elif i[-2] == '2020':
        l20 = l20 + [i[-5]]
    elif i[-2] == '2021':
        l21 = l21 + [i[-5]]
    elif i[-2] == '2022':
        l22 = l22 + [i[-5]]
    elif i[-2] == '2023':
        l23 = l23 + [i[-5]]
l19 = list(map(int,l19))
l20 = list(map(int,l20))
l21 = list(map(int,l21))
l22 = list(map(int,l22))
l23 = list(map(int,l23))

#可视化展示
data = []
data.append(l19)
data.append(l20)
data.append(l21)
data.append(l22)
data.append(l23)

plt.boxplot(data,showcaps = True,showfliers = False,patch_artist=True,boxprops={'facecolor':'pink'})
plt.title('2019-2023年各年份比赛得分箱型图')
x7 = np.array([1,2,3,4,5])
plt.xticks(x7,labels = ['2019年','2020年','2021年','2022年','2023年'])
plt.show()

#8.误差棒图展示
junzhi = np.array([int(sum(l19) / len(l19)),int(sum(l20) / len(l20)),int(sum(l21) / len(l21)),int(sum(l22) / len(l22)),int(sum(l23) / len(l23))])
print(f"均值：{junzhi}")
x = np.array([1,2,3,4,5])
wucha = np.array([max(l19) - min(l19),max(l20) - min(l20),max(l21) - min(l21),max(l22) - min(l22),max(l23) - min(l23)])
print(f"误差:{wucha}")
#可视化展示
plt.errorbar(x,junzhi,yerr = wucha,capsize=5,capthick=5,color = 'orange',ecolor = 'pink')
plt.xticks(x,labels = ['2019年','2020年','2021年','2022年','2023年'])
plt.xlabel('年份')
plt.title('2019--2023年分数统计误差棒图')
plt.grid()
plt.show()

#9.小提琴图绘制
x11 = np.array([0,1,2,3,4])
sns.violinplot(data = data)
plt.title('获奖人数得分小提琴图')
plt.xticks(x11,['2019年','2020年','2021年','2022年','2023年'])
plt.xlabel('年份')
plt.ylabel('分数')
plt.grid()
plt.show()


#10.绘制雷达图展示与获奖有关的因素

dim_num = 4
radians = np.linspace(0, 2 * np.pi, dim_num, endpoint=False)
radians = np.concatenate((radians, [radians[0]]))

score_a = np.array([93.86, 57, 41.66, 69])
score_a = np.concatenate((score_a, [score_a[0]]))
# 绘制多边形（雷达图）
plt.polar(radians, score_a, radians)
# 设置维度标签
radar_labels = ['性别', '年级', '学校', '所在省份']
radar_labels = np.concatenate((radar_labels, [radar_labels[0]]))  # 拼接一下，构成闭环 （此处可以不拼接，为了统一而已）
# 设置极坐标的标签
angles = radians * 180 / np.pi  # 弧度转角度
plt.thetagrids(angles, labels=radar_labels)  # 设置新的刻度标签
tables = plt.fill(radians, score_a, radians, alpha=0.25)
#展示图表
plt.title('获奖因素雷达图')
plt.show()











