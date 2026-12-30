# Power BI Dashboard Build Guide

A native `.pbix` is not generated here. Open Power BI Desktop and import `data/processed/superstore_orders_clean.csv` as `Orders`, plus `returns.csv` as `Returns` and `people.csv` as `People`. Set order/ship dates to Date. Create the measures in `measures.dax`.

## Recommended visuals
- KPI cards: Total Sales, Total Profit, Total Orders, Unique Customers, Profit Margin.
- Line chart: Sales by Order Date (Year/Month).
- Clustered bar: Sales and Profit by Category.
- Bar chart: Sales by Region.
- Matrix: Category and Sub-Category with Sales, Profit, Profit Margin.
- Slicers: Order Year, Market, Region, Segment, Category and Ship Mode.

If the Returns relationship is ambiguous, create a distinct Order ID bridge table and relate it one-to-many to Orders and Returns. Save the finished report as a `.pbix` from Power BI Desktop if required for submission.
