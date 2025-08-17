import scrapy
from scrapy_movie.items import ScrapyMovieItem


class MvSpider(scrapy.Spider):
    name = "mv"
    # allowed_domains = ["https://dydytt.net"]
    start_urls = ["https://dydytt.net/html/gndy/china/index.html"]

    def parse(self, response):
        # 要第一页的名字 和 第二页的图片
        a_list = response.xpath('//div[@class="co_content8"]//tr[2]//a[2]')
        for a in a_list:
            # 获取第一页的name  和 要点击的链接
            name = a.xpath('./text()').extract_first()
            href = a.xpath('./@href').extract_first()
            # 第二页的地址是
            url = 'https://dydytt.net' + href

            # print(name, url)

            #       对第二页的链接发起访问

            yield scrapy.Request(url=url, callback=self.parse_second, meta={'name': name})

    def parse_second(self, response):
        # 如果拿不到数据的情况下一定要检查你的xpath语法是否正确
        src = response.xpath('//div[@id="Zoom"]//img/@src').extract_first()
        name = response.meta['name']
        # print(src)
        movie = ScrapyMovieItem(src=src, name=name)

        yield movie
