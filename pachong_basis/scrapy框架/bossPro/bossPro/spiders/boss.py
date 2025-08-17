import scrapy
from bossPro import BossproItem

class BossSpider(scrapy.Spider):
    name = "boss"
    # allowed_domains = ["www.xxx.com"]
    start_urls = ["https://www.zhipin.com/job_detail/?query=python&city=101010100&industry=&position="]

    url = 'https://www.zhipin.com/web/geek/job?query=python&city=&page=%d'
    page_num = 2
    #回调参数接受item
    #解析次级页面
    def pare_detail(self,response):
        item = response.meta['item']

        job_desc = response.xpath('//*[@id="main"]/div[3]/div/div[2]/div[1]/div[2]//text()').extract()
        job_desc = ''.join(job_desc)
        # print(job_desc)
        item['job_desc'] = job_desc

        yield item
    #解析首页数据源码
    def parse(self, response):
        li_list = response.xpath('//*[@id="wrap"]/div[2]/div[2]/div/div[1]/div[2]/ul/li')
        for li in li_list:
            item = BossproItem

            job_name = li.xpath('./div/a/div[1]/span[1]/text()').extract_first()
            item['job_name'] = job_name
            # print(job_name)
            detail_url = 'https://www.zhipin.com/'+li.xpath('./div/a/@href').extract_first()
            #对详细页发起请求获取详情页面的源码数据
            #手动请求的发送
            #请求传参：meta={},可以将meta字典传递给请求对应的回调函数
            yield scrapy.Request(detail_url,callback=self.pare_detail,meta={'item':item})

        #进行分页操作
        if self.page_num <= 3:
            new_url = format(self.url%self.page_num)
            self.page_num += 1

            yield scrapy.Request(new_url,callback=self.parse)





