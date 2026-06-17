import scrapy


class QuoteSpider(scrapy.Spider):
    name = "quote"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]

    def parse(self, response):
        print('response :',response)
        print('response status :',response.status)
        print('response header :',response.headers)
        
        # view page content
        #print('response content=',response.text)
        
        # page title
        print("page title: ",response.css('title::text').get())
        
        # all the qoute
        quote_boxes=response.css("div.quote")
        data=[]
        for box in quote_boxes:
            text=box.css('span.text::text').get()
            author_name=box.css('small.author::text').get()
            tags=box.css('div.tags a.tag::text').getall()
            
            yield {
            'quote': text,
            'author_name': author_name,
            'tags': tags
            }