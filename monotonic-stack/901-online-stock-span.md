# **901. Online Stock Span**

**Difficulty**: Medium
**Topic**: Stack / Monotonic Stack / Design / Data Stream

## **Explanation**

I use a monotonic decreasing stack to keep track of stock prices and their spans. Each stack element stores two values: the stock price and its span. Every time I receive a new price, I start cur at 1 because the current day always counts. Then I check the top of the stack. If its price is less than or equal to the current price, I pop it and add its span to cur because those previous days are also part of the current stock's span. I keep doing this until the stack is empty or I find a price greater than the current price. After that, I push the current price and its calculated span onto the stack and return the span.

## **Complexity Analysis**

- **Time Complexity: O(1) amortized**: A single call can take O(n) time if it removes many elements from the stack. However, each price is pushed onto the stack once and popped at most once, so across n calls, the total work is O(n).
- **Space Complexity: O(n)**: In the worst case, prices keep decreasing, so none are removed from the stack and it can store all n prices.

## **Edge Cases**

I handle the first stock price by returning a span of 1 because there are no previous days to include. If prices keep increasing or remain equal, I keep removing previous prices and adding their spans to the current span. If prices keep decreasing, nothing is removed from the stack, so every new price gets a span of 1.