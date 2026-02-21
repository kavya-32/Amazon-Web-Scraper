# Amazon Web Scraper - Quick Start Guide

## ⚡ 5-Minute Setup

### Step 1: Install Python (if not already installed)
- Download from [python.org](https://www.python.org/downloads/)
- Ensure Python 3.8+ is installed

### Step 2: Clone or Download the Project
```bash
cd e:\PROJECTS\06
```

### Step 3: Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Run Your First Scrape
```bash
python main.py -q "laptop"
```

✅ Done! Check `Amazon_Data.csv` for results.

---

## 📝 Common Tasks

### Search Multiple Items
```bash
python main.py -q "laptop" -p 3
```

### Scrape Specific Product
```bash
python main.py -u "https://www.amazon.com/dp/B089XFHQZB"
```

### Save to Custom File
```bash
python main.py -q "headphones" -o my_products.csv
```

---

## 📊 Output File

Your data is saved in **Amazon_Data.csv** with columns:
- Product Title
- Price
- Rating
- Reviews Count
- Availability
- Product URL
- Source URL

---

## 🔍 Viewing Results

### Open in Excel/LibreOffice
Simply double-click `Amazon_Data.csv`

### Using Python
```python
import pandas as pd
df = pd.read_csv('Amazon_Data.csv')
print(df.head())
```

---

## ⚠️ Important Notes

1. **Rate Limiting**: The scraper includes delays to avoid being blocked
2. **Terms of Service**: Always check Amazon's ToS before scraping
3. **Legal**: Use responsibly for personal/research purposes only
4. **Logs**: Check `logs/` folder for detailed execution logs

---

## 🐛 Troubleshooting

### "ModuleNotFoundError"?
```bash
pip install -r requirements.txt
```

### "No products found"?
- Check your search query
- Verify internet connection
- Check logs in `logs/` folder

### CSV file empty?
- The scraper may have been blocked
- Try again later or use a different search term
- Check logs for error details

---

## 📚 Learn More

- Full documentation: See `README.md`
- Code examples: See `examples.py`
- Configuration: See `config.py`

---

## 🚀 Next Steps

1. ✅ Basic scraping works? Great!
2. 📖 Read `README.md` for advanced features
3. ⚙️ Customize `config.py` for your needs
4. 🔧 Check `examples.py` for more use cases

Happy scraping! 🎉
