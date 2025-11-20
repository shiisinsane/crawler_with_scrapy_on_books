import scrapy
from booktutorial.items import BooktutorialItem

class QuotesSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["http://books.toscrape.com/"]

    def parse(self, response):
        # 定位书目
        book_items = response.css('article.product_pod')
        for book in book_items:
            item = BooktutorialItem()
            name = book.css('h3 a::attr(title)').extract_first()
            price = book.css('.product_price .price_color::text').extract_first()
            score = book.css('p.star-rating::attr(class)').extract_first()

            # 对price做字符串切片处理
            price = price[1:]

            # 对score做字符串切片处理，提取星级
            score = score[12:]
            # 把星级字符串映射成数字
            score_dict = {
                'One':1,
                'Two':2,
                'Three':3,
                'Four':4,
                'Five':5
            }
            score = score_dict[score]

            item['name'] = name
            item['price'] = price
            item['score'] = score

            yield item  # 通过 yield 方式传递给pipline


        # 翻页
        next = response.css('.pager .next a::attr(href)').extract_first()
        next_url = response.urljoin(next)
        yield scrapy.Request(url=next_url, callback=self.parse)

        # 在shell中用scrapy crawl books -o output_books.csv存储数据到output_books.csv