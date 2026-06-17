import scrapy


class CustonSpiderSpider(scrapy.Spider):
    name = "custom_spider"
    allowed_domains = ["quotes.toscrape.com"]
    
    custom_settings={
        'DOWNLOAD_DELAY':2,
        'CONCURRENT_REQUESTS':1,
        'FEDD_URI':'output/quotes.josn',
        'FEED_FORMAT':'json',
        'FEED_EXPORT_ENCODING':'utf-8',
        'LOG_LEVEL':'INFO'
    }
    start_urls = ["https://quotes.toscrape.com/"]

    def parse(self, response):
        
        quote_boxes=response.css("div.quote")
        for box in quote_boxes:
            text=box.css('span.text::text').get()
            author_name=box.css('small.author::text').get()
            tags=box.css('div.tags a.tag::text').getall()
            
            yield {
            'quote': text,
            'author_name': author_name,
            'tags': tags
            }
        next_page=response.css('li.next a::attr(href)').get()
        if next_page:
            yield response.follow(next_page,callback=self.parse)
