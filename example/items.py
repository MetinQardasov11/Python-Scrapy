# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class ExampleItem(scrapy.Item):
    restaurant_name = scrapy.Field()
    address = scrapy.Field()
    country = scrapy.Field()
    state = scrapy.Field()
    city = scrapy.Field()
    phone_number = scrapy.Field()
    kitchen_type = scrapy.Field()
    rating = scrapy.Field()
    comment_title = scrapy.Field()
    comment_content = scrapy.Field()
    
