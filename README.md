# Book Scraper 说明

## 项目简介
本项目是一个基于Scrapy框架的简单爬虫，用于爬取目标网站`http://books.toscrape.com/`上的所有图书信息，包括图书名称、价格和评分，并实现自动翻页功能，最终将爬取的数据保存为CSV格式文件。


## 环境要求
- Python 3.11
- Scrapy框架


## 项目结构
```
booktutorial/
├── booktutorial/
│   ├── spiders/
│   │   ├── __init__.py
│   │   └── books.py        # 爬虫文件
│   ├── __init__.py
│   ├── items.py            # 定义爬取的数据结构
│   ├── middlewares.py      # 中间件
│   ├── pipelines.py        # 数据处理管道
└── └── settings.py         # 项目配置文件
```


## 核心功能说明
1. **数据爬取字段**：
   - 图书名称（name）：从页面中提取图书标题
   - 价格（price）：提取价格并去除货币符号
   - 评分（score）：提取星级文本并转换为数字（1-5）

2. **自动翻页**：
   - 通过解析页面中的"下一页"链接，动态生成下一页请求
   - 递归调用解析函数，直至爬取完所有页面

3. **配置**：
   - `settings.py`中设置`CONCURRENT_REQUESTS_PER_DOMAIN = 1`和`DOWNLOAD_DELAY = 1`，避免对目标网站造成过大压力
   - 遵循`robots.txt`规则，`ROBOTSTXT_OBEY = True`


## 爬虫过程
1. 进入项目根目录
2. 运行爬虫命令并指定CSV输出文件：
   ```bash
   scrapy crawl books -o output_books.csv
   ```
3. 爬取完成目录下会生成`output_books.csv`文件
