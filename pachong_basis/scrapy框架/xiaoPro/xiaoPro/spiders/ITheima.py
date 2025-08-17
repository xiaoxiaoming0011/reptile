import scrapy


class ItheimaSpider(scrapy.Spider):
    name = "ITheima"
    # allowed_domains = ["www.xxx.com"]
    start_urls = ["https://bbs.itheima.com/forum-425-1.html"]
    #生成一个通用的url模板(不可变)
    url = 'https://bbs.itheima.com/forum-425-%d.html'
    page_num = 2


    def parse(self, response):
        # pass
        li_list = response.xpath('//table[@id="threadlisttableid"]/tbody')
        for tbody in li_list:
            name = tbody.xpath('./tr/th/a/text()').extract_first()
            print(name)

        if self.page_num <= 7:
            new_url = format(self.url%self.page_num)
            self.page_num += 1
            #手动请求发送:callback回调函数是专门用作与数据解析
            yield scrapy.Request(url=new_url,callback=self.parse)