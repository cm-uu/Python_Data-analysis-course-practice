d = {'辽宁省': 551, '吉林省': 415, '云南省': 184, '天津市': 331, '江苏省': 3254, '安徽省': 1675, '陕西省': 726, '宁夏回族自治区': 28, '浙江省': 4979, '重庆市': 1611, '江西省': 788, '山西省': 509, '湖南省': 2227, '山东省': 2718, '贵州省': 227, '北京市': 2920, '广西壮族自治区': 554, '新疆维吾尔自治区': 164, '湖北省': 807, '内蒙古自治区': 85, '澳门特别行政区': 42, '四川省': 2212, '上海市': 2261, '甘肃省': 62, '河北省': 1087, '河南省': 713, '香港特别行政区': 118, '海南省': 176, '福建省': 2750, '广东省': 4999, '黑龙江省': 347}
l5 = []
for i in d:
    tu = (i,d[i])
    l5.append(tu)
print(l5)
from pyecharts.charts import Map
from pyecharts.options import *
map = Map()
map.add("地图",l5,'china')
map.set_global_opts(
    visualmap_opts = VisualMapOpts(
        is_show = True,
        is_piecewise = True,
        pieces = [
            {'min':1,'max':100,'color':'#990033'},
            {'min':101,'max':200,'color':'aqua'},
            {'min':200,'max':500,'color':'red'},
            {"min":500,"max":1000,"cplor":"yellow"},
            {'min':1000,'max':2000,'color':'green'},
            {'min':2000,'max':6000,'color':'pink'}
        ]
    )
)
map.render()