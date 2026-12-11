# Task 1 - Design Notes - AsyncIO
## Why AsyncIO?
15,000 products ni okesari fetch cheyali ante, Sync lo slow. AsyncIO lo Waiting time lo inkoka request chesthundhi - So Fast.
## How?
- asyncio.gather() - Anni tasks okesari
- Semaphore(100) - Okesari 100 requests matrame
- try/except - Invalid product vaste Skip
## Edge Cases
- Invalid product ID - Filtered
- Timeout - Retry
- Empty data - Checked
