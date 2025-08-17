from lxml import etree
if __name__ == '__main__':
    #实例化好一个etree对象，且将被解析的源码加载到该对象中
    tree  = etree.parse('贵州电子信息职业技术学院.html')
    # // 表示的是多个层级，可以表示从任意位置开始定位
    # 属性定位
    r = tree.xpath('//div[@class="song"]')

    #索引定位，索引是从1开始的
    r = tree .xpath('//div[@class="song"]/p[3]')
    # /text() 取文本  获取的是标签中直系的文本
    #//text()  获取文本中非直系的文本（所有的文本内容）
    r = tree.xpath('//div[@class="tang"]/div//li[5]/a/text()')[0]
    #取属性：
    # /@ttrname   ==>img/src/

    print(r)