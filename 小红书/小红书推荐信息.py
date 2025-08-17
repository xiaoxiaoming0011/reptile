import json
import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    async with AsyncWebCrawler() as crawler:
        # 定义要抓取的 URL
        url = "https://www.xiaohongshu.com/explore"
        #向目标链接发送请求并获取结果
        result = await crawler.arun(url=url)

        # 返回内容转换为 JSON 格式
        json_data= result.module_dump_json()
        print('获取的数据为：',json_data)
        # 将 JSON 数据写入文件
        with open('xiaohongshu_data.json', 'w', encoding='utf-8') as f:
            f.write(json_data)

        data_list = json.loads(json_data)
        for i in data_list['media']['images']:
            print('图片链接为：', i)

if __name__ == "__main__":
    asyncio.run(main())  # 运行主函数
