# Product Sales Analysis

## Objective
Create a product sales dataset, load it with Pandas, check and clean the data, calculate revenue and save the cleaned dataset.

## Technologies Used
Python 3 and Pandas

## Dataset
| Product | Category | Price | Units Sold |
|---------|----------|-------|------------|
| Laptop | Electronics | 55000.0 | 10. |
| Mouse | Electronics | 500 | 50 |
| Keyboard | Electronics | 1200 | 30 |
| Phone | Electronics | 25000 | 15 |
| Chair | Furniture | 3500 | 20 |
| Mouse | Electronics | 500 | 50 |
| Notebook | Stationery | 50 | 100 |
| Pen | Stationery | NULL | 200 |
| Chair | Furniture | 3500 | 20 |
| Bag | Accessories | 1500 | NULL |

## Steps
1. Create the dataset.
2. Display the first five rows.
3. Identify missing values.
4. Remove missing values and duplicates.
5. Calculate revenue (Price × Units Sold).
6. Display the cleaned dataset.
7. Save it as `cleaned_sales.csv`.

## How to Run
```bash
pip install -r requirements.txt
python sales_analysis.py
```

## Results
- Missing values: 1 in Price (Pen) and 1 in Units Sold (Bag)
- Duplicate rows: 2 (Mouse and Chair)

| Product | Category | Price | Units Sold | Revenue |
|---------|----------|-------|------------|---------|
| Laptop | Electronics | 55000.0 | 10.0 | 550000.0 |
| Mouse | Electronics | 500.0 | 50.0 | 25000.0 |
| Keyboard | Electronics | 1200.0 | 30.0 | 36000.0 |
| Phone | Electronics | 25000.0 | 15.0 | 375000.0 |
| Chair | Furniture | 3500.0 | 20.0 | 70000.0 |
| Notebook | Stationery | 50.0 | 100.0 | 5000.0 |

**Total revenue:** Rs. 1,061,000

## Conclusion
The dataset was cleaned with Pandas, revenue was calculated and the result was saved as a CSV file.