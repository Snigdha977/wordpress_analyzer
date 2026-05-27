import requests
from bs4 import BeautifulSoup
import pandas as pd
import json

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0 Safari/537.36"
    )
}

urls = [
    "https://techcrunch.com",
    "https://www.searchenginejournal.com",
    "https://www.wpbeginner.com",
    "https://www.theverge.com",
    "https://www.entrepreneur.com",
    "https://timesofindia.indiatimes.com",
    "https://www.ndtv.com",
    "https://www.indiatoday.in"
]

all_data = []


def extract_meta(soup, attr_name, attr_value, content_attr="content"):

    tag = soup.find("meta", attrs={attr_name: attr_value})

    if tag and tag.get(content_attr):
        return tag[content_attr]

    return "N/A"


for url in urls:

    print(f"\nAnalyzing: {url}")

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        soup = BeautifulSoup(
            response.text,
            "lxml"
        )

        title = (
            soup.title.text.strip()
            if soup.title else "N/A"
        )

        meta_description = extract_meta(
            soup,
            "name",
            "description"
        )

        meta_keywords = extract_meta(
            soup,
            "name",
            "keywords"
        )

        canonical = "N/A"

        canonical_tag = soup.find(
            "link",
            rel="canonical"
        )

        if canonical_tag and canonical_tag.get("href"):
            canonical = canonical_tag["href"]

        og_title = extract_meta(
            soup,
            "property",
            "og:title"
        )

        og_description = extract_meta(
            soup,
            "property",
            "og:description"
        )

        og_image = extract_meta(
            soup,
            "property",
            "og:image"
        )

        twitter_card = extract_meta(
            soup,
            "name",
            "twitter:card"
        )

        h1_tags = [
            h.get_text(strip=True)
            for h in soup.find_all("h1")
        ]

        h2_tags = [
            h.get_text(strip=True)
            for h in soup.find_all("h2")
        ]

        h3_tags = [
            h.get_text(strip=True)
            for h in soup.find_all("h3")
        ]

        viewport = soup.find(
            "meta",
            attrs={"name": "viewport"}
        )

        mobile_friendly = viewport is not None

        wordpress_detected = False

        generator = "N/A"

        generator_tag = soup.find(
            "meta",
            attrs={"name": "generator"}
        )

        if generator_tag:

            generator = generator_tag.get(
                "content",
                "N/A"
            )

            if "WordPress" in generator:
                wordpress_detected = True

        html_content = response.text.lower()

        if "wp-content" in html_content:
            wordpress_detected = True

        detected_plugins = []

        plugin_patterns = {
            "Rank Math": "rank-math",
            "Yoast SEO": "yoast",
            "WP Rocket": "wp-rocket",
            "LiteSpeed Cache": "litespeed",
            "Elementor": "elementor",
            "Schema Pro": "schema-pro"
        }

        for plugin_name, pattern in plugin_patterns.items():

            if pattern in html_content:
                detected_plugins.append(plugin_name)

        schema_types = []

        json_scripts = soup.find_all(
            "script",
            type="application/ld+json"
        )

        for script in json_scripts:

            try:

                if script.string:

                    data = json.loads(script.string)

                    if isinstance(data, dict):

                        schema_type = data.get("@type")

                        if schema_type:
                            schema_types.append(schema_type)

                    elif isinstance(data, list):

                        for item in data:

                            if isinstance(item, dict):

                                schema_type = item.get("@type")

                                if schema_type:
                                    schema_types.append(schema_type)

            except Exception:
                pass

        schema_types = list(set(schema_types))

        https_enabled = url.startswith("https")

        all_data.append({

            "Website": url,

            "WordPress Detected": wordpress_detected,

            "Generator": generator,

            "Detected Plugins": ", ".join(detected_plugins),

            "Title": title,

            "Meta Description": meta_description,

            "Meta Keywords": meta_keywords,

            "Canonical URL": canonical,

            "OG Title": og_title,

            "OG Description": og_description,

            "OG Image": og_image,

            "Twitter Card": twitter_card,

            "H1 Count": len(h1_tags),

            "H2 Count": len(h2_tags),

            "H3 Count": len(h3_tags),

            "Schema Types": ", ".join(schema_types),

            "Mobile Friendly": mobile_friendly,

            "HTTPS Enabled": https_enabled
        })

    except Exception as e:

        print(f"Failed to analyze {url}")
        print(e)

seo_df = pd.DataFrame(all_data)

print("\nSEO ANALYSIS REPORT\n")

print(seo_df)

seo_df.to_csv(
    "wordpress_news_seo_report.csv",
    index=False
)

print(
    "\nCSV Report Generated Successfully:"
)

print(
    "wordpress_news_seo_report.csv"
)