#!/bin/bash
# BBC 伊朗新闻追踪 - GitHub 部署脚本

echo "🐱 派派的 GitHub 部署助手"
echo "================================"

# 检查 git 配置
if ! git config user.name > /dev/null 2>&1; then
    echo "❌ 需要配置 git 用户信息"
    read -p "请输入你的 GitHub 用户名：" git_user
    read -p "请输入你的邮箱：" git_email
    git config --global user.name "$git_user"
    git config --global user.email "$git_email"
fi

# 生成最新新闻数据
echo "📰 正在抓取最新新闻..."
source venv/bin/activate
python3 generate_news_page.py

# 初始化 git 仓库
echo "📦 准备推送..."
git init
git add index.html news_data.json README.md generate_news_page.py deploy-to-github.sh .gitignore
git commit -m "🐱 派派生成：BBC 伊朗新闻追踪页面"

# 提示用户创建仓库
echo ""
echo "================================"
echo "✅ 本地准备完成！"
echo ""
echo "📋 接下来请执行以下步骤："
echo ""
echo "1️⃣  在 GitHub 创建新仓库:"
echo "   访问 https://github.com/new"
echo "   仓库名：bbc-iran-news"
echo "   设为 Public"
echo "   不要勾选初始化选项"
echo ""
echo "2️⃣  然后运行以下命令（替换你的用户名）:"
echo "   git branch -M main"
echo "   git remote add origin https://github.com/你的用户名/bbc-iran-news.git"
echo "   git push -u origin main"
echo ""
echo "3️⃣  启用 GitHub Pages:"
echo "   Settings → Pages → Source 选 main 分支"
echo ""
echo "🎉 完成后访问：https://你的用户名.github.io/bbc-iran-news/"
echo "================================"
