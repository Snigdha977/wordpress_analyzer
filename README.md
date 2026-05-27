# WordPress News SEO Metadata Analyzer

A professional Python-based SEO metadata analysis tool designed to analyze and compare the SEO architecture of WordPress-powered news and media websites.

This project helps understand how major news platforms optimize their metadata, schema, social tags, headings, and technical SEO for better visibility on Google Search, Google News, and AI-generated search experiences.

---

## Features

- WordPress detection
- Meta title extraction
- Meta description analysis
- Canonical URL detection
- OpenGraph metadata analysis
- Twitter card detection
- JSON-LD schema extraction
- SEO plugin detection
- H1 / H2 / H3 structure analysis
- Mobile SEO checks
- HTTPS validation
- CSV report generation
- Competitor SEO comparison

---

## Technologies Used

- Python
- BeautifulSoup4
- Requests
- Pandas
- lxml

---

## Project Structure

```text
wordpress_analyzer/
│
├── seo_analyzer.py
├── requirements.txt
├── wordpress_news_seo_report.csv
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Snigdha977/wordpress_analyzer.git
cd wordpress_analyzer
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
python seo_analyzer.py
```

---

## Output

The script generates:

```text
wordpress_news_seo_report.csv
```

The CSV report contains:

- Website metadata
- WordPress detection results
- SEO plugin analysis
- OpenGraph tags
- Twitter card information
- Heading structure
- Schema types
- Mobile optimization checks
- HTTPS validation

---

## Websites Analyzed

- TechCrunch
- Search Engine Journal
- WPBeginner
- The Verge
- Entrepreneur
- Times of India
- NDTV
- India Today

---

## Use Case

This project was developed to research how modern news websites structure their SEO and metadata strategies using WordPress and related optimization technologies.

It can help developers, SEO researchers, and media startups understand:

- Technical SEO structures
- Metadata optimization
- AI Overview readiness
- News website architecture
- WordPress SEO ecosystems

---

## Future Improvements

- AI-powered SEO scoring
- Keyword extraction
- Google Trends integration
- Readability analysis
- Trend prediction
- Automatic SEO recommendations
- Dashboard visualization

