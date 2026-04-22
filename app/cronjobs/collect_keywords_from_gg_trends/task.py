import json
import logging
import os
import random
import time
import uuid
from collections import defaultdict
from datetime import datetime
from textwrap import dedent
from typing import List
from zoneinfo import ZoneInfo

from openai import OpenAI
from pydantic import BaseModel, Field
from trendspy import Trends
from trendspy.trend_keyword import TrendKeyword
from trendspy.trend_list import TrendList

# Mapping path to app
FILES_PATH = "/files"

LOCATIONS = {
    "VietNam": {
        "geo": "VN",
        "language": "vn",
        "tzs": 420
    },
    # "UnitedStates": {
    #     "geo": "US",
    #     "language": "en",
    #     "tzs": 360
    # },
    # "Japan": {
    #     "geo": "JP",
    #     "language": "ja",
    #     "tzs": 540
    # }
}


def collect_keywords_from_gg_trends_task():
    """
    Collect keywords from GG Trends Task
    """
    vn_time = datetime.now(ZoneInfo("Asia/Ho_Chi_Minh"))
    time_str = vn_time.strftime("%Y-%m-%d %H:%M:%S")
    logging.info(f"Current time: {time_str}")

    for location, info in LOCATIONS.items():
        geo = info["geo"]
        language = info["language"]
        tzs = info["tzs"]

        logging.info("Scraping keywords from GG Trends for {}".format(location))
        file_path = _get_keywords_from_gg_trends(location=location, language=language, geo=geo, tzs=tzs)
        logging.info("Successfully collected keywords with path: {}".format(file_path))
        time.sleep(random.randint(3, 7))


def _get_keywords_from_gg_trends(location: str, language: str, geo: str, tzs: int):
    """

    Steps:
    1. Get raw data from GG Trends: Trending Now
    2. Filter keyword & Mapping with app
        Filter keyword have len < min_len
        Get top_k related keywords at that keywords
        Uppercase first character
    3. With Other keyword, using AI to:
        Classify industries
        Remove keyword duplicate, datetime
        Generate new keyword if list keyword under < 10 elements
    4. Save to json file

    Returns: json path
    Examples: evosight/static/public/files/recommend_keywords_collection/trending_keywords_{location}.json
    """

    # 1. Get keywords trending in Google Trends
    tr = Trends(
        proxy_url=_get_proxy_url(),
        language=language,
        tzs=tzs,
        # Config
        request_delay=random.randint(2, 6),
        max_retries=2
    )

    keywords: TrendList = tr.trending_now(
        geo=geo,
        language=geo,
        hours=168,
    )

    # 2. Filter keyword & Mapping with app
    final_json = defaultdict(list)
    other_keywords = []

    top_k = 5
    min_len_keyword = 3
    mapping_cat = _industry_app_google_mapping()

    for keyword in keywords:
        trend_keyword: TrendKeyword = keyword
        topics = trend_keyword.topic_names

        matched = False

        if topics:
            for topic in topics:
                for cat_name, cat_topics in mapping_cat.items():
                    if topic in cat_topics:
                        # Filter keyword have len < min_len
                        filtered_kws = [kw for kw in trend_keyword.trend_keywords if len(kw.strip()) >= min_len_keyword]

                        # Get top_k keywords
                        kws = filtered_kws[:top_k]

                        # Uppercase first character
                        kws = [_capitalize_first(kw.strip()) for kw in kws]

                        final_json[cat_name].extend(kws)
                        matched = True
                        break
                if matched:
                    break

        if not matched:
            filtered_kws = [kw for kw in trend_keyword.trend_keywords if len(kw.strip()) >= min_len_keyword]
            kws = filtered_kws[:top_k]
            kws = [_capitalize_first(kw.strip()) for kw in kws]
            other_keywords.extend(kws)

    # Remove duplicates
    final_json = {k: list(set(v)) for k, v in final_json.items()}

    # Add keyword
    for cat in mapping_cat.keys():
        final_json.setdefault(cat, [])

    # 3. User to classify with "Other" keywords
    for industry_name, industry_kws in final_json.items():
        final_json[industry_name] = _llm_classify_keywords(
            location=location,
            industry_name=industry_name,
            industry_keywords=industry_kws,
            list_other_keywords=other_keywords
        )

    # print(json.dumps(final_json, ensure_ascii=False, indent=2))

    os.makedirs(f"{FILES_PATH}/recommend_keywords_collection", exist_ok=True)
    json_filename = f"{FILES_PATH}/recommend_keywords_collection/trending_keywords_{location}.json"
    with open(json_filename, "w", encoding="utf-8") as f:
        json.dump(final_json, f, ensure_ascii=False, indent=2)

    return json_filename


def _llm_classify_keywords(location: str,
                           industry_name: str,
                           industry_keywords: list[str],
                           list_other_keywords: list[str]) -> list[str]:
    class Industry(BaseModel):
        name: str = Field(..., description="Industry name")
        keyword: List[str] = Field(..., min_length=10, description="List keywords trending of industry")

    client = OpenAI(
        api_key=os.environ.get("OPENAI_API_KEY"),
    )

    completion = client.beta.chat.completions.parse(
        model="gpt-4.1",
        messages=[
            {"role": "system", "content": _prompter(location=location)},
            {"role": "user", "content": dedent(f"""
            **Industry Name**: {industry_name},
            **Industry Keywords**: {industry_keywords},
            **List Other Keywords**: {list_other_keywords}
            """)},
        ],
        temperature=0.5,
        response_format=Industry,
    )

    event: Industry = completion.choices[0].message.parsed

    return event.keyword


def _prompter(location: str):
    vn_time = datetime.now(ZoneInfo("Asia/Ho_Chi_Minh"))
    time_str = vn_time.strftime("%Y-%m-%d %H:%M:%S")

    return dedent(f"""
    Thời gian hiện tại: {time_str}

    Bạn là chuyên gia phân lớp, chỉnh sửa, và gợi ý các keywords từ Google Trends cho một danh mục cụ thể, ở nước {location}.
    Bài toán được áp dụng là gợi ý các keywords trending cho người dùng từ một danh mục (Social Listening).

    Đầu vào:
        **Industry Name**: Tên của Industry.
        **Industry Keywords**: List keyword đã phân lớp, nhưng đang bị trùng lặp nhiều, ngày tháng không đúng, xảy trường hợp viết không có dấu và viết tắt.
        **List Other Keywords**: List keyword chưa được phân lớp.

    Đầu ra:
         **Industry Keywords** (list[str])" List keywords trending hoàn chỉnh

    Nhiệm vụ:
         **Industry Keywords**:
            - Xóa trùng lặp, một danh từ hay 1 chủ đề chung chỉ được xuất hiện tối đa 3 lần
            - Xóa ngày tháng của keywords, có thể thay bằng "hôm nay" (e.g. Giá vàng hôm nay, ...)
            - Upper case danh từ, giải nghĩa từ viết tắt và từ viết tay nếu đã hiểu ý nghĩa (Normalize text)
         **List Other Keywords**:
            - Chọn những keywords liên quan và cận liên quan đến **Industry Name** vào **Industry Keywords**
            - Sau đó Normalize text trước khi đưa vào đầu ra
         **Generate keyword**:
            - Nếu elements quá ít, hãy generate keywords, và phải hot hit để thu hút người dùng.
            - Tối thiểu là 10 elements.
    """)


# Utils
def _get_proxy_url():
    session_id = uuid.uuid4().hex
    proxy_domain = os.environ["BRIGHTDATA_PROXY_SERVER"].replace("http://", "")
    proxy_username = f"{os.environ["BRIGHTDATA_PROXY_USERNAME"]}-session-{session_id}"
    proxy_password = os.environ["BRIGHTDATA_PROXY_USERNAME"]

    return f"http://{proxy_username}:{proxy_password}@{proxy_domain}"


def _capitalize_first(word: str) -> str:
    """
    Upper case first letter of word
    """
    word = word.strip()
    if " " in word and word:
        return word[0].upper() + word[1:]
    return word


def _industry_app_google_mapping():
    return {
        "Kinh doanh và thương mại": [
            "Business and Industrial",
            "Business Services",
            "Shopping",
            "Transportation and Logistics",
            "Advertising and Marketing"
        ],
        "Sức khoẻ và làm đẹp": [
            "Health",
            "Beauty and Fitness",
            "Personal Care",
            "Nutrition",
            "Wellness"
        ],
        "Marketing và truyền thông": [
            "Advertising and Marketing",
            "News",
            "Media",
            "Online Communities"
        ],
        "Giải trí và nội dung số": [
            "Arts and Entertainment",
            "Movies",
            "Music and Audio",
            "TV and Video",
            "Books and Literature",
            "Online Communities",
            "Games",
            "Sports"
        ],
        "Giáo dục và đào tạo": [
            "Education",
            "Jobs and Education"
        ],
        "Logistics và vận hành": [
            "Transportation and Logistics",
            "Supply Chain",
            "Business and Industrial"
        ],
        "Công nghệ và SaaS": [
            "Computers and Electronics",
            "Internet and Telecom",
            "Software",
            "Web Services",
            "Technology News"
        ],
        "Lao động và dịch vụ": [
            "Jobs and Education",
            "People and Society",
            "Business and Industrial",
            "Business Services"
        ],
        "Tài chính – Đầu tư – Bất động sản": [
            "Finance",
            "Real Estate",
            "Banking",
            "Investment",
            "Insurance"
        ],
        "Phi lợi nhuận và cộng đồng": [
            "People and Society",
            "Nonprofit",
            "Community",
            "Charity"
        ]
    }
