# Cybernaut_mini_project1_crypto_price_tracker
Objective
To automate the extraction of live cryptocurrency data for real-time monitoring and analysis.

Scope
- Focused on CoinMarketCap
- Tracks top 10 cryptocurrencies
- Extracts coin name, price, 24h change, and market cap
- Exports to CSV
- Optional dashboard integration

Key Features
- Live Price Scraping: Real-time data collection
- Dynamic Web Parsing: Handles JavaScript-rendered content
- CSV Export: Structured output for analysis
- Modular Code: Easy to scale and customize
- Error Handling: Robust exception management
- Dashboard Ready: Can integrate with visualization tools

---

🧰 TECHNICAL IMPLEMENTATION

Architecture
1. Launch ChromeDriver
2. Navigate to CoinMarketCap
3. Scrape top 10 coin data
4. Extract relevant fields
5. Save to CSV
6. Optional: Push to dashboard

Technology Stack
- Python 3.x
- Selenium WebDriver
- ChromeDriver
- Pandas (for CSV export)
- Time & OS modules

Performance Metrics
- Coins Tracked: Top 10
- Update Frequency: Real-time (configurable)
- Export Format: CSV
- Runtime: ~30 seconds per scrape

---
🏆 KEY ACHIEVEMENTS

- Automated browser scraping with Selenium
- Clean CSV export for analysis
- Modular and scalable codebase
- Real-time data access

---

⚠️ LIMITATIONS

- Limited to CoinMarketCap
- Requires ChromeDriver setup
- No historical data tracking
- No cloud storage or database integration

---

📈 PROJECT IMPACT

Immediate Benefits
- Saves time for analysts and investors
- Enables quick market snapshots
- Easy integration with dashboards

Long-Term Potential
- Add historical trend analysis
- Integrate alerts and notifications
- Expand to multiple crypto platforms

---

✅ CONCLUSION

This project demonstrates practical use of Selenium for financial data scraping. It provides a solid foundation for building more advanced crypto analytics tools and can evolve into a full-fledged dashboard or portfolio tracker with future enhancements.
