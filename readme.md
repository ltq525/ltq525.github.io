# Quann 的CS技术笔记

基于 [MkDocs](https://www.mkdocs.org/) 和
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) 构建的中文技术博客，
用于整理计算机科学、算法、Linux、后端开发和工程实践相关笔记。

- 在线访问：[ltq525.github.io/site](https://ltq525.github.io/site/)
- GitHub 仓库：[ltq525/ltq525.github.io](https://github.com/ltq525/ltq525.github.io)
- 站点地图：[sitemap.xml](https://ltq525.github.io/site/sitemap.xml)

## 内容分类

- 算法与数据结构：排序、图论、字符串、并查集、线段树等
- 开发与运维：Linux、Docker、Git、Nginx、Shell、OpenWrt 等
- 后端项目：Django、Spring、微服务与身份认证
- 数学与学习资源：线性代数及常用学习网站

## 主要功能

- 响应式页面与明暗主题切换
- 中文全文搜索、搜索建议与关键词高亮
- 代码高亮、行号、复制和内容注释
- MathJax 与 KaTeX 数学公式支持
- Giscus 评论组件
- 自动生成 sitemap、canonical 和页面独立 SEO 描述
- 根目录 `robots.txt` 引导搜索引擎抓取站点

## 项目结构

```text
.
├── docs/                 # Markdown 文章及静态资源
├── overrides/            # Material 主题模板扩展
├── script/seo.py         # 页面 SEO 描述生成钩子
├── site/                 # MkDocs 生成的静态网站
├── index.html            # GitHub Pages 根页面及博客入口
├── mkdocs.yml            # 站点、导航、主题和插件配置
├── requirements.txt      # Python 依赖
└── robots.txt            # 搜索引擎抓取规则
```

## 本地运行

项目当前固定使用 MkDocs 1.5.3 和 Material for MkDocs 9.4.14。

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m mkdocs serve
```

### Linux 或 macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m mkdocs serve
```

启动后访问 `http://127.0.0.1:8000/` 预览站点。修改 Markdown 文件时，
MkDocs 会自动重新构建并刷新页面。

## 编写文章

1. 在 `docs/` 对应分类中创建或修改 Markdown 文件。
2. 在 `mkdocs.yml` 的 `nav` 中添加文章入口。
3. 本地启动预览，检查导航、代码块、公式和图片。
4. 使用严格模式构建，确认没有配置或链接错误。

```powershell
.\.venv\Scripts\python.exe -m mkdocs build --clean --strict
```

生成结果会写入 `site/`。根目录 `index.html` 会将访问者引导至
`https://ltq525.github.io/site/`。

## 部署

本项目提交生成后的 `site/` 目录，由 GitHub Pages 直接发布静态文件。

```bash
git add .
git commit -m "Update blog"
git push github master
```

推送完成后，等待 GitHub Pages 更新即可。发布前建议始终运行一次严格构建。

## SEO

构建期间，`script/seo.py` 会根据每篇 Markdown 文章的标题、目录和正文摘要，
自动生成不超过 155 个字符的独立页面描述。主题模板还会输出：

- `index, follow` 搜索引擎指令
- 页面 canonical URL
- `site/sitemap.xml`
- 根目录 `robots.txt` 中的 sitemap 地址

发布后可在 Google Search Console 中提交：

```text
https://ltq525.github.io/site/sitemap.xml
```
