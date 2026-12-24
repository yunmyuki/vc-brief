# VC 赛道每日简报（静态站）

固定链接目标：https://brief.yucca.us.ci （GitHub Pages + CNAME）

## 文件
- `index.html` 单文件页面（内嵌 CSS/JS，移动优先，深浅色，标签吸顶高亮，赛道筛选，展开/收起，往期入口）
- `data.json` 期次数据（`{"issues":[...]} `，最新在前）
- `build.py` 从 `~/workspace/goals/vc/files/brief-YYYY-MM-DD.json` 生成 `data.json`；同日 `papers-YYYY-MM-DD.json` 存在时论文以详细版为准
- `CNAME` 内容 `brief.yucca.us.ci`

## 每日更新流程
1. 生成当日 `~/workspace/goals/vc/files/brief-YYYY-MM-DD.json`（字段：date/coverageNote/highlights/sectorNews/financing/papers/viewpoints/signal；论文每篇必须有内容总结 body + 对 VC 观点 detail）
2. 运行 `python3 ~/workspace/vc-brief-site/build.py` 更新 `data.json`
3. 提交并推送本目录到 GitHub Pages 仓库（推送由主流程执行）
4. 打开 https://brief.yucca.us.ci 核对最新期日期与条数

## 本地测试
```bash
cd ~/workspace/vc-brief-site && python3 build.py && python3 -m http.server 8765
# 打开 http://127.0.0.1:8765/
```
