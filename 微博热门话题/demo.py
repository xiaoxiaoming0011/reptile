import requests
import json
from time import sleep


class WeiboScraper:
    def __init__(self):
        self.headers = {
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
        }
        # Important: Replace these with your own cookies or use a login mechanism
        self.cookies = {
            "UOR": "cn.bing.com,d.weibo.com,cn.bing.com",
            "SINAGLOBAL": "4054626409352.7197.1750834666822",
            # ... (other cookies)
        }
        self.base_url = "https://weibo.com/ajax/feed/hottimeline"
        self.max_id_str = "0"  # Initial value for pagination
        self.request_delay = 2  # Seconds between requests to avoid rate limiting

    def make_request(self):
        params = {
            "refresh": "2",
            "group_id": "102803600343",
            "containerid": "102803_ctg1_600343_-_ctg1_600343",
            "extparam": "discover|new_feed",
            "max_id": self.max_id_str,
            "count": "10"
        }

        try:
            response = requests.get(
                self.base_url,
                headers=self.headers,
                cookies=self.cookies,
                params=params,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            return None

    def parse_post(self, post):
        """Parse individual post data"""
        user = post.get('user', {})
        counters = user.get('status_total_counter', {})

        # Handle gender
        sex = user.get('gender')
        gender = '女' if sex == 'f' else '男' if sex == 'm' else '未知'

        # Handle images
        pic_ids = post.get('pic_ids', [])
        image_urls = [
            f"https://wx4.sinaimg.cn/wap180/{pic_id}.jpg"
            for pic_id in pic_ids
        ]

        return {
            '昵称': user.get('screen_name', '未知'),
            '头像': user.get('profile_image_url', ''),
            '地区': post.get('region_name', '未知').replace('来自', ''),
            '发布内容': post.get('text_raw', '没有内容'),
            '性别': gender,
            '图片地址': image_urls,
            '评论数': counters.get('comment_cnt', 0),
            '转贴': counters.get('repost_cnt', 0),
            '喜欢': counters.get('like_cnt', 0),
            '总计CNT': counters.get('total_cnt', 0)
        }

    def scrape(self, max_pages=5, output_file='weibo_data.json'):
        all_posts = []
        pages_scraped = 0

        while pages_scraped < max_pages:
            json_data = self.make_request()
            if not json_data:
                break

            # Validate response structure
            if 'statuses' not in json_data:
                print("Unexpected API response - missing 'statuses'")
                break

            # Process posts
            for post in json_data['statuses']:
                parsed_post = self.parse_post(post)
                all_posts.append(parsed_post)
                print(parsed_post)  # Print to console

            # Update pagination
            if 'max_id_str' in json_data and json_data['max_id_str']:
                self.max_id_str = json_data['max_id_str']
            else:
                break  # No more pages

            pages_scraped += 1
            sleep(self.request_delay)  # Be polite to the server

        # Save to file
        if all_posts:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(all_posts, f, ensure_ascii=False, indent=2)
            print(f"\nSuccessfully saved {len(all_posts)} posts to {output_file}")

        return all_posts


if __name__ == "__main__":
    scraper = WeiboScraper()

    # Customize these parameters:
    scraper.scrape(
        max_pages=3,  # Number of pages to scrape
        output_file='weibo_posts.json'  # Output filename
    )