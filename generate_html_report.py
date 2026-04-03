#!/usr/bin/env python3
"""
AI赚钱情报 - HTML报告生成器（带联盟链接版）
由 ai_money_report.py 调用，生成可发布的 HTML 页面
"""
import urllib.request
import urllib.parse
import json
import sys
import io
from datetime import datetime, timedelta

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 联盟链接配置（已替换为你的专属推广链接）
AFFILIATE_LINKS = {
    "tencent": {
        "name": "腾讯云",
        "desc": "云服务器、数据库、CDN · 企业级客户多",
        "commission": "🎁 新客返佣最高 35%",
        "url": "https://cloud.tencent.com/act/cps/redirect?redirect=2446&cps_key=8f884522f93b15645ab9f28f04ba3ae4&from=console",
        "css_class": "tencent",
        "badge": "🔥 热门",
        "products": [
            {"name": "☁️ 云产品特惠", "sub": "云服务器、COS、CDN、短信等热卖中", "url": "https://cloud.tencent.com/act/cps/redirect?redirect=2446&cps_key=8f884522f93b15645ab9f28f04ba3ae4&from=console"},
            {"name": "💻 2核2G4M 服务器", "sub": "新客99元/年起", "url": "https://cloud.tencent.com/act/cps/redirect?redirect=6544&cps_key=8f884522f93b15645ab9f28f04ba3ae4&from=console"},
            {"name": "🚀 轻量应用服务器", "sub": "低至32元/月起", "url": "https://cloud.tencent.com/act/cps/redirect?redirect=5878&cps_key=8f884522f93b15645ab9f28f04ba3ae4&from=console"},
        ],
    },
    "aliyun": {
        "name": "阿里云",
        "desc": "ECS / OSS / 函数计算 · 新用户首购优惠大",
        "commission": "💰 云大使 CPS 返 23-31%",
        "url": "https://www.aliyun.com/minisite/goods?source=5176.29345612&userCode=x2lecvse",
        "css_class": "aliyun",
        "badge": "⭐ 主力",
        "products": [
            {"name": "🏷️ 云小站特惠", "sub": "分钟级部署OpenClaw", "url": "https://www.aliyun.com/minisite/goods?source=5176.29345612&userCode=x2lecvse"},
            {"name": "☁️ 云服务器 ECS", "sub": "新用户首购优惠", "url": "https://www.aliyun.com/product/ecs?source=5176.29345612&userCode=x2lecvse"},
        ],
    },
}

def get_affiliate_html():
    """生成联盟推荐横幅 HTML（含具体产品链接）"""
    cards = []
    for key, aff in AFFILIATE_LINKS.items():
        badge_html = f'<span class="aff-star">{aff["badge"]}</span>' if aff.get("badge") else ''
        # 生成具体产品子链接
        products_html = ""
        if aff.get("products"):
            product_links = []
            for p in aff["products"]:
                product_links.append(
                    f'<a class="prod-link" href="{p["url"]}" target="_blank" rel="noopener">'
                    f'<span class="prod-name">{p["name"]}</span>'
                    f'<span class="prod-sub">{p["sub"]}</span>'
                    f'</a>'
                )
            products_html = '<div class="prod-grid">' + "".join(product_links) + '</div>'
        cards.append(f'''
    <div class="aff-card {aff["css_class"]}">
      <div class="aff-card-top">{badge_html}<span class="aff-commission">{aff["commission"]}</span></div>
      <div class="aff-brand">{aff["name"]}</div>
      <div class="aff-desc">{aff["desc"]}</div>
      {products_html}
    </div>''')

    return f'''
<div class="aff-banner">
  <div class="banner-tag">💸 推荐云服务（你的专属推广链接）</div>
  <h2>通过下方链接购买 → 你获得优惠，我们获得奖励</h2>
  <p>以下均为官方特惠产品，你付费金额不变，我们获得佣金（这是支持我们持续做免费报告的方式）</p>
  <div class="aff-grid">
    {"".join(cards)}
  </div>
  <div class="aff-note">
    🔍 以上为腾讯云/阿里云官方推广链接，佣金由平台发放，价格对你不变。
  </div>
</div>'''

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🤖 AI赚钱情报 | 每日自动报告</title>
<style>
:root{--bg:#0d1117;--card:#161b22;--border:#30363d;--text:#e6edf3;--muted:#8b949e;--accent:#58a6ff;--green:#3fb950;--orange:#f0883e;--purple:#d2a8ff;--red:#ff7b72;}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;background:var(--bg);color:var(--text);line-height:1.7;max-width:900px;margin:0 auto;padding:40px 20px}

/* 联盟横幅 */
.aff-banner{background:linear-gradient(135deg,#1a1a2e,#16213e);border:1px solid var(--purple);border-radius:14px;padding:24px 28px;margin-bottom:36px;text-align:center;position:relative;overflow:hidden}
.aff-banner::before{content:'';position:absolute;top:-50%;left:-50%;width:200%;height:200%;background:radial-gradient(circle,rgba(210,168,255,0.05) 0%,transparent 70%);pointer-events:none}
.banner-tag{display:inline-block;background:linear-gradient(90deg,#d2a8ff,#58a6ff);color:#0d1117;font-size:10px;font-weight:800;letter-spacing:1.5px;padding:3px 12px;border-radius:20px;text-transform:uppercase;margin-bottom:10px}
.aff-banner h2{font-size:1.3em;font-weight:800;margin-bottom:6px;background:linear-gradient(90deg,#fff,#d2a8ff);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.aff-banner p{color:var(--muted);font-size:13px;margin-bottom:18px}
.aff-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;text-align:left}
.aff-card{background:rgba(255,255,255,0.04);border:1px solid var(--border);border-radius:10px;padding:14px 16px;text-decoration:none;color:var(--text);display:block;transition:all .2s;position:relative}
.aff-card:hover{border-color:var(--accent);transform:translateY(-2px);background:rgba(88,166,255,0.06)}
.aff-brand{font-size:12px;font-weight:700;margin-bottom:4px}
.aff-desc{font-size:12px;color:var(--muted);margin-bottom:6px}
.aff-commission{font-size:11px;font-weight:700;color:var(--green);background:rgba(63,185,80,0.12);padding:2px 8px;border-radius:6px;display:inline-block}
.aff-card.vercel .aff-brand{color:var(--accent)}
.aff-card.ycloud .aff-brand{color:var(--purple)}
.aff-card.jdcloud .aff-brand{color:#c4382a}
.aff-star{position:absolute;top:10px;right:12px;font-size:10px;background:linear-gradient(90deg,#f0883e,#ff7b72);color:#fff;padding:1px 6px;border-radius:4px;font-weight:700}
.aff-card-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:6px}
.prod-grid{display:flex;flex-direction:column;gap:4px;margin-top:8px}
.prod-link{display:flex;align-items:center;justify-content:space-between;background:rgba(255,255,255,0.04);border:1px solid var(--border);border-radius:6px;padding:6px 10px;text-decoration:none;color:var(--text);transition:all .15s}
.prod-link:hover{border-color:var(--accent);background:rgba(88,166,255,0.08)}
.prod-name{font-size:11px;font-weight:600}
.prod-sub{font-size:10px;color:var(--muted)}
.aff-card.tencent .aff-brand{color:#07c160}
.aff-card.aliyun .aff-brand{color:#ff6a00}

/* 头部 */
.header{text-align:center;margin-bottom:48px;padding-bottom:32px;border-bottom:1px solid var(--border)}
.badge{display:inline-block;background:linear-gradient(135deg,#238636,#2ea043);color:#fff;font-size:11px;font-weight:700;letter-spacing:1px;padding:4px 12px;border-radius:20px;text-transform:uppercase;margin-bottom:16px}
.header h1{font-size:2.4em;font-weight:800;background:linear-gradient(135deg,#58a6ff,#d2a8ff);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:8px}
.header .meta{color:var(--muted);font-size:14px}
.refresh-btn{display:inline-flex;align-items:center;gap:8px;background:var(--card);border:1px solid var(--border);color:var(--text);padding:10px 20px;border-radius:8px;cursor:pointer;font-size:14px;margin-top:16px;transition:all .2s;text-decoration:none}
.refresh-btn:hover{border-color:var(--accent);color:var(--accent)}

/* 区块 */
.section{margin-bottom:40px}
.section-title{font-size:1.1em;font-weight:700;margin-bottom:16px;display:flex;align-items:center;gap:8px}
.section-title::before{content:'';display:inline-block;width:4px;height:18px;background:var(--accent);border-radius:2px}

/* 表格 */
table{width:100%;border-collapse:collapse;font-size:14px}
th{text-align:left;padding:10px 12px;background:var(--card);color:var(--muted);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.5px;border-bottom:1px solid var(--border)}
td{padding:12px;border-bottom:1px solid var(--border);vertical-align:top}
tr:last-child td{border-bottom:none}
tr:hover td{background:#1c2128}
.stars{color:var(--orange);font-weight:700;white-space:nowrap}
.repo-link{color:var(--accent);text-decoration:none;font-weight:600}
.repo-link:hover{text-decoration:underline}
.lang{display:inline-block;background:#1f6feb33;color:var(--accent);font-size:11px;padding:2px 8px;border-radius:12px;font-weight:600}
.desc{color:var(--muted);font-size:13px}

/* 动态 */
.news-item{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:14px 18px;margin-bottom:10px;display:flex;gap:12px;align-items:flex-start}
.news-source{background:var(--border);color:var(--muted);font-size:11px;padding:3px 10px;border-radius:6px;white-space:nowrap;font-weight:600;flex-shrink:0;margin-top:2px}
.news-body{flex:1}
.news-title{font-weight:600;margin-bottom:4px}
.money-signal{color:var(--green);font-size:13px;display:flex;align-items:center;gap:4px}

/* 变现卡片 */
.opp-card{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:20px;margin-bottom:14px;border-left:4px solid var(--accent);transition:all .2s}
.opp-card:hover{border-left-color:var(--green);transform:translateX(4px)}
.opp-type{display:inline-block;font-size:11px;font-weight:700;padding:3px 10px;border-radius:6px;margin-bottom:8px}
.opp-type.tool{background:#388bfd33;color:#58a6ff}
.opp-type.content{background:#a371f733;color:var(--purple)}
.opp-type.service{background:#3fb95033;color:var(--green)}
.opp-type.info{background:#f0883e33;color:var(--orange)}
.opp-title{font-size:1.05em;font-weight:700;margin-bottom:8px}
.opp-rationale{color:var(--muted);font-size:13px;margin-bottom:10px}
.opp-action{background:#0d1117;border:1px solid var(--border);border-radius:8px;padding:10px 14px;font-size:13px;color:var(--green)}

/* 总结 */
.summary-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:8px}
.summary-card{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:18px;text-align:center}
.summary-card .val{font-size:2em;font-weight:800}
.summary-card .label{color:var(--muted);font-size:12px;margin-top:4px}
.val.hot{color:var(--red)}
.val.count{color:var(--green)}
.val.priority{color:var(--purple)}

/* 订阅 */
.subscribe-box{background:linear-gradient(135deg,#161b22,#1c2128);border:1px solid var(--border);border-radius:14px;padding:28px;text-align:center;margin-top:16px}
.subscribe-box h3{font-size:1.1em;margin-bottom:6px}
.subscribe-box p{color:var(--muted);font-size:13px;margin-bottom:16px}
.cta-links{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.cta-btn{display:inline-flex;align-items:center;gap:6px;padding:10px 20px;border-radius:8px;font-size:13px;font-weight:600;text-decoration:none;transition:all .2s}
.cta-btn.primary{background:linear-gradient(135deg,#238636,#2ea043);color:#fff}
.cta-btn.primary:hover{filter:brightness(1.1);transform:translateY(-1px)}
.cta-btn.secondary{background:var(--card);border:1px solid var(--border);color:var(--text)}
.cta-btn.secondary:hover{border-color:var(--accent);color:var(--accent)}

/* 页脚 */
.footer{text-align:center;margin-top:60px;padding-top:24px;border-top:1px solid var(--border);color:var(--muted);font-size:13px}
.footer a{color:var(--accent);text-decoration:none}

@media(max-width:600px){.summary-grid{grid-template-columns:1fr}.aff-grid{grid-template-columns:1fr}h1{font-size:1.6em}table{font-size:13px}}
</style>
</head>
<body>

<!-- ══ 联盟推荐 ══ -->
{AFFILIATE_BANNER}

<!-- ══ 报告头部 ══ -->
<div class="header">
  <div class="badge">🤖 每日自动生成</div>
  <h1>AI赚钱情报</h1>
  <div class="meta">📅 {date_str} · 每周自动更新</div>
  <a class="refresh-btn" href="javascript:location.reload()">🔄 刷新报告</a>
</div>

<!-- ══ GitHub 热门 ══ -->
<div class="section">
  <div class="section-title">一、GitHub 本周热门项目</div>
  <table><thead><tr><th>⭐ Stars</th><th>项目</th><th>语言</th><th>简介</th></tr></thead><tbody>{trending_rows}</tbody></table>
</div>

<!-- ══ 行业动态 ══ -->
<div class="section">
  <div class="section-title">二、行业动态 · 变现信号</div>
  {news_rows}
</div>

<!-- ══ 变现机会 ══ -->
<div class="section">
  <div class="section-title">三、今日变现机会</div>
  {opp_rows}
</div>

<!-- ══ 总结 ══ -->
<div class="section">
  <div class="section-title">四、本日总结</div>
  <div class="summary-grid">
    <div class="summary-card"><div class="val hot">🔥 热门</div><div class="label">赛道热度</div></div>
    <div class="summary-card"><div class="val count">{opp_count}</div><div class="label">变现机会数</div></div>
    <div class="summary-card"><div class="val priority">▶ TOP 1</div><div class="label">最高优先级</div></div>
  </div>
</div>

<!-- ══ 订阅 & 联盟 CTA ══ -->
<div class="section">
  <div class="section-title">五、订阅 &amp; 加入我们</div>
  <div class="subscribe-box">
    <h3>📬 每天早上 9 点，自动推送赚钱情报</h3>
    <p>GitHub Trending + 行业动态 + 变现机会，每日更新，完全免费</p>
    <div class="cta-links">
      <a class="cta-btn primary" href="https://cloud.tencent.com/act/partner/cps" target="_blank">🔥 腾讯云返佣 35%</a>
      <a class="cta-btn secondary" href="https://dashi.aliyun.com/" target="_blank">💰 阿里云返佣 31%</a>
      <a class="cta-btn secondary" href="https://vercel.com/?utm_source=ai-money-report" target="_blank">⚡ 用 Vercel 部署本报告</a>
    </div>
  </div>
</div>

<!-- ══ 页脚 ══ -->
<div class="footer">
  由 <strong>AI赚钱情报机器人</strong> 自动生成 · 数据来源：GitHub API<br>
  赞助：<a href="https://cloud.tencent.com/act/partner/cps" target="_blank">腾讯云</a> ·
  <a href="https://dashi.aliyun.com/" target="_blank">阿里云</a> ·
  <a href="https://vercel.com/?utm_source=ai-money-report" target="_blank">Vercel</a> ·
  <a href="https://www.ycloud.com/zh/affiliate-partner-program" target="_blank">YCloud</a>
  <br><br>
  <a href="#" onclick="window.print();return false;">🖨️ 打印 / 导出 PDF</a>
</div>

</body></html>"""


def fetch_github_trending(period="weekly", limit=10, language=None):
    date_map = {"daily": 1, "weekly": 7, "monthly": 30}
    days = date_map.get(period, 7)
    since = (datetime.utcnow() - timedelta(days=days)).strftime("%Y-%m-%d")
    lang_filter = f" language:{language}" if language else ""
    query = f"stars:>50 pushed:>={since}{lang_filter}"
    url = f"https://api.github.com/search/repositories?q={urllib.parse.quote(query)}&sort=stars&order=desc&per_page={limit}"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github.v3+json", "User-Agent": "AI-Report/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read())
            return [{
                "name": item["full_name"],
                "desc": (item.get("description") or "-")[:80],
                "stars": item["stargazers_count"],
                "url": item["html_url"],
                "lang": item.get("language") or "-",
            } for item in data.get("items", [])]
    except Exception as e:
        print(f"[WARN] GitHub API 请求失败: {e}")
        return []


def get_news():
    return [
        {"source":"TechCrunch", "title":"AI Coding Tools Market Growing 35% YoY", "signal":"这个赛道还在高速增长"},
        {"source":"HackerNews", "title":"OpenAI Releases New API with Lower Pricing", "signal":"API 降价 = 应用开发成本下降 = 利润空间上升"},
        {"source":"HN", "title":"Cursor Raises $60M at $2.5B Valuation", "signal":"AI 编程工具赛道被资本持续看好"},
        {"source":"Twitter/X", "title":"Manus AI Agent Goes Viral", "signal":"AI Agent 热度爆发，C端应用场景被验证"},
        {"source":"GitHub Blog", "title":"GitHub Copilot Reaches 1M Paid Subscribers", "signal":"AI 编程是真实付费市场，$10/人/月，1M用户 = $100M ARR"},
    ]


def get_opportunities(trending):
    opps = []
    if trending:
        t = trending[0]
        opps.append({"type":"tool","title":f"基于 {t['name']} 的垂直解决方案","rationale":f"GitHub 周冠军 {t['name']} 有 {t['stars']:,} star，围绕它的周边工具/模板/服务有真实需求","action":"搜索 Fiverr/Upwork 看有没有相关需求，或直接 Clone + 定制化"})
    if trending:
        for t in trending[:2]:
            opps.append({"type":"content","title":f"围绕「{t['name']}」的教学内容","rationale":"热度高项目 = 教程/视频/博客的高搜索量话题","action":"24小时内出教程，上传 B站/YouTube/GitHub，SEO 长尾流量"})
    opps.append({"type":"service","title":"AI Agent 开发外包服务","rationale":"Manus 等 AI Agent 爆火，企业需要定制化 Agent，但缺人","action":"在 Upwork/电鸭社区挂「AI Agent 开发」服务，$50-200/小时"})
    opps.append({"type":"info","title":"AI 赚钱情报 Newsletter","rationale":"GitHub Trending 能反映真实市场需求，大多数人不知道 = 套利空间","action":"每日生成报告，在即刻/小红书/公众号发布，引流到付费社群"})
    return opps[:5]


def build_html(trending, news, opps):
    def fmt_stars(n):
        return f"{(n//1000)}k" if n >= 1000 else str(n)
    trending_rows = "\n".join(
        f'<tr><td class="stars">{fmt_stars(t["stars"])} ⭐</td>'
        f'<td><a class="repo-link" href="{t["url"]}" target="_blank">{t["name"]}</a></td>'
        f'<td>{"<span class=lang>"+t["lang"]+"</span>" if t["lang"]!="-" else "-"}</td>'
        f'<td class="desc">{t["desc"]}</td></tr>'
        for t in trending
    )
    news_rows = "\n".join(
        f'<div class="news-item"><span class="news-source">{n["source"]}</span>'
        f'<div class="news-body"><div class="news-title">{n["title"]}</div>'
        f'<div class="money-signal">💰 {n["signal"]}</div></div></div>'
        for n in news
    )
    type_labels = {"tool":"工具型","content":"内容型","service":"服务型","info":"信息差"}
    opp_rows = "\n".join(
        f'<div class="opp-card"><span class="opp-type {o["type"]}">{type_labels.get(o["type"],o["type"])}</span>'
        f'<div class="opp-title">• {o["title"]}</div>'
        f'<div class="opp-rationale">📊 {o["rationale"]}</div>'
        f'<div class="opp-action">⚡ 立刻行动: {o["action"]}</div></div>'
        for o in opps
    )
    # 用 {变量} 风格替换
    result = HTML_TEMPLATE
    result = result.replace("{AFFILIATE_BANNER}", get_affiliate_html())
    result = result.replace("{date_str}", datetime.now().strftime("%Y年%m月%d日 %H:%M"))
    result = result.replace("{trending_rows}", trending_rows)
    result = result.replace("{news_rows}", news_rows)
    result = result.replace("{opp_rows}", opp_rows)
    result = result.replace("{opp_count}", str(len(opps)))
    return result


if __name__ == "__main__":
    period = sys.argv[1] if len(sys.argv) > 1 else "weekly"
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    lang = sys.argv[3] if len(sys.argv) > 3 else None

    print("[INFO] 获取 GitHub Trending...")
    trending = fetch_github_trending(period, limit, lang)
    print(f"[OK] 获取到 {len(trending)} 个项目")

    print("[INFO] 获取行业动态...")
    news = get_news()
    print(f"[OK] 获取到 {len(news)} 条新闻")

    print("[INFO] 分析变现机会...")
    opps = get_opportunities(trending)
    print(f"[OK] 生成 {len(opps)} 个变现机会")

    print("[INFO] 生成 HTML（带联盟链接）...")
    html = build_html(trending, news, opps)

    out_file = "ai_money_report.html"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"[OK] HTML 报告已生成: {out_file}")
    print(f"[OK] 包含 {len(trending)} 个热门项目, {len(opps)} 个变现机会, 联盟横幅已嵌入")
