import scrapy
import pandas as pd


class QczjSpider(scrapy.Spider):
    name = "qczj"
    # allowed_domains = ["www.xxx.com"]
    start_urls = ["https://www.autohome.com.cn/price"]
    list_data = []

    def parse(self, response):
        li_list = response.xpath('//*[@id="app"]/div/div[2]/main/div[2]/div[2]/div/div/div/ul/li')
        # print(li_list)
        for li in li_list:
            name = li.xpath('./div[2]/a/text()').extract_first()
            href =li.xpath('./div[2]/a/@href').extract_first()
            span = li.xpath('./div[2]/p[1]/text()').extract_first()
            img = 'https:' + li.xpath('./div[1]/img/@src').extract_first()

            data = {
                'name': name,
                'href': href,
                'span': span,
                'img': img
            }
            self.list_data.append(data)

    def closed(self, reason):
        df = pd.DataFrame(self.list_data)
        df.to_excel('./qczj_data.xlsx', index=False)