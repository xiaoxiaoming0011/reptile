import scrapy


class TcSpider(scrapy.Spider):
    name = "tc"
    # allowed_domains = ["www.xxx.com"]
    start_urls = ["https://gy.58.com/sou/?key=%E5%89%8D%E7%AB%AF%E5%BC%80%E5%8F%91&classpolicy=uuid_Biycb2drP6TjxQSCwzTC6rPefmFt2y3t%2Cclassify_B&search_uuid=Biycb2drP6TjxQSCwzTC6rPefmFt2y3t&search_type=history"]

    def parse(self, response):
        #字符串
        # content = response.text
        #二进制数据
        # content = response.body
        span = response.xpath('//div[@id="filter"]/div/a/span')[0]
        print( '==============')
        print(span.extract())
        # print('你好世界')
        # pass
