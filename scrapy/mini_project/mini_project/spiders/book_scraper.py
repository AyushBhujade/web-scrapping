import scrapy
from mini_project.items import MiniProjectItem

class BookScraperSpider(scrapy.Spider):
    name = "book_scraper"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]

    def parse(self, response):
        books=response.css('article.product_pod')
        for book in books:
            item=MiniProjectItem()
            item['title']=book.css('h3 a::text').get()
            item['price']=book.css('div.product_price p.price_color::text').get()
            item['rating']=book.css('p.star-rating::attr(class)').get()
            
            yield item