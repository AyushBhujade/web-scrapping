import scrapy
from quotes_scraper.items import QuotesScraperItem

class PipelineSpider(scrapy.Spider):
    name = "pipeline"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]

    def parse(self, response):
        quote_boxes=response.css("div.quote")
        for box in quote_boxes:
            items=QuotesScraperItem()
            items['text']=box.css('span.text::text').get()
            items['author']=box.css('small.author::text').get()
            items['tags']=box.css('div.tags a.tag::text').getall()
            yield items
            
        next_page=response.css('li.next a::attr(href)').get()
        if next_page:
            yield response.follow(next_page,callback=self.parse)
        
