from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
import json
pdfmetrics.registerFont(TTFont('CN','/System/Library/Fonts/Supplemental/Arial Unicode.ttf'))
OUT=Path('output/pdf/数智产学研智能体项目介绍.pdf')
c=canvas.Canvas(str(OUT),pagesize=(595,842));c.setTitle('数智产学研智能体项目介绍');c.setAuthor('CXY-Agent')
ink='#183D33'; muted='#53685F'; accent='#39876B'; y=0

def text(x,y,t,size=11,color=ink):
 c.setFillColor(HexColor(color));c.setFont('CN',size);c.drawString(x,y,t)
def para(t,size=11):
 global y
 # Chinese per-character wrapping, using actual font widths.
 line=''
 for ch in t:
  if ch=='\n' or pdfmetrics.stringWidth(line+ch,'CN',size)>483:
   text(56,y,line,size,muted);y-=size*1.75;line=''
   if ch=='\n':continue
  line+=ch
 if line:text(56,y,line,size,muted);y-=size*1.75
 y-=9

def head(t):
 global y
 y-=12;text(56,y,t,16);y-=30

def page(n,kicker,title,subtitle):
 global y
 c.setFillColor(HexColor('#F5F7F2'));c.rect(0,0,595,842,fill=1,stroke=0)
 c.setFillColor(HexColor(accent));c.rect(56,779,38,5,fill=1,stroke=0)
 text(56,751,kicker,10,accent);text(56,706,title,27);text(56,674,subtitle,10,muted)
 c.setStrokeColor(HexColor('#D5DFD5'));c.line(56,651,539,651)
 text(56,34,'CXY-AGENT  /  数智产学研智能体',8,muted);text(483,34,f'{n:02d} / 05',8,muted)
 y=619

def end():
 assert y>55, y
 c.showPage()

page(1,'PROJECT OVERVIEW / 项目概览','数智产学研智能体','面向高校师生的智能制造领域情报采集、筛选与共享系统')
head('把产业现场与技术前沿带进学习过程')
para('CXY = 产（Industry）· 学（Academia）· 研（Research）。项目以人工维护的关键词为起点，持续发现智能制造相关动态，通过大模型辅助筛选、摘要和事件整合，将分散的信息转化为可阅读、可追溯的情报。')
head('解决三个实际问题')
para('信息分散：产业案例、科研成果、竞赛与课程资料分布在多个站点，人工检索与整理成本高。')
para('学用脱节：学生需要了解真实产业需求、工程场景与岗位能力，将课堂知识与实践连接起来。')
para('质量难判断：采集到的信息并不都值得阅读，需要结合相关性、创新与实践价值做筛选，并保留来源核验入口。')
head('当前交付')
para('已具备关键词采集管线、中文情报整合、微信小程序预览包及原有 PushPlus 微信简报通道。小程序名称为“数智产学研”，提供公共内容浏览与设备本地收藏。')
para('首批目录包含 37 条情报：产业实践 18 条、技术前沿 12 条、学习成长 7 条。这是本次采集结果，后续数量随来源与质量筛选变化。',10)
end()
page(2,'CONTENT & EXPERIENCE / 内容与体验','围绕“产、研、学”组织内容','共同内容入口，面向学生的阅读和学习体验')
head('产 · 产业实践')
para('关注智能工厂、数字化车间、人工智能制造应用、工业机器人、设备健康管理、数字孪生及工业软件实践。帮助学生理解技术落地方式与企业真实需求。')
head('研 · 技术前沿')
para('关注制造大模型、协作机器人、增材制造、三维视觉、国产工业软件、工业数据底座及科研成果转化。帮助师生发现研究主题、技术路线与可验证的问题。')
head('学 · 学习成长')
para('关注专业课程、公开学习资源、创新创业项目、大学生工程竞赛和岗位能力要求。帮助学生寻找学习任务、实践机会与职业方向。')
head('小程序核心功能')
para('分类浏览与搜索：按产、研、学切换，搜索情报标题和摘要。\n详情与来源：展示摘要、来源、日期、价值分、证据分和参考链接。\n收藏与分享：情报可在设备本地收藏，详情可通过微信分享。\n原文核验：复制原文或同事件参考链接，到浏览器查看。')
para('所有用户访问同一批公共情报；当前无账号登录、个性化推荐和跨设备收藏同步。AI 摘要辅助阅读，重要判断仍应核对原文。',10)
end()
page(3,'PIPELINE / 采集与整合逻辑','从关键词到情报目录','小程序管线：人工定义关注范围，程序和模型协作处理')
steps=[('01  读取关键词','从 keyword.md 读取三个板块、同义表达、星级优先级、排除词和时间范围。当前为 44 组关键词、近 30 天；文件由人维护，下一次采集时生效。'),('02  检索与基础过滤','每组同义表达以 OR 组成 Google News RSS 查询；默认每组最多保留 8 条候选。进行时间过滤、URL 与内容去重，并排除标题或摘要命中排除词的内容。'),('03  模型粗筛与正文补抓','DeepSeek 根据标题与摘要判断相关性和板块。达到粗筛阈值且属于当前板块的候选，按分排序，每类最多补抓 40 篇正文。'),('04  价值评估与事件整合','模型给出相关性、创新性、证据强度和可行动性分数；程序重算综合分，达到 6 分后按事件键合并，每类最多收录 20 个事件。'),('05  生成摘要并发布数据','对入选情报生成中文摘要；摘要失败时使用来源摘要。写入 JSON 内容目录及小程序随包数据，供在线服务或新版本小程序展示。')]
for title,body in steps:
 head(title);para(body,10.5)
end()
page(4,'ARCHITECTURE & QUALITY / 架构与质量','分层处理，保留可追溯线索','Python 采集端 + DeepSeek + 原生微信小程序 + 可选 HTTPS 内容服务')
head('评分逻辑')
para('小程序管线按 keyword.md 的当前要求计算综合价值：\n综合分 = 相关性 × 30% + 新颖性 × 30% + 可实践性 × 40%。\n各维度为 0 至 10 分；证据分独立展示。模型评估结果由程序重算总分，避免权重与模型给出的总分不一致。')
para('没有抓到正文、或属于聚合发现渠道时，程序限制证据分。这个限制用于提示证据不足，并不代表已对事实完成独立验证。',10)
head('核心模块与数据流')
para('keyword.md → 关键词解析 → catalog.py 采集编排\n→ sources.py 检索、正文抓取和去重\n→ filter.py 模型评估、事件合并和摘要\n→ data/catalog.json / 小程序内置数据\n→ 小程序首页、分类、详情和收藏。')
head('两个微信触达通道')
para('小程序：用户主动打开阅读；可使用随包内容，或通过 HTTPS API 获取更新。当前尚未配置正式 AppID，也未公开发布。')
para('PushPlus：已有独立定时简报流程，按周二、周四、周六推送不同板块，使用四维权重和历史事件记录。它与小程序采集入口、评分口径和输出目录分别运行。')
para('小程序尚未接入订阅消息，不会向所有用户主动发通知。现有 GitHub Actions 排期服务原 PushPlus 通道，不会自动更新小程序目录。',10)
end()
page(5,'OPERATION & ROADMAP / 运营与后续','从可预览版本到公共服务','当前实现、部署条件与持续迭代方向')
head('管理员的日常操作')
para('维护 keyword.md → 执行采集任务 → 检查候选、摘要与来源 → 发布成功目录 → 用户浏览或刷新。采集端通过环境变量读取模型密钥，不将密钥写入小程序。')
head('两种部署方式')
para('随包模式：已采集内容打包进小程序，适合首次预览与演示；更新内容需要重新上传、审核和发布。\n在线模式：部署 HTTPS 内容接口并设置 request 合法域名；内容通过服务器更新，用户刷新获取。功能代码变更仍需新版本审核发布。')
head('正式上线所需条件')
para('注册微信小程序并取得实际 AppID，完善主体与服务信息，按平台要求完成认证、备案和必要资质；完成开发者工具预览、真机测试、代码上传、审核与发布。注册和发布操作可参照项目内《搭建微信小程序.md》。')
head('当前边界与下一步')
para('已验证：35 项 Python 测试通过；页面脚本语法、首页分类搜索收藏逻辑及本地只读接口已检查。尚未完成微信开发者工具界面验证和真机测试。',10)
para('需要完善：采集源失败与空结果的区分、定时更新与监控、历史目录备份及分享链接长期可访问性。小程序当前每次替换目录，不具备完整跨次事件历史去重。',10)
para('后续可扩展：用户登录与收藏同步、自定义关注主题、个性化筛选、周报归档和经用户授权的微信订阅消息。这些为规划能力，当前版本未实现。',10)
para('编制依据：本仓库 README、keyword.md、采集与推送代码、小程序页面、内容目录及部署说明。状态截至 2026-11-12，当前示例目录共 37 条。',9)
end()
c.save();print(OUT)
