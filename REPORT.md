# Zippto Night Owl – Business Analytics Report

**Project:** Night Delivery Performance Analysis  
**Analysis period:** 28 September – 23 November 2026  
**Dataset:** Zippto Night Owl Dataset v1.1

## 1. Executive Summary

This project analyses Zippto's midnight-to-4 AM grocery delivery service to understand its business performance, customer behaviour and financial sustainability.

The analysis covers data quality, unit economics, city performance, delivery performance and the free-delivery experiment.

**Key findings:**
- Night orders represent 16.89% of delivered orders since launch.
- Night contribution margin is negative at ₹22.78 per order.
- Night delivery on-time performance is 80.31%, compared with 66.58% during the day.
- Night repeat rate is 85.72%.
- Free delivery increased night-order frequency per assigned customer by 14.85%, but reduced variable contribution per assigned customer.

## 2. Data Cleaning and Quality

The raw dataset contained approximately 340,249 order rows.

The following cleaning steps were performed:

| Issue | Cleaning approach | Result |
|---|---|---|
| Exact duplicate rows | Removed exact duplicate records | 1,133 removed |
| Duplicate order IDs | Retained one record per order ID and status | 2,569 additional rows removed |
| Total duplicate rows | Combined both cleaning stages | 3,702 removed |
| Mixed timestamps | Converted UTC timestamps to IST; app timestamps treated as IST | 102,044 UTC-stamped rows |
| City inconsistencies | Standardised city names | Four standard city names |
| Test orders | Excluded test orders from business analysis | 900 test rows after deduplication |
| Refund records | Matched refund IDs to original order IDs | 10,005 matched across the full dataset |

Missing values in optional promotional-code and delivery-time fields were retained where appropriate. Missing discounts and delivery fees were treated as zero for margin calculations.

After cleaning and excluding test orders, the launch-period dataset contained 184,373 records:
- Delivered: 173,726
- Refund records: 5,710
- Cancelled: 4,937

## 3. Answers to the 12 Business Questions

| No. | Business question | Answer |
|---|---|---|
| 1 | Delivered orders after cleaning, all 16 weeks | 316,981 |
| 2 | Net GMV by city since launch | Bengaluru ₹3,21,23,771.74; Mumbai ₹2,91,64,027.49; Gurugram ₹1,70,17,372.66; Hyderabad ₹1,68,15,852.52 |
| 3 | Night order share since launch | 16.89% |
| 4 | Day and Night AOV | Day ₹575.30; Night ₹475.08 |
| 5 | On-time delivery | Day 66.58%; Night 80.31% |
| 6 | Contribution margin per order | Day ₹97.17; Night −₹22.78 |
| 7 | City with most negative night contribution margin | Hyderabad: −₹53.96 per night order |
| 8 | Night repeat rate | 85.72% |
| 9 | Refund rate | Day 1.81%; Night 2.72% |
| 10 | Duplicate rows removed | 3,702 |
| 11 | Raw rows with UTC timestamps | 102,044 |
| 12 | Free-delivery experiment night orders per assigned user | Control 0.6501; Free delivery 0.7467; lift 14.85% |

### 3.1 City-wise Net GMV

Net GMV was calculated by subtracting matched refunds from the original delivered-order GMV.

Total net GMV since launch was **₹95,12,10,024.41**.

Bengaluru ranked first, followed by Mumbai, Gurugram and Hyderabad.

### 3.2 Night Delivery Unit Economics

The net revenue calculation used:

Net revenue = 22% × (GMV − discount) + delivery fee.

Variable contribution was calculated after deducting rider and packaging costs. Fixed night-store costs were then allocated across all night-enabled store-nights, including nights without orders.

- Night-enabled stores: 16
- Observation period: 57 calendar nights
- Fixed night-store cost: ₹20,97,600

The negative night contribution margin indicates that the current night operation is not financially sustainable under the observed cost structure.

### 3.3 City-wise Night Contribution Margin

| City | Contribution per night order |
|---|---:|
| Hyderabad | −₹53.96 |
| Gurugram | −₹52.41 |
| Mumbai | −₹10.43 |
| Bengaluru | −₹2.68 |

Hyderabad had the most negative night contribution margin.

## 4. Free-Delivery Experiment Analysis

The experiment included 42,000 assigned customers:
- Control: 20,902
- Free delivery: 21,098

### Randomisation

The city distribution across the two experiment groups was broadly similar. This supports the assumption that assignment was reasonably balanced across cities.

### Experiment results

| Metric | Control | Free delivery |
|---|---:|---:|
| Night-order
## 9. AI Usage and Validation

AI tools were used to assist with Python code development, data analysis, debugging and interpreting business results.

All important outputs were checked by running Python scripts and comparing results against the cleaned datasets. Duplicate counts, timestamp conversions, refund matching and financial calculations were independently validated.

One issue identified during validation was incorrect refund attribution caused by duplicate order IDs and refund event timestamps. This was corrected by matching refund records to their original delivered orders and using the original order's date and city.

AI-generated suggestions were treated as assistance rather than final answers. Business conclusions were based on verified dataset results.