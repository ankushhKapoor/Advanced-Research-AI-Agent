from dotenv import load_dotenv
import os
import requests
from urllib.parse import quote_plus
from snapshot_operations import download_snapshot, poll_snapshot_status

load_dotenv()


def _make_api_request(url, **kwargs):
    api_key = os.getenv("BRIGHTDATA_API_KEY")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    try:
        response = requests.post(url, headers=headers, **kwargs)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"API request failed: {e}")
        return None
    except Exception as e:
        print(f"Unknown error: {e}")
        return None
    
def serp_search(query, engine="google"):
    if engine == "google":
        base_url = "https://google.com/search"
    elif engine == "bing":
        base_url = "https://bing.com/search"
    else:
        raise ValueError(f"Unknown engine {engine}")
    
    url = "https://api.brightdata.com/request"

    payload = {
        "zone": "ai_agent",
        "url": f"{base_url}?q={quote_plus(query)}&brd_json=1", # brd_json means bright data parses all search data and returns in json format
        "format": "raw"
    }

    full_response = _make_api_request(url, json=payload)
    if not full_response:
        return None
    
    extracted_data = {
        "knowledge": full_response.get("knowledge", {}),
        "organic": full_response.get("organic", {})
    }
    return extracted_data
    
def _trigger_and_download_snapshot(trigger_url, params, data, operation_name="operation"):
    trigger_result = _make_api_request(trigger_url, params=params, json=data)
    if not trigger_result:
        return None
    
    snapshot_id = trigger_result.get("snapshot_id")
    if not snapshot_id:
        return None
    
    if not poll_snapshot_status(snapshot_id):
        return None
    
    raw_data = download_snapshot(snapshot_id)
    return raw_data

def reddit_search_API(keyword, date="All time", sort_by="Hot", num_of_posts=40):
    trigger_url = "https://api.brightdata.com/datasets/v3/trigger"

    params = {
        "dataset_id": "gd_lvz8ah06191smkebj4",
        "include_errors": "true",
        "type": "discover_new",
        "discover_by": "keyword"
    }

    top_data = [
        {
            "keyword": keyword,
            "date": date,
            "sort_by": "Top",
            "num_of_posts": num_of_posts,
        }
    ]
    top_raw_data = _trigger_and_download_snapshot(trigger_url, params, top_data, operation_name="reddit")

    hot_data = [
        {
            "keyword": keyword,
            "date": date,
            "sort_by": "Hot",
            "num_of_posts": num_of_posts,
        }
    ]
    hot_raw_data = _trigger_and_download_snapshot(trigger_url, params, hot_data, operation_name="reddit")

    if not top_raw_data and not hot_raw_data:
        return None
    
    raw_data = []
    if top_raw_data:
        raw_data.extend(top_raw_data)
    if hot_raw_data:
        raw_data.extend(hot_raw_data)

    parsed_data = []
    parsed_data = [
        {
            "title": post.get("title"),
            "url": post.get("url")
        } for post in raw_data
    ]

    return {"parsed_posts": parsed_data, "total_found": len(parsed_data)}

def reddit_post_retrieval(urls, days_back=10, load_all_replies=True, comment_limit="100"):
    """
    days_back=10 gets comments from last 10 days
    load_all_replies loads the nestes replies (comments)
    """
    if not urls:
        return None
    
    trigger_url = "https://api.brightdata.com/datasets/v3/trigger"
    
    params = {
        "dataset_id": "gd_lvzdpsdlw09j6t702",
        "include_errors": "true"
    }

    data = [
        {
            "url": url, 
            "load_all_replies": load_all_replies,
            "comment_limit": comment_limit
        } for url in urls
    ]

    raw_data = _trigger_and_download_snapshot(trigger_url, params, data, operation_name="reddit comments")
    if not raw_data:
        return None
    
    parsed_comments = []
    for comment in raw_data:
        parsed_comment = {
            "comment_id": comment.get("comment_id"),
            "content": comment.get("comment"),
            "date": comment.get("date_posted"),
        }
        parsed_comments.append(parsed_comment)

    return {"comments": parsed_comments, "total_retrieved": len(parsed_comments)}