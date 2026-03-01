# BBC 伊朗新闻追踪 📰

自动抓取 BBC 首页中伊朗相关新闻并生成可视化网页。

## 🌐 在线查看

启用 GitHub Pages 后访问：`https://你的用户名.github.io/bbc-iran-news/`

## 🚀 部署步骤

### 1. 在 GitHub 创建新仓库
```bash
# 在 GitHub.com 上创建名为 bbc-iran-news 的新仓库（公开）
# 不要初始化 README
```

### 2. 推送代码
```bash
git init
git add .
git commit -m "Initial commit: BBC Iran news tracker"
git branch -M main
git remote add origin https://github.com/你的用户名/bbc-iran-news.git
git push -u origin main
```

### 3. 启用 GitHub Pages
1. 进入仓库 Settings → Pages
2. Source 选择 `main` 分支
3. 保存后等待几分钟即可访问

## 🔄 更新新闻数据

```bash
python3 generate_news_page.py
git add index.html news_data.json
git commit -m "Update news data"
git push
```

## 📁 文件说明

- `index.html` - 生成的新闻展示页面
- `news_data.json` - 原始新闻数据（JSON 格式）
- `generate_news_page.py` - 新闻抓取和生成脚本

## ⚙️ 本地运行

```bash
python3 -m venv venv
source venv/bin/activate
pip install requests beautifulsoup4
python3 generate_news_page.py
```

---
🤖 由派派 🐱 自动生成
