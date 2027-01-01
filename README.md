# 重科漫游 · 重庆科技大学

一款可离线运行的第三人称校园漫游游戏。从南门出发，步行穿过教学区，在湖边找风铃，或走进图书馆，乘电梯到七楼和地下车库。

[下载 Windows 64 位单文件版](https://github.com/Austoin/CQUST-Campus-Tour/releases/download/v1.0.0/CQUST-Campus-Tour-Windows-x64.exe) · [下载 42 秒实机短片](https://github.com/Austoin/CQUST-Campus-Tour/releases/download/v1.0.0/CQUST-Campus-Tour.mp4) · [操作与建模说明](使用说明.md) · [查看导览地图](展示/release/地图.png)

![校区全景，含图书馆、湖区、运动场与校园建筑群](展示/校园实景/校区全景.png)

## 开始漫游

下载 EXE 后直接运行。游戏资源已内嵌，无需安装 Godot、Blender 或下载仓库。源代码压缩包不包含 EXE 和视频，两者均可从 [v1.0.0 发布页](https://github.com/Austoin/CQUST-Campus-Tour/releases/tag/v1.0.0) 获取。

| 想做什么 | 操作 |
| --- | --- |
| 走路、跑步、跳跃、挥手 | WASD 移动，按住 Shift 跑，空格跳跃，站定后按 E 挥手 |
| 调整视角 | 拖动鼠标，滚轮调距离，V 切换第一人称，C 复位 |
| 直接前往某栋楼 | 按 M 打开地图，点击编号或楼名 |
| 查看建筑 | G 进入分栋视图，左右键换楼，Tab 查看周边，Enter 前往 |
| 在图书馆换楼层 | 馆内按 F，数字 1–7 选楼层，0 前往地下车库 |
| 鸟瞰或返回南门 | B 切换鸟瞰，R 返回南门 |

| 图书馆正面 | 书架通道 |
| --- | --- |
| ![图书馆正面](展示/馆内/图书馆正面.png) | ![馆内书架](展示/馆内/书架通道.png) |
| **笃行楼** | **体育馆** |
| ![笃行楼](展示/校园实景/10_Tower.png) | ![体育馆](展示/校园实景/19_Arena.png) |

## 工程与图册

下载并解压[完整工程](https://github.com/Austoin/CQUST-Campus-Tour/archive/refs/tags/v1.0.0.zip)，在本地打开 `校园分栋图册.html`，可按编号、楼名查找 33 个区域，切换校园实景与单独模型视图，并打开对应的 Blender 文件。

- 用 Godot 4.8 stable 导入 [游戏工程](游戏/project.godot)，按 F5 运行。Windows 导出流程见[制作说明](使用说明.md#后续制作)。
- 用 Blender 5.3 打开 `CQUST_Campus.blend`、`CQUST_Library.blend` 或 `Sakura_Campus.blend`，分别编辑校园、图书馆和角色。另有 [32 份分栋工程](分栋模型)。
- [制作脚本](制作)包含建筑生成、动作编排、模型导出和验证工具。[实机检查](展示/release/report.txt)、[门厅检查](展示/门厅实测/report.txt)和[通行检查](展示/routes.txt)可用于复核。

## 复原范围与来源

个人制作的校园漫游作品，参照[校方校园平面图](https://jjc.cqust.edu.cn/info/1010/1246.htm)、[校园风光](https://www.cqust.edu.cn/sy/dxwh/xyfg.htm)和照片制作。图中包含 123 处建筑及附楼轮廓、61 处可进入的首层空间，以及七层图书馆和地下一层。楼间距、室内布局、未拍到的立面等为建模推定。请勿用于实际导航或测绘。

引擎采用 [Godot](https://godotengine.org/license/)，随附[引擎和第三方组件许可声明](Godot-NOTICES.txt)。参考照片与视频原件未收录。
