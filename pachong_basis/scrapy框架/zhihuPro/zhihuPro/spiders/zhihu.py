import scrapy
from zhihuPro.items import ZhihuproItem


class ZhihuSpider(scrapy.Spider):
    name = "zhihu"
    # allowed_domains = ["www.xxx.com"]
    start_urls = ["https://mzt.guizhou.gov.cn/zfxxgk/fdzdgknr/lzyj/zcwj_5621015/index_1.html"]

    # def parse(self, response):
    #
    #     # print(response)
    #     #解析名称和网址
    #     div_list = response.xpath('//div[@class="scroll_main ScrollStyle"]/div[2]/ul/li')
    #     # print(div_list)
    #     all_data = []   #存储所有解析到的数据
    #     for div in div_list:
    #         #xpath返回的是列表，但是列表元素一定是selector类型对象
    #         #extract可以将selector对象中data参数存储的字符串提取出来
    #         # author = div.xpath('./a/@title')[0].extract()
    #         author = div.xpath('./a/@title').extract_first()
    #         # author = ''.join(author)
    #         #列表调用了extract之后，这表示将列表中每一个selector对象中data对应的字符串提取出来
    #         content = div.xpath('./a/@href').extract()
    #         content = ''.join(content)
    #         # print(author,content)
    #         # break
    #         dic = {
    #             'author':author,
    #             'content':content
    #         }
    #         all_data.append(dic)    #把dic数据添加到列表all_data中
    #     # pass .extract_first()
    #     return all_data
    def parse(self, response):

        # print(response)

        #解析名称和网址
        div_list = response.xpath('//div[@class="scroll_main ScrollStyle"]/div[2]/ul/li')
        # print(div_list)
        all_data = []   #存储所有解析到的数据
        for div in div_list:
            #xpath返回的是列表，但是列表元素一定是selector类型对象
            #extract可以将selector对象中data参数存储的字符串提取出来
            # author = div.xpath('./a/@title')[0].extract()
            author = div.xpath('./a/@title').extract_first()
            # author = ''.join(author)
            #列表调用了extract之后，这表示将列表中每一个selector对象中data对应的字符串提取出来
            content = div.xpath('./a/@href').extract()
            content = ''.join(content)

            item = ZhihuproItem()
            item['author'] = author
            item['content'] = content
            yield  item     #将itme提交给了管道
