"""Build the offline index from the same markers, standalone files and EXE screenshots."""
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'游戏/map.json').read_text('utf8'))
descriptions=[
'七层窗带、门前水池与校训绿坡。按 F 可到七个地上楼层和地下车库。',
'东西两组教学翼，连廊架空，东端接圆厅。一层可看讲台和投影设备。',
'西侧田径场、看台、球门网与场边球场。',
'六层主楼围合绿化庭院，立面采用玻璃窗带和暖色竖向遮阳片。',
'围合内院，朝向校园的入口连接一层教学空间。',
'南门西侧的双翼教学楼，设玻璃门厅、空中连廊与石色浮雕带。',
'南门东侧的对应楼群，两排教学楼之间设绿化内院。',
'东南角的折形教学楼，橙色窗带与开放屋顶构架。',
'金工实习和设备安装两座车间，带采光条、卷帘门与金属屋面。',
'十三层主楼和低层副楼。主楼最高点按 52.8 米制作，正面有六组橙色高窗框。',
'橙色横向窗框、玻璃转角、连通的庭院和屋顶花园。',
'朝向湖区的深色玻璃立面，配灰色坡屋顶和会议翼楼。',
'沿湖分组排列的红瓦公寓，有阳台、空调位和架空连廊。',
'弧形临湖体量与沿路餐厅相接。一层餐区可进入。',
'东门附近的围合楼群，中部设庭院。',
'沿水系和环路排列的高层住宅和低层院落，住宅户内未展开。',
'两座对称山花、橙色楼梯间和中央开敞廊道。',
'金属大跨屋盖，室内可查看两片球场、球网和桁架。',
'起伏金属屋檐、倾斜玻璃立面、看台、内场和室外泳池。',
'靠近体育馆的环形跑道和相邻球场。',
'低层白色楼体，正面有医院标志和接待台。',
'弧形玻璃端头、通长外廊、高挑雨篷与室外红色台阶。',
'沿校园北侧边界排列的多片球场。',
'灰蓝坡顶、连续山花、橙色阳台框、玻璃楼梯间与底层入口。',
'圆形剧场体量与侧厅相接，靠近容园生活区。',
'教学实训楼、储罐、井架及围合场地。',
'按校方项目资料表现天然气水合物实验室，并保留相邻实验用房。',
'斜置高层体量和附楼。幕墙分格和屋顶构架为推定造型。',
'东侧狭长的生活服务建筑。名称按功能暂定。',
'实训车间东南角的实验用房和圆筒构筑物。名称按位置暂定。',
'西南角条形空间，采用暖色竖向构件。',
'西南侧的低层实验用房，外观由平面轮廓推定。',
'靠北侧球场布置的实验用房，外观由平面轮廓推定。']
shots={1:'馆内/图书馆正面',2:'校园实景/02_C',3:'release/区域03',4:'校园实景/04_Lecture',5:'校园实景/05_South',
6:'校园实景/06_Lobby',7:'校园实景/07_A',8:'校园实景/08_South',9:'校园实景/09_Assembly',10:'校园实景/10_Tower',
11:'校园实景/11_South',12:'校园实景/12_Administration',13:'校园实景/13_He_07',14:'校园实景/14_Lakeside',
15:'校园实景/15_Entry',16:'校园实景/16_Tower_03',17:'校园实景/17_Graduate',18:'校园实景/18_Tennis',19:'校园实景/19_Arena',
20:'release/区域20',21:'校园实景/21_Clinic',22:'校园实景/22_Gallery',24:'校园实景/24_Rong_06',25:'校园实景/25_Theatre',
26:'校园实景/26_Training',27:'校园实景/27_Hydrate',28:'校园实景/28_Innovation',29:'校园实景/29_Service',
30:'校园实景/30_Control',31:'校园实景/31_Maker',32:'校园实景/32_Structure',33:'校园实景/33_Wind'}
entries=[]
for n,label,*_ in data['places']:
    name=f'{n:02d}_{label}'
    blend='CQUST_Library.blend' if n==1 else f'分栋模型/{name}.blend'
    detail=f'展示/分栋/{name}.png'
    scene='展示/'+shots.get(n,'校园实景/校区全景')+'.png'
    for f in (blend,detail,scene):assert (root/f).is_file(),f
    entries.append([str(n).zfill(2),label,blend,detail,scene,descriptions[n-1]])
template=(root/'制作/catalogue.html').read_text('utf8')
(root/'校园分栋图册.html').write_text(template.replace('/*MODEL_DATA*/[]',json.dumps(entries,ensure_ascii=False)),encoding='utf-8')
print(len(entries),'entries verified')
