# Marketing analytics: SQL, Python and Power BI

**Ahmad Hassan** | AI Engineer and mentor

One pipeline from a SQL Server database to a Power BI dashboard for an online retailer's marketing team: which
campaigns and content engage customers, where customers drop off before buying, and what reviews say.

## Pipeline

1. **SQL (extract and clean).** Queries shape each table from the `PortfolioProject_MarketingAnalytics` database:
   [customers and geography](Customer_Geography.sql), [customer journey](Customer_journey.sql),
   [reviews](Customer_Review.sql), [engagement](Engagement.sql) and [products](Product_table.sql).
2. **Python (sentiment).** [Customer_review_sentiment.py](Customer_review_sentiment.py) reads the reviews from SQL
   Server, scores each one with NLTK's VADER, combines the score with the star rating into a sentiment category and
   bucket, and writes [customer_reviews_sentiment.csv](customer_reviews_sentiment.csv).
3. **Power BI (report).** [Dashboard.pbix](Dashboard.pbix) models the tables as facts and dimensions and reports
   views, clicks, likes, campaigns, the conversion rate from view to purchase, average rating and sentiment. The DAX
   measures are listed in [Power BI project.txt](Power%20BI%20project.txt).

## Data

| File | Rows | Contents |
|---|---|---|
| `customer_geography.csv` | 100 | Customers with age, gender, country and city |
| `customer_journey.csv` | 4,011 | Visits by stage and action (view, click, drop-off, purchase) |
| `customer_reviews.csv` | 1,363 | Reviews with rating and text |
| `customer_reviews_sentiment.csv` | 1,363 | The same reviews with sentiment score, category and bucket |
| `engagement.csv` | 4,623 | Content engagement: views, clicks and likes by content type |
| `product.csv` | 20 | Products with price and price category |

The SQL Server database backup (`MarketingAnalytics.bak`) is not included because of its size; the CSV files above hold the same tables.

**Tools:** SQL Server, T-SQL, Python (pandas, NLTK VADER, pyodbc), Power BI, DAX

## Contact

**Ahmad Hassan** | AI Engineer and mentor

- Website: [ahmadhassanrx.com](https://ahmadhassanrx.com)
- Learning platform: [learn.ahmadhassanrx.com](https://learn.ahmadhassanrx.com)
- LinkedIn: [ahmad-hassan-79a44b1a3](https://www.linkedin.com/in/ahmad-hassan-79a44b1a3)
- GitHub: [ahmadhassan-aiops](https://github.com/ahmadhassan-aiops)
- All live apps: [Streamlit profile](https://share.streamlit.io/user/ahmadhassan-aiops)
