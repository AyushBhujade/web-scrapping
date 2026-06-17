# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class WorkingWithApiItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
    user_id=scrapy.Field()
    id=scrapy.Field()
    body=scrapy.Field()
    title=scrapy.Field()
