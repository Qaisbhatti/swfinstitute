import json
import requests

def one_category(regions, page_count):
    print(regions, page_count)

    for count in range(page_count):

        headers = {
            'accept': '*/*',
            'accept-language': 'en-US,en;q=0.9',
            'content-type': 'application/json',
            'origin': 'https://www.swfinstitute.org',
            'priority': 'u=1, i',
            'referer': 'https://www.swfinstitute.org/',
            'sec-ch-ua': '"Google Chrome";v="129", "Not=A?Brand";v="8", "Chromium";v="129"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-site',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36',
        }

        params = {
            'page': f'{count}',
        }

        response = requests.get(f'https://v2.swfinstitute.org/api/profiles/family-office/{regions}', params=params, headers=headers)
        category_data = json.loads(response.text)
        companies_info = category_data["data"]["entities"]
        for entities in companies_info:
            entity_ids.append(entities['entityID'])


def company_data(entityID):

    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'content-type': 'application/json',
        'origin': 'https://www.swfinstitute.org',
        'priority': 'u=1, i',
        'referer': 'https://www.swfinstitute.org/',
        'sec-ch-ua': '"Google Chrome";v="129", "Not=A?Brand";v="8", "Chromium";v="129"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36',
    }

    response = requests.get(f'https://v2.swfinstitute.org/api/profile/{entityID}', headers=headers)

    # with open("company_data.json", 'w', encoding='utf-8') as j:
    #     json.dump(json.loads(response.text), j, indent=4)

    product_data = json.loads(response.text)

    breadcrumbs_fetch = product_data["data"]["breadcrumbs"]["list"]
    breadcrumbs_list = []
    for i in breadcrumbs_fetch:
        breadcrumbs_list.append(i["name"])

    breadcrumbs = " > ".join(breadcrumbs_list)

    title = product_data["title"]

    name = product_data["data"]["entity"]["name"]

    legal_name = product_data["data"]["entity"]["legalName"]

    address = product_data["data"]["entity"]["address"]

    state = product_data["data"]["entity"]["state"]

    city = product_data["data"]["entity"]["city"]

    postal = product_data["data"]["entity"]["postal"]

    region = product_data["data"]["entity"]["region"]

    country = product_data["data"]["entity"]["country"]

    type = product_data["data"]["entity"]["type"]

    phone = product_data["data"]["entity"]["phone"]

    fax = product_data["data"]["entity"]["fax"]

    establishedAt = product_data["data"]["entity"]["establishedAt"]

    contacts = product_data["data"]["entity"]["contacts"]

    summary = product_data["data"]["entity"]["summary"]

    company_json = {
        "breadcrumbs":breadcrumbs,
        "title":title,
        "name":name,
        "legal_name":legal_name,
        "address":address,
        "state":state,
        "city":city,
        "postal_code":postal,
        "region":region,
        "country":country,
        "type":type,
        "phone":phone,
        "fax":fax,
        "establishedAt":establishedAt,
        "contacts":contacts,
        "summary":summary
    }
    all_data.append(company_json)
    with open("sample_data_1.json", 'w', encoding='utf-8') as j:
        json.dump(all_data, j, indent=4)


if __name__ == "__main__":

    all_data = []
    entity_ids = []
    
    with open("swfinstitute.json", 'r', encoding='utf-8') as j:
        regions_data = json.loads(j.read())
    
    region_info = regions_data["data"]["report"]["data"]["group"]

    for region in region_info:
        totel_product = region["count"]
        totel_count = int(totel_product / 50) + 1
        regions = region["slug"]
        one_category_data = one_category(regions, totel_count)

    print(len(entity_ids))
    for entityID in entity_ids:
        print(entityID)
        company_data(entityID)
    print(len(all_data))

