import scrapy
from imgPro.items import ImgproItem


class ImgSpider(scrapy.Spider):
    name = "img"
    # allowed_domains = ["www.xxx.com"]
    start_urls = ["https://sc.chinaz.com/tupian/"]

    def parse(self, response):
        # print(response)
        div_list = response.xpath('/html/body/div[3]/div[2]/div')
        # print(div_list)
        for div in div_list:
            #注意：使用伪属性
            src = 'https:' + div.xpath('./img/@data-original').extract_first()
            print(src)
            item = ImgproItem()
            item['src'] = src

            yield item







