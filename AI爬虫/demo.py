import asyncio # 导入 asyncio 库，用于异步编程
from crawl4ai import AsyncWebCrawler # 从 crawl4ai 库导入异步网页爬虫类 AsyncWebCrawler
from crawl4ai.async_configs import BrowserConfig, CrawlerRunConfig, CacheMode # 从 crawl4ai.async_configs 导入配置类

async def main():
    # 浏览器配置
    browser_config = BrowserConfig(verbose=True) # 创建 BrowserConfig 实例，并启用详细输出

    # 爬虫运行配置
    run_config = CrawlerRunConfig(
        # 内容过滤
        word_count_threshold=10, # 设置内容字数阈值，低于此字数的内容将被过滤
        excluded_tags=['form', 'header'], # 排除指定的 HTML 标签，如表单和页眉
        exclude_external_links=True, # 排除外部链接，只抓取内部链接

        # 内容处理
        process_iframes=True, # 处理 iframe 中的内容
        remove_overlay_elements=True, # 移除覆盖在页面上的元素，如弹窗

        # 缓存控制
        cache_mode=CacheMode.ENABLED  # 启用缓存模式，如果可用则使用缓存
    )

    # 创建并运行异步网页爬虫
    async with AsyncWebCrawler(config=browser_config) as crawler: # 使用 async with 语句创建 AsyncWebCrawler 实例
        result = await crawler.arun(
            url="https://www.xiaohongshu.com/explore", # 指定要抓取的 URL
            config=run_config # 应用爬虫运行配置
        )

        # 处理爬取结果
        if result.success: # 如果爬取成功
            # 打印清理后的内容
            print("内容:", result.markdown[:500])  # 打印前 500 个字符的 Markdown 格式内容

            # 处理图片
            for image in result.media["images"]: # 遍历结果中的所有图片
                print(f"找到图片: {image['src']}") # 打印图片的 src 属性（图片链接）

            # 处理链接
            for link in result.links["internal"]: # 遍历结果中的所有内部链接
                print(f"内部链接: {link['href']}") # 打印链接的 href 属性（链接地址）

        else: # 如果爬取失败
            print(f"爬取失败: {result.error_message}") # 打印错误信息

if __name__ == "__main__":
    asyncio.run(main()) # 运行主函数