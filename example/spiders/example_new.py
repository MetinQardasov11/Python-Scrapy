import scrapy
from example.items import ExampleItem
from scrapy import Request
from urllib.parse import urljoin


class ExampleNewSpider(scrapy.Spider):
    name = "example_new"
    allowed_domains = ["www.tripadvisor.com"]
    start_urls = [
        "https://www.tripadvisor.com/Restaurants-g295424-Dubai_Emirate_of_Dubai.html"
    ]
    
    def start_requests(self):
        headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Sec-Fetch-User": "?1"
    }
        for url in self.start_urls:
            yield scrapy.Request(url=url, headers=headers, callback=self.parse)

    def parse(self, response):
        for href in response.xpath('//div[@class="title"]/a[@class="property_title"]/@href'):
            url = urljoin(response.url, href.extract())
            yield Request(url, callback=self.parse_page)

        next_page = response.xpath('//a[contains(@class, "next")]/@href')
        if next_page:
            next_page_url = urljoin(response.url, next_page.extract_first())
            yield Request(next_page_url, callback=self.parse)

    def parse_page(self, response):
        item = ExampleItem()

        item["restaurant_name"] = response.xpath('//h1/text()').get()
        item["address"] = response.xpath('//span[contains(@class,"detailLinkText")]/text()').get()
        item["city"] = response.xpath('//span[@class="extended-address"]/text()').get()
        item["state"] = response.xpath('//span[@class="locality"]/text()').get()
        item["country"] = response.xpath('//span[@class="country-name"]/text()').get()
        item["phone_number"] = response.xpath('//span[contains(@class,"mobile")]/text()').get()
        item["kitchen_type"] = response.xpath('//div[@class="header_links"]/a/text()').get()
        item["rating"] = response.xpath('//span[contains(@class,"ZDEqb")]/text()').get()

        item["comment_title"] = response.xpath('(//div[contains(@class,"review-container")]//span[@class="noQuotes"]/text())[1]').get()
        item["comment_content"] = response.xpath('(//div[contains(@class,"review-container")]//p[@class="partial_entry"]/text())[1]').get()

        yield item