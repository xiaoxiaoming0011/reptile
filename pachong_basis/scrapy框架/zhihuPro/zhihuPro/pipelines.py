# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
# import pymysql

class ZhihuproPipeline:
    fp = None
    #重写父类的一个方法：该方法只在开始爬虫的时候被调用一次
    def open_spider(self,spider):
        print('开始爬虫............')
        self.fp = open('./zhihu00.csv','w',encoding='utf-8')

    #专门用来处理itme类型对象的
    #该方法接受爬虫文件提交过来的itme对象
    #该方法每接受到一个itme就会被调用一次
    def process_item(self, item, spider):
        author = item['author']
        content = item['content']

        self.fp.write(author+':'+content+'\n')

        return item

    def close_spider(self,spider):
        print('结束爬虫')
        self.fp.close()



#管道文件中一个管道类对应将一组数据存储到一个平台或者载体中
# class mysqlPikeLine:
#     def process_itme(self,item,spider):

