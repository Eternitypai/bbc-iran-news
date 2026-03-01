#!/usr/bin/env python3
"""
BBC 伊朗新闻抓取并生成 GitHub Pages 网页
"""

import requests
from bs4 import BeautifulSoup
import re
from datetime import datetime
import json

def fetch_bbc_homepage():
    """获取 BBC 首页内容"""
    url = "https://www.bbc.com"
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"❌ 获取 BBC 首页失败：{e}")
        return None

def extract_iran_news(html_content):
    """提取包含 Iran 的新闻"""
    soup = BeautifulSoup(html_content, 'html.parser')
    
    iran_news = []
    
    # 查找所有链接
    links = soup.find_all('a', href=True)
    seen_titles = set()
    
    for link in links:
        text = link.get_text(strip=True)
        href = link.get('href', '')
        
        if text and 15 < len(text) < 200 and text not in seen_titles:
            seen_titles.add(text)
            if re.search(r'\bIran\b', text, re.I):
                # 构建完整 URL
                if href.startswith('/'):
                    href = f"https://www.bbc.com{href}"
                elif not href.startswith('http'):
                    href = f"https://www.bbc.com/{href}"
                
                iran_news.append({
                    'title': text,
                    'url': href,
                    'timestamp': datetime.now().isoformat()
                })
    
    return iran_news

def generate_html(news_list, total_count):
    """生成 HTML 页面"""
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    news_items_html = ""
    for i, news in enumerate(news_list, 1):
        news_items_html += f"""
        <div class="news-item">
            <span class="news-number">{i}</span>
            <div class="news-content">
                <a href="{news['url']}" target="_blank" class="news-title">{news['title']}</a>
                <span class="news-source">BBC News</span>
            </div>
        </div>
        """
    
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BBC 伊朗相关新闻追踪</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .container {{
            max-width: 800px;
            margin: 0 auto;
            background: white;
            border-radius: 16px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 28px;
            margin-bottom: 10px;
        }}
        
        .header .stats {{
            display: flex;
            justify-content: center;
            gap: 30px;
            margin-top: 20px;
        }}
        
        .stat-box {{
            background: rgba(255,255,255,0.1);
            padding: 15px 25px;
            border-radius: 10px;
            text-align: center;
        }}
        
        .stat-number {{
            font-size: 32px;
            font-weight: bold;
            display: block;
        }}
        
        .stat-label {{
            font-size: 14px;
            opacity: 0.8;
        }}
        
        .update-time {{
            margin-top: 15px;
            font-size: 14px;
            opacity: 0.7;
        }}
        
        .news-list {{
            padding: 30px;
        }}
        
        .news-item {{
            display: flex;
            align-items: flex-start;
            padding: 20px;
            border-bottom: 1px solid #eee;
            transition: background 0.3s;
        }}
        
        .news-item:hover {{
            background: #f8f9fa;
        }}
        
        .news-item:last-child {{
            border-bottom: none;
        }}
        
        .news-number {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            width: 36px;
            height: 36px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            flex-shrink: 0;
            margin-right: 15px;
        }}
        
        .news-content {{
            flex: 1;
        }}
        
        .news-title {{
            color: #1a1a2e;
            text-decoration: none;
            font-size: 16px;
            line-height: 1.5;
            display: block;
            margin-bottom: 5px;
        }}
        
        .news-title:hover {{
            color: #667eea;
        }}
        
        .news-source {{
            font-size: 12px;
            color: #888;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        .footer {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            font-size: 14px;
            color: #666;
        }}
        
        .footer a {{
            color: #667eea;
            text-decoration: none;
        }}
        
        @media (max-width: 600px) {{
            .header h1 {{
                font-size: 22px;
            }}
            
            .stats {{
                flex-direction: column;
                gap: 15px;
            }}
            
            .news-list {{
                padding: 15px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📰 BBC 伊朗相关新闻追踪</h1>
            <div class="stats">
                <div class="stat-box">
                    <span class="stat-number">{len(news_list)}</span>
                    <span class="stat-label">伊朗相关新闻</span>
                </div>
                <div class="stat-box">
                    <span class="stat-number">{total_count}</span>
                    <span class="stat-label">总新闻数</span>
                </div>
            </div>
            <div class="update-time">⏰ 最后更新：{now}</div>
        </div>
        
        <div class="news-list">
            {news_items_html if news_items_html else '<p style="text-align:center;color:#888;padding:40px;">暂无相关新闻</p>'}
        </div>
        
        <div class="footer">
            <p>数据来源：<a href="https://www.bbc.com" target="_blank">BBC.com</a></p>
            <p style="margin-top:10px;font-size:12px;">自动更新 • GitHub Pages</p>
        </div>
    </div>
</body>
</html>
"""
    return html

def main():
    print("📰 开始抓取 BBC 新闻...")
    
    html = fetch_bbc_homepage()
    if not html:
        return
    
    iran_news = extract_iran_news(html)
    
    # 统计总新闻数（所有链接）
    soup = BeautifulSoup(html, 'html.parser')
    total_links = len(soup.find_all('a', href=True))
    
    print(f"✅ 抓取完成：{len(iran_news)} 条伊朗相关新闻")
    
    # 生成 HTML
    page_html = generate_html(iran_news, total_links)
    
    # 保存文件
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(page_html)
    
    # 保存 JSON 数据
    with open('news_data.json', 'w', encoding='utf-8') as f:
        json.dump({
            'update_time': datetime.now().isoformat(),
            'iran_news_count': len(iran_news),
            'total_news_count': total_links,
            'news': iran_news
        }, f, ensure_ascii=False, indent=2)
    
    print("✅ 已生成 index.html 和 news_data.json")
    print("📁 文件已保存到当前目录")

if __name__ == "__main__":
    main()
