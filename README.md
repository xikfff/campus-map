# 沁湖漫步 · 武汉科技大学黄家湖校区

用浏览器打开 index.html 即可离线使用，手机可用系统浏览器打开或访问托管后的页面。输入地点并从候选列表选择，或点地图标记设置起终点。地图支持滚动、触屏拖动和按钮缩放。

![北苑餐厅到图书馆](preview.png)

## 怎么做的

1. build.py 读取 OpenStreetMap 数据，根据校园边界筛路，按节点 ID 建无向图，保留最大连通分量。米制坐标采用本地等距近似，边长取整。66 个地点分别匹配最近的路网节点。
2. router.cpp 用邻接表和小根堆实现 Dijkstra。每个起点分别计算普通模式和排除已标注台阶模式的前驱树。单次复杂度 O((V+E) log V)，存储前驱共 O(地点数 × V)。适合固定小路网，换数据需重建。
3. template.html 从终点沿前驱回溯，反转得到路线，按道路名和八方向合并路段，用 SVG 绘制。步行时间按 75 米/分钟向上取整。

## 重建

在 Linux 或 WSL 的项目目录执行 `python3 build.py`，需要 Python 3.9+ 和支持 C++17 的 g++。生成的 index.html 不需要服务器。可用 `python3 -m http.server 8080` 在可信局域网演示，同一网络手机访问电脑局域网地址的 8080 端口。

## 数据与局限

地图及衍生数据 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)，按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。[原始范围](https://api.openstreetmap.org/api/0.6/map.json?bbox=114.257,30.4365,114.2707,30.4468)，校园边界 way 491613595。项目由 Codex 辅助生成，非学校官方地图。

路线仅连接路网节点。虚线是直线偏移，可能穿过建筑，不能当作可走路线。没有实地核验门禁、施工、楼门和台阶。未接入 GPS。建议从实测常走的路开始，用实际入口节点替换最近点匹配。
