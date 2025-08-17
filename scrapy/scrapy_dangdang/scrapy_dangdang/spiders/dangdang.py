import scrapy
from scrapy_dangdang.items import ScrapyDangdangItem


class DangdangSpider(scrapy.Spider):
    name = "dangdang"
    # allowed_domains = ["www.xxx.com"]
    start_urls = ["https://category.dangdang.com/cp01.01.02.00.00.00.html"]

    base_url = 'https://category.dangdang.com/pg'
    page = 1

    def parse(self, response):
        # pipelines 下载数据
        # items       定义数据结构
        li_list = response.xpath('//ul[@id="component_59"]/li')
        # print(li_list)
        for li in li_list:
            # print(li)
            # 第一张的标签和其他的图片的标签是不一样的
            src = 'http:' + li.xpath('./a/img/@data-original | ./a/img/@src').extract_first()
            name = li.xpath('./a/img/@alt').extract_first()
            price = li.xpath('.//p[@class="price"]/span[1]/text()').extract_first()
            print(src, name, price)

            book = ScrapyDangdangItem(src=src, name=name, price=price)

            # 获取一个book就交给pipelines
            yield book

        # 每一页的爬取业务逻辑全部都是一样的，所以我们需要将执行的那个页的请求再次调用parse方法就可以了
        #   https://category.dangdang.com/pg2-cp01.01.02.00.00.00.html
        #   https://category.dangdang.com/pg3-cp01.01.02.00.00.00.html

        if self.page < 100:
            self.page = self.page + 1

            url = self.base_url + str(self.page) + '-cp01.01.02.00.00.00.html'

            # 怎么去调用parse方法
            # scrapy.Request就是scrpay的get请求
            # url 就是请求地址
            # callback是你要执行的那个函数  注意不要加（）
            yield scrapy.Request(url=url, callback=self.parse)
