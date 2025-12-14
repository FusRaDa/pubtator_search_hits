import io
import time
import requests
from datetime import datetime
import pandas as pd
from bioc import biocxml
import matplotlib.pyplot as plt


def get_related_articles(search_text):
    r = requests.get(f'https://www.ncbi.nlm.nih.gov/research/pubtator3-api/search/?text={search_text}')
    articles = {}
    found = 0
    for article in r.json()['results']:
        found += 1
        date = datetime.fromisoformat(article['date'].replace('Z', '+00:00'))
        if date.year in articles:
            articles[date.year].append(article['pmid'])
        else:
            articles[date.year] = [article['pmid']]
    print(f"Found {found} related articles")
    sorted_articles = dict(sorted(articles.items(), key=lambda item: item[0]))
    return sorted_articles


def count_term_hits(sorted_articles, search_text):
    data = {}
    for key, val in sorted_articles.items():
        total_hits = 0
        for pmid in val:
            print(pmid)
            r = requests.get(f'https://www.ncbi.nlm.nih.gov/research/pubtator3-api/publications/export/biocxml?pmids={pmid}&full=true')
            collection = biocxml.load(io.BytesIO(r.content))
            print(f"Collection source: {collection.source}")
            for document in collection.documents:
                for passage in document.passages:
                    total_hits += passage.text.count(search_text)
            time.sleep(0.5)
        data[key] = total_hits
    return data


def plot_line_graph(data_dict, search_text):
    print(data_dict)
    data_series = pd.Series(data_dict)
    data_series.plot.bar()
    plt.xlabel('Year')
    plt.ylabel('Hits')
    plt.title(f'History of Term Hits For: "{search_text}"')
    plt.show()


def analyze_text_count(search_text):
    articles = get_related_articles(search_text)
    data_dict = count_term_hits(articles, search_text)
    plot_line_graph(data_dict, search_text)


search_text = "bioinformatics"
analyze_text_count(search_text)

