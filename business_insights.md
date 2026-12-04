# Cart2Insights
## Business Insights & Strategic Recommendations

## 1. Executive Summary

This report presents the key business insights derived from the analysis of e-commerce transactional data. The analysis examines delivery performance, customer satisfaction, product category spending, payment behaviour, and customer retention.

The findings identify important opportunities for improving operational efficiency, enhancing customer experience, optimizing sales performance, and strengthening customer relationships.

The recommendations are based on the analytical findings and are intended to support data-driven business decision-making.

## 2. Key Business Insights and Strategic Recommendations

### 2.1 Delivery Performance and Customer Satisfaction

**Observation**

Delivery duration demonstrated a negative correlation with customer review scores (r = -0.3343).

**Interpretation**

Longer delivery durations were associated with lower customer review scores, indicating a relationship between delivery experience and customer satisfaction.

**Business Impact**

Delivery efficiency is an important aspect of the overall customer experience. Longer delivery durations may contribute to customer dissatisfaction and negatively influence customer perceptions.

**Strategic Recommendations**

- Establish regular monitoring of delivery performance at order and location levels.
- Identify locations and operational stages associated with longer delivery durations.
- Monitor orders approaching or exceeding their estimated delivery dates.
- Introduce proactive customer notifications when delivery delays occur.
- Evaluate recurring delivery issues with logistics partners and sellers.

**Key Performance Indicators**

- Average delivery duration
- On-time delivery rate
- Percentage of delayed orders
- Average customer review score

**Priority:** High

### 2.2 Impact of Delivery Delays on Customer Reviews

**Observation**

| Delivery Category | Average Review Score |
|---|---:|
| Delayed orders | 2.57 |
| On-time or early orders | 4.29 |

Welch's independent two-sample t-test indicated a statistically significant difference between the two groups (p < 0.05).

**Interpretation**

Delayed orders received substantially lower average review scores than orders delivered on time or early.

**Business Impact**

Delivery delays represent an important customer experience concern. Improving delivery reliability may help enhance customer satisfaction and reduce negative feedback.

**Strategic Recommendations**

- Implement early-warning monitoring to identify orders at risk of delay.
- Prioritize investigation of delayed orders.
- Provide timely and accurate delivery status updates.
- Evaluate logistics partners using delivery reliability indicators.
- Analyze recurring delay patterns by location and seller.

**Key Performance Indicators**

- Delayed order percentage
- On-time delivery rate
- Average review score
- Average review score by delivery category
- Delivery-related customer complaints

**Priority:** Very High

### 2.3 Product Category Performance and Customer Spending

**Observation**

One-way ANOVA indicated statistically significant differences in average order values across the analyzed product categories (F = 175.78, p < 0.05).

The analysis considered single-category orders and categories meeting the minimum order-count threshold.

**Interpretation**

Average order values varied significantly across the analyzed product categories, indicating differences in customer spending patterns.

ANOVA identifies an overall difference between group means; further post-hoc analysis would be required to determine which specific categories differ.

**Business Impact**

Understanding category-level spending patterns can help businesses develop more informed sales, pricing, and promotional strategies.

**Strategic Recommendations**

- Compare average order value and total sales across product categories.
- Identify categories contributing strongly to overall sales.
- Evaluate lower-performing categories to identify improvement opportunities.
- Develop category-specific promotional strategies.
- Consider complementary product recommendations to encourage higher-value purchases.

**Key Performance Indicators**

- Average order value by category
- Total sales by category
- Number of orders by category
- Category-wise sales contribution

**Priority:** High

### 2.4 Payment Behaviour and Order Status

**Observation**

Chi-square analysis indicated a statistically significant association between payment method and order status.

- Chi-square statistic: 219.369
- Degrees of freedom: 4
- p-value: 2.56 × 10⁻⁴⁶

**Interpretation**

Payment method and order status were statistically associated in the analyzed dataset. However, this association does not establish a causal relationship.

**Business Impact**

Understanding payment-related order patterns can help businesses monitor transaction outcomes and investigate potential payment-related issues.

**Strategic Recommendations**

- Monitor order outcomes across different payment methods.
- Examine payment methods associated with comparatively higher cancellation proportions.
- Investigate transaction failures and payment-related customer complaints.
- Review payment confirmation and checkout processes.
- Track payment-related order outcomes over time.

**Key Performance Indicators**

- Order completion rate by payment method
- Cancellation rate by payment method
- Payment failure rate, where transaction-level data is available
- Payment-related customer complaints

**Priority:** Medium to High

**Analytical Consideration:** The 'Other' payment category contains only three observations. Expected-frequency assumptions should be reviewed, and the result interpreted cautiously.

### 2.5 Customer Retention and Repeat Purchasing

**Observation**

- Total unique customers: 96,096
- Repeat customers: 2,997
- Repeat customer proportion: approximately 3.12%

**Interpretation**

Under the repeat-customer definition used in this project, approximately 3.12% of unique customers were classified as repeat customers.

**Business Impact**

Customer retention represents an opportunity to strengthen long-term customer relationships and encourage additional purchases.

**Strategic Recommendations**

- Segment customers based on purchase frequency and total spending.
- Identify customers who have not made subsequent purchases.
- Develop targeted offers based on customer purchasing behaviour.
- Introduce loyalty initiatives to encourage repeat purchases.
- Use purchasing patterns to support personalized product recommendations.
- Monitor repeat purchasing over defined time periods.

**Key Performance Indicators**

- Repeat customer percentage
- Repeat purchase rate
- Average customer spending
- Orders per customer
- Customer retention rate

**Priority:** Very High

## 3. Strategic Business Action Plan

| Priority | Recommended Action | Expected Business Outcome | Monitoring KPI |
|---|---|---|---|
| Very High | Monitor and reduce delivery delays | Improved delivery reliability | On-time delivery rate |
| Very High | Introduce customer retention initiatives | Increased repeat purchasing | Repeat purchase rate |
| High | Improve delivery communication | Better customer experience | Average review score |
| High | Optimize category-level sales strategies | Improved sales performance | Category-wise average order value |
| Medium–High | Monitor payment-related order outcomes | Better transaction monitoring | Order completion rate |

The proposed actions should be evaluated against baseline performance before their effectiveness is assessed.

## 4. Dashboard-Based Business Monitoring

The Cart2Insights Streamlit dashboard provides a consolidated view of important business performance indicators.

| Dashboard Module | Business Application |
|---|---|
| Business Overview | Monitor overall platform performance |
| Sales Analysis | Evaluate sales trends and category performance |
| Customer Analysis | Understand customer spending and repeat purchasing |
| Seller & Product Analysis | Examine seller and product performance |
| Delivery Analysis | Monitor delivery duration and delays |
| Customer Experience | Analyze review patterns and customer satisfaction |

The dashboard can support regular performance monitoring, identification of unusual patterns, and investigation of areas requiring business attention.

## 5. Recommended Implementation Roadmap

**Phase 1 – Performance Monitoring**

- Establish baseline delivery performance indicators.
- Monitor delayed orders and customer reviews.
- Review payment-related order outcomes.

**Phase 2 – Operational Improvement**

- Investigate recurring delivery issues.
- Improve communication regarding delayed orders.
- Evaluate category-level sales performance.

**Phase 3 – Customer Growth**

- Segment customers based on purchasing behaviour.
- Introduce targeted retention initiatives.
- Monitor repeat purchasing and customer spending trends.

**Phase 4 – Continuous Evaluation**

- Track key business indicators through the Streamlit dashboard.
- Compare performance over time.
- Evaluate the effectiveness of implemented business initiatives.

## 6. Analytical Limitations and Considerations

- Correlation does not establish causation.
- Statistical significance does not necessarily indicate business significance.
- The t-test identifies a difference in average review scores but does not independently establish that delivery delays caused the difference.
- ANOVA identifies overall differences across group means; post-hoc testing is required to identify specific category-level differences.
- The Chi-square result requires verification of expected-frequency assumptions, particularly because the 'Other' payment category contains only three observations.
- The repeat customer percentage depends on the repeat-purchase definition used in this analysis.
- Order value was calculated using item prices and excludes freight charges.
- Incomplete monthly data and retained outliers should be considered when interpreting trends and distributions.

## 7. Conclusion

The Cart2Insights analysis identifies delivery performance, customer retention, product category spending, and payment-related order patterns as important areas for business monitoring.

The findings highlight opportunities to improve delivery reliability, strengthen customer retention initiatives, optimize category-level sales strategies, and monitor payment outcomes.

By integrating Python-based analytics, SQL, statistical testing, and interactive dashboard visualization, Cart2Insights demonstrates how transactional data can be transformed into actionable business intelligence to support evidence-based business decisions and continuous performance improvement.