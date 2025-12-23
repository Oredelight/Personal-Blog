import os
import json

ARTICLES_DIR = "articles"

def get_all_articles():
    articles = []

    for filename in os.listdir(ARTICLES_DIR):
        if filename.endswith(".json"):
            filepath = os.path.join(ARTICLES_DIR, filename)

            with open(filepath, "r", encoding="utf-8") as f:
                article = json.load(f)
                article["id"] = filename.replace(".json", "")
                articles.append(article)

    return articles

def get_article_by_id(article_id):
    filepath = os.path.join(ARTICLES_DIR, f"{article_id}.json")

    if not os.path.exists(filepath):
        return None
    
    with open(filepath, "r", encoding="utf-8") as f:
        article = json.load(f)
        article["id"] = article_id
        return article
    
def save_article(article_id, title, content, date):
    filepath = os.path.join(ARTICLES_DIR, f"{article_id}.json")

    article = {
        "title": title,
        "content": content,
        "date": date
    }

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(article, f, indent=4)


def delete_article(article_id):
    filepath = os.path.join(ARTICLES_DIR, f"{article_id}.json")

    if os.path.exists(filepath):
        os.remove(filepath)