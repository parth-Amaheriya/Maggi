

import requests
from lxml import html
import json

def parse_value(v):
    if  not v or v == "-" :
        return None
    elif v.endswith("%"):
        return v
    try:
        return float(v)
    except ValueError:
        return v
    
def get_nutrition_data(url):
    try:
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }

        page=requests.get(url, headers=headers)
        print(page.status_code)

        tree=html.fromstring(page.content)

        table=tree.xpath("//div[@class='mg-freeze-table__main']//table[@id]")
        if not table:
            return {}

        table=table[0]
        
        headers_text=table.xpath(".//thead//tr//th/text()")
        headers_text=[h.strip() for h in headers_text if h.strip()]

        data={}

        rows=table.xpath(".//tbody//tr")
        for row in rows:
            cols=row.xpath(".//td")            

            key=cols[0].xpath("normalize-space(./text())").strip("-")

            values = [parse_value(col.xpath("normalize-space(./text())")) for col in cols[1:]]        

            data[key]=dict(zip(headers_text, values))

        return data
    
    except Exception as e:
        print(f"Error occurred: {e}")
        return {}


if __name__ == "__main__":
    url="https://www.maggi.in/en/product/maggi-2-minute-noodles/"
    data=get_nutrition_data(url)

    with open("nutrition_data.json", "w") as f:
        json.dump(data, f, indent=4)
    



