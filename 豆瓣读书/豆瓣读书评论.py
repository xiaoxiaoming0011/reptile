import requests
from lxml import etree
import pandas as pd
from time import sleep
import random
from typing import Dict, List
import logging

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


class DoubanBookReviewCrawler:
    def __init__(self):
        self.headers = {
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
        }
        self.cookies = {
            "bid": "ZsduvvoyKL8",
            "push_noty_num": "0",
            "push_doumail_num": "0",
            "ll": "\"118347\"",
            "dbcl2": "\"241506399:vCs/O2pna5g\"",
            "ap_v": "0,6.0",
            "ck": "itDC",
            "frodotk_db": "\"0e6fd48a8ed78f1f2b4f7d9fac86ad5d\""
        }
        self.data: List[Dict] = []

    def get_page(self, url: str, page: int) -> str:
        """获取页面内容"""
        try:
            params = {
                "sort": "hotest",
                "start": page
            }
            response = requests.get(
                url,
                headers=self.headers,
                cookies=self.cookies,
                params=params,
                timeout=10
            )
            response.raise_for_status()
            return response.text
        except Exception as e:
            logging.error(f"获取页面失败: {e}")
            return ""

    def parse_review(self, cid) -> Dict:
        """解析单条评论数据"""
        return {
            "用户主页链接": "".join(cid.xpath('./div/header/a/@href')),
            "用户头像图片": "".join(cid.xpath('./div/header/a/img/@src')),
            "用户名称": "".join(cid.xpath('./div/header/a[2]/text()')).strip(),
            "用户推荐度": "".join(cid.xpath('./div/header/span[1]/@title')),
            "评论时间": "".join(cid.xpath('./div/header/span[2]/text()')).strip(),
            "评论链接": "".join(cid.xpath('./div/div/h2/a/@href')),
            "评论标题": "".join(cid.xpath('./div/div/h2/a/text()')).strip(),
            "评论内容": "".join(cid.xpath('./div/div/div/div//text()')).strip()
        }

    def crawl(self, url: str, start: int = 0, end: int = 200) -> None:
        """爬取评论数据"""
        for i in range(start, end + 1, 20):
            logging.info(f"正在爬取第 {i // 20 + 1} 页")

            html = self.get_page(url, i)
            if not html:
                continue

            tree = etree.HTML(html)
            reviews = tree.xpath('//div[@class="review-list  "]/div')

            for review in reviews:
                review_data = self.parse_review(review)
                if review_data["用户名称"]:  # 过滤无效数据
                    self.data.append(review_data)

            # 随机延迟,防止被封
            sleep(random.uniform(1, 3))

    def save_data(self, filename: str = "豆瓣读书评论.csv") -> None:
        """保存数据到Excel"""
        try:
            df = pd.DataFrame(self.data)
            df.to_csv(filename, index=False)
            logging.info(f"数据已保存到 '{filename}'")
        except Exception as e:
            logging.error(f"保存数据失败: {e}")


def main():
    crawler = DoubanBookReviewCrawler()
    url = "https://book.douban.com/subject/1007305/reviews"
    crawler.crawl(url)
    crawler.save_data()


if __name__ == "__main__":
    main()