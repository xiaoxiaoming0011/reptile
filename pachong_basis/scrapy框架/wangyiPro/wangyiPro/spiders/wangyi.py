import scrapy
from selenium import webdriver
from wangyiPro.items import WangyiproItem
class WangyiSpider(scrapy.Spider):
    name = "wangyi"
    # allowed_domains = ["www.xxx.com"]
    start_urls = ["https://news.163.com/"]
    models_urls = [] #存储五大板块对应的url详情页
    #实例化一个浏览器对象
    def __init__(self):
        self.bro = webdriver.Chrome(executable_path='E:/pycharm-professional-2022.2.3/xiangmu/pachong_basis/scrapy框架/chromedriver')
    #解析五大板块详情页的url
    def parse(self, response):
        li_list = response.xpath('//*[@id="index2016_wrap"]/div[3]/div[2]/div[2]/div[2]/div/ul/li')
        alist = [2,3,4,5]
        for index in alist:
            model_url = li_list[index].xpath('./a/@href').extract_first()
            self.models_urls.append(model_url)
        print(self.models_urls)
        #依次对每一个板块对应的页面进行请求
        for url in self.models_urls:

            yield scrapy.Request(url,callback=self.parse_model)
    # 每个板块对应的新闻标题相关的内容都是动态加载
    def parse_model(self,response):
        #解析每一个板块页面中对应新闻的标题的新闻详情页的url
        div_list = response.xpath('/html/body/div/div[3]/div[3]/div[1]/div[1]/div/ul/li/div/div')
        for div in div_list:
            title = div.xpath('./div/div[1]/h3/a/text()').extract_first()
            new_detail_url = div.xpath('./div/div[1]/h3/a/@href').extract_first()

            item = WangyiproItem()
            item['title'] = title

            #对新闻页面的详情页的url发起请求
            yield scrapy.Request(url=new_detail_url,callback=self.parse_detail,meta={'item':item})
    def parse_detail(self,response):#解析新闻内容
        content = response.xpath('//*[@id="content"]/div[2]//text()').extract()
        content = ''.join(content)
        item =  response.meta['item']
        item['content'] = content

        yield item

    def closed(self,spider):
        self.bro.quit()






