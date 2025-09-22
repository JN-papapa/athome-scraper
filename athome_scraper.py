

import requests
from bs4 import BeautifulSoup
import sys
import csv

def scrape_athome(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        properties = []
        buildings = soup.select('div.p-property--building')

        for building in buildings:
            building_name_element = building.select_one('h2.p-property__title--building')
            building_name = building_name_element.text.strip() if building_name_element else 'N/A'
            
            address_element = building.select_one('dl.p-property__information-hint dd strong')
            address = address_element.text.strip() if address_element else 'N/A'

            rooms = building.select('div.p-property__room--detailbox')
            for room in rooms:
                price_element = room.select_one('b.p-property__information-rent')
                price = price_element.text.strip() + "万円" if price_element else 'N/A'

                link_element = room.select_one('.p-property__room--detail-information > a')
                link = 'https://www.athome.co.jp' + link_element['href'] if link_element and link_element.has_attr('href') else 'N/A'
                
                room_number_element = room.select_one('.p-property__room-number')
                room_number = room_number_element.text.strip() if room_number_element else ''

                full_name = f"{building_name} {room_number}".strip()

                properties.append({
                    'name': full_name,
                    'price': price,
                    'address': address,
                    'link': link
                })
            
        return properties

    except requests.exceptions.RequestException as e:
        print(f"URLの取得中にエラーが発生しました: {e}")
        return None

def save_to_csv(properties, filename):
    if not properties:
        return
    
    keys = properties[0].keys()
    with open(filename, 'w', newline='', encoding='utf-8') as output_file:
        dict_writer = csv.DictWriter(output_file, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(properties)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("使い方: python3 athome_scraper.py <URL> [出力ファイル名.csv]")
        print("例: python3 athome_scraper.py https://www.athome.co.jp/chintai/tokyo/list/ output.csv")
        sys.exit(1)

    target_url = sys.argv[1]
    
    scraped_data = scrape_athome(target_url)
    
    if scraped_data:
        print(f"{len(scraped_data)}件の物件情報を取得しました。")
        
        if len(sys.argv) > 2:
            output_filename = sys.argv[2]
            save_to_csv(scraped_data, output_filename)
            print(f"'{output_filename}'に保存しました。")
        else:
            for prop in scraped_data:
                print(f"物件名: {prop['name']}")
                print(f"価格: {prop['price']}")
                print(f"所在地: {prop['address']}")
                print(f"リンク: {prop['link']}")
                print("-" * 20)
    else:
        print("物件情報が取得できませんでした。サイトの構造が変更された可能性があります。")


