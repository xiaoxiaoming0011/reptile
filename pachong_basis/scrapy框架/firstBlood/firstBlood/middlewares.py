# Define here the models for your spider middleware
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/spider-middleware.html

from scrapy import signals

# useful for handling different item types with a single interface
from itemadapter import is_item, ItemAdapter
from scrapy.http import HtmlResponse
from scrapy import signals

from time import sleep

class FirstbloodDownloaderMiddleware:
    # Not all methods need to be defined. If a method is not defined,
    # scrapy acts as if the downloader middleware does not modify the
    # passed objects.

    def process_request(self, request, spider):
        # Called for each request that goes through the downloader
        # middleware.

        # Must either:
        # - return None: continue processing this request
        # - or return a Response object
        # - or return a Request object
        # - or raise IgnoreRequest: process_exception() methods of
        #   installed downloader middleware will be called
        return None
    #通过该方法拦截五大板块对应的响应对象，进行篡改
    def process_response(self, request, response, spider):
        bro = spider.bro #获取了在爬虫类中定义的浏览器对象
    #挑选出指定的响应对象进行篡改
    #通过url指定request
    #通过request指定response
        if request.url in spider.models_urls:
            bro.get(request.url) #五个板块对应的url发起请求
            sleep(2)
            page_text = bro.page_source #包含了动态加载的新闻数据
            #response    #五大板块对应的响应对象
            # #针对定位到的哪些response进行篡改
            # #实例化一个新的影响对象（符合需求：包含动态加载出新闻数据）替代原来旧的响应对象
            #如何获取动态加载出的新闻数据  #基于selenium便捷的获取动态加载数据
            HtmlResponse(url=request.url,body=page_text,encoding='utf-8',request=request)
        else:
            return response
            #response   #其他请求对应的响应对象
        return response

    def process_exception(self, request, exception, spider):
        # Called when a download handler or a process_request()
        # (from other downloader middleware) raises an exception.

        # Must either:
        # - return None: continue processing this exception
        # - return a Response object: stops process_exception() chain
        # - return a Request object: stops process_exception() chain
        pass

    # def spider_opened(self, spider):
    #     spider.logger.info("Spider opened: %s" % spider.name)
