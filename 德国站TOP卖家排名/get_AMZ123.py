import os
import requests
from lxml import etree
import pandas as pd

def get_AMZ123(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'
    }
    response = requests.get(url, headers=headers).text
    tree = etree.HTML(response)
    div_list = tree.xpath('//div[@class="seller-table-body"]/div')
    data = []

    for div in div_list:
        store_names = div.xpath('.//button/p/text()')
        if len(store_names) == 2:
            store_name, company_name = store_names
        else:
            store_name = store_names[0] if store_names else ""
            company_name = ""
        
        country = div.xpath('.//div[@class="text-center w-[115px]"]/text()')
        feedback_30d = div.xpath('.//div[@class="text-end w-[130px]"]/text()')
        feedback_90d = div.xpath('.//div[@class="text-end w-[130px]"]/following-sibling::div[1]/text()')
        feedback_12m = div.xpath('.//div[@class="text-end w-[130px]"]/following-sibling::div[2]/text()')
        feedback_all = div.xpath('.//div[@class="text-end w-[130px]"]/following-sibling::div[3]/text()')
        update_time = div.xpath('.//div[@class="grow text-[#212529] pl-[30px]"]/text()')
        print(store_names,company_name,country,feedback_30d,feedback_90d,feedback_12m,update_time)
        # 跳过无效数据的条目
        if not store_names or store_names == ['国家'] or feedback_30d == ['30天反馈'] or update_time == []:
            continue
        
        data.append({
            "店铺名称": store_name,
            "公司名称": company_name,
            "国家": country[0] if country else "",
            "30天反馈": feedback_30d[0] if feedback_30d else "",
            "90天反馈": feedback_90d[0] if feedback_90d else "",
            "12个月反馈": feedback_12m[0] if feedback_12m else "",
            "全部反馈": feedback_all[0] if feedback_all else "",
            "更新时间": update_time[0] if update_time else ""
        })

    return data

if __name__ == '__main__':
    all_data = []
    for page in range(1, 11):
        url = f'https://www.amz123.com/deseller-{page}'
        page_data = get_AMZ123(url)
        all_data.extend(page_data)
    
    # 确保目录存在
    os.makedirs('data', exist_ok=True)
    file_path = os.path.join('data', 'AMZ123.xlsx')

    df = pd.DataFrame(all_data)
    df.to_excel(file_path, index=False)
    print(f"数据已保存到 {file_path}")
