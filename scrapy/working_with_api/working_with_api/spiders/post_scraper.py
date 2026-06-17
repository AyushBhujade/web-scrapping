import scrapy
from working_with_api.items import WorkingWithApiItem

class PostScraperSpider(scrapy.Spider):
    name = "post_scraper"
    allowed_domains = ["jsonplaceholder.typicode.com"]
    #start_urls = ["https://jsonplaceholder.typicode.com/posts"]

    def start_request(self):
        yield scrapy.Request(
            url='https://jsonplaceholder.typicode.com/posts',
            headers={'user-Agent':'Mozilla/5.0'},
            callback=self.parse,
            
        )
    def parse(self, response):
        data=response.json()
        for post in data:
            items=WorkingWithApiItem()
            items['user_id']=post['userId']
            items['id']=post['id']
            items['title']=post['title']
            items['body']=post['body']
            
            yield items
