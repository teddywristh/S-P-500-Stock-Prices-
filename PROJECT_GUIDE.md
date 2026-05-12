# S&P 500 Stock Prices Analysis - Project Guide
## Comprehensive Methodology for All Team Members

---

## PHẦN 1: Tiêu Chí Chấm Điểm Và Lỗi Phổ Biến

### ✅ Tiêu chí chấm điểm cao

1. **Đúng Kỹ Thuật (Technical Correctness)**
   - Dữ liệu được đọc và xử lý chính xác
   - Kiểu dữ liệu được chuẩn hóa (đặc biệt datetime)
   - Missing values, duplicates được xử lý có lý do
   - Outliers được phân tích thay vì bỏ qua

2. **Chất Lượng EDA**
   - Không chỉ dùng `.describe()` mà phải tính toán sâu hơn
   - Phân tích return, volatility, correlation
   - So sánh theo cổ phiếu, thời gian, mức độ rủi ro

3. **Biểu Đồ Hợp Lý**
   - Chọn đúng loại chart cho mục đích (line cho trend, box plot cho distribution)
   - Trục rõ ràng, nhãn đầy đủ, tiêu đề mô tả
   - Không quá nhiều biểu đồ nhưng mỗi biểu đồ phải có ý nghĩa

4. **Insight Định Lượng**
   - Có con số hỗ trợ (ví dụ: "Stock X tăng 45% so với 12% trung bình")
   - Không cảm tính ("cổ phiếu này có vẻ tốt")
   - Giải thích được tại sao kết luận đó hợp lý

5. **Storytelling Rõ Ràng**
   - Có mạch kể: Bối cảnh → Vấn đề → Dữ liệu → Kết luận → Khuyến nghị
   - Không chỉ liệt kê kết quả kỹ thuật
   - Mỗi slide/phần phục vụ một mục đích trong câu chuyện chung

6. **Làm Việc Nhóm**
   - Phân công rõ ràng (ai làm phần nào)
   - Slide và phần trình bày nhất quán về style
   - Mỗi người hiểu phần mình đủ để trả lời vấn đáp

### ❌ Lỗi Phổ Biến Cần Tránh

1. **Quá nhiều biểu đồ nhưng không có thông điệp**
   - ❌ Vẽ 20 biểu đồ rồi không biết từng cái cho thấy gì
   - ✅ Chọn 5-7 biểu đồ, mỗi cái có một insight rõ ràng

2. **Làm sạch dữ liệu sơ sài**
   - ❌ Bỏ qua parse date, không kiểm tra duplicate, bỏ missing values bừa bãi
   - ✅ Chuẩn hóa kiểu dữ liệu, kiểm tra OHLC logic, giải thích quyết định xử lý

3. **Dùng Machine Learning cho có**
   - ❌ Chạy model mà không giải thích target dự đoán là gì
   - ✅ Định nghĩa rõ target, giải thích feature, báo cáo metric và hạn chế

4. **Copy code mà không hiểu**
   - ❌ Lấy code từ StackOverflow rồi chạy ngon lành nhưng không biết tại sao
   - ✅ Viết lại code mình, thêm comment, biết từng dòng làm gì

5. **Không tách phần công việc**
   - ❌ Cùng một người làm hết, vấn đáp chỉ người đó trả lời được
   - ✅ Mỗi người làm phần mình, hiểu phần nhau, có thể thay nhau

6. **Slide quá nhiều chữ**
   - ❌ Viết đầy đủ luận thuyết lên slide
   - ✅ Slide chỉ có tiêu đề + 1-2 biểu đồ, phần lớn thông tin từ miệng

---

## PHẦN 2: Chi Tiết Vai Trò Từng Thành Viên

### Thành Viên 1: Data Engineer

#### Mục Tiêu
Đưa dữ liệu từ CSV thô thành dữ liệu sạch, chuẩn hóa, sẵn sàng cho phân tích.

#### Công Việc Cụ Thể

**Week 1: Loading & Inspection**
```python
# Load dữ liệu
df = pd.read_csv("S&P 500 Stock Prices 2014-2017.csv")

# Check cấu trúc
print(df.shape)  # Có bao nhiêu dòng, cột?
print(df.columns)  # Tên cột là gì?
print(df.info())  # Kiểu dữ liệu?
print(df.head(10))  # Nhìn qua mấy dòng
```

**Kiểm Tra Dữ Liệu:**
- ✓ Có tất cả 7 cột: symbol, date, open, high, low, close, volume?
- ✓ Có bao nhiêu dòng? (khoảng 600K+)
- ✓ Có bao nhiêu mã cổ phiếu? (khoảng 500)
- ✓ Date range từ khi đến khi?

**Phase 2: Cleaning Pipeline**
```python
# 1. Parse date
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# 2. Convert numeric columns
for col in ["open", "high", "low", "close", "volume"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 3. Drop duplicates
df = df.drop_duplicates(subset=["symbol", "date"])

# 4. Sort by symbol and date
df = df.sort_values(["symbol", "date"])

# 5. Drop rows with missing critical values
df = df.dropna(subset=["symbol", "date", "close"])

# 6. Reset index
df.reset_index(drop=True, inplace=True)

# 7. Save cleaned data
df.to_csv("data/cleaned/cleaned_sp500.csv", index=False)
```

**Xác Thực:**
- Kiểm tra: high >= low, high >= open, high >= close, low <= open, low <= close
- Volume > 0 (hoặc ≥ 0 nếu chỉ định)?
- Không có dòng trùng lặp (symbol + date)?

#### Deliverables Phải Nộp
1. `notebooks/02_cleaning.ipynb` (código + giải thích mỗi bước)
2. `data/cleaned/cleaned_sp500.csv` (dữ liệu sạch)
3. Bảng so sánh "Before vs After" (mấy dòng dropped, mấy dòng còn, etc.)

#### Câu Hỏi Giảng Viên Có Thể Hỏi
- **Q: Tại sao phải convert date sang datetime?**
  A: Để dùng được time-series operations (groupby theo time period, rolling windows, sorting, plotting)

- **Q: Nếu có duplicate, xử lý thế nào?**
  A: Drop duplicates giữ lại first hoặc last tuỳ vào logic (nếu duplicate là lỗi data entry thì drop, nếu là multiple prices trong ngày thì chọn close price chính thức)

- **Q: Có bao nhiêu mã cổ phiếu?**
  A: (Trả lời số chính xác từ: `df['symbol'].nunique()`)

- **Q: Làm sao đảm bảo dữ liệu sạch đủ tin cậy cho bước sau?**
  A: Kiểm tra OHLC logic, không có negative volume, không có NaN trong cột critical, không duplicate symbol-date

---

### Thành Viên 2: Data Analyst

#### Mục Tiêu
Tính toán các chỉ số tài chính và phân tích mô tả để hiểu dữ liệu sâu hơn.

#### Công Việc Cụ Thể

**Feature Engineering:**
```python
# Daily Return (% change)
df["daily_return"] = df.groupby("symbol")["close"].pct_change()

# Price Range
df["price_range"] = df["high"] - df["low"]

# Moving Averages
df["ma_7"] = df.groupby("symbol")["close"].transform(
    lambda x: x.rolling(7, min_periods=1).mean()
)
df["ma_30"] = df.groupby("symbol")["close"].transform(
    lambda x: x.rolling(30, min_periods=1).mean()
)

# Volatility (rolling std of returns)
df["volatility_7"] = df.groupby("symbol")["daily_return"].transform(
    lambda x: x.rolling(7, min_periods=1).std()
)
```

**Phân Tích Mô Tả (Descriptive Analysis):**
```python
# Thống kê cơ bản
summary = df.groupby("symbol").agg({
    "close": ["mean", "std", "min", "max"],
    "daily_return": ["mean", "std"],
    "volume": "mean",
    "volatility_7": "mean"
}).round(4)

# Xếp hạng cổ phiếu
summary_sorted = summary.sort_values(("close", "mean"), ascending=False)
print(summary_sorted.head(10))  # Top 10 giá cao
```

**Phân Tích Return & Volatility:**
```python
# Return = mức thay đổi giá
# Công thức: (price_today - price_yesterday) / price_yesterday
# Ý nghĩa: mức % tăng/giảm

# Volatility = độ dao động
# Công thức: std(returns) over window
# Ý nghĩa: rủi ro (cao = giá nhảy cóc, thấp = ổn định)

# Xếp hạng theo return trung bình
top_return = df.groupby("symbol")["daily_return"].mean().nlargest(10)
bottom_return = df.groupby("symbol")["daily_return"].mean().nsmallest(10)

# Xếp hạng theo volatility
most_stable = df.groupby("symbol")["daily_return"].std().nsmallest(10)
most_volatile = df.groupby("symbol")["daily_return"].std().nlargest(10)
```

#### Deliverables
1. `notebooks/03_eda.ipynb` (feature engineering + analysis)
2. Bảng summary stats (mean close, std, return, volatility cho mỗi stock)
3. Top/Bottom rankings (stocks with highest return, highest volatility, most stable)

#### Câu Hỏi Giảng Viên Có Thể Hỏi
- **Q: Return khác gì so với price?**
  A: Price là giá tuyệt đối (ví dụ: $100). Return là % thay đổi (ví dụ: +2% hôm nay, -1% hôm kia). Return chuẩn hóa các cổ phiếu khác nhau để so sánh công bằng.

- **Q: Volatility được tính như thế nào?**
  A: Là độ lệch chuẩn (standard deviation) của daily returns trên một cửa sổ thời gian (7 ngày, 30 ngày). Cao = rủi ro cao, thấp = ổn định.

- **Q: Vì sao nên dùng log return hoặc percentage return?**
  A: Vì nó chuẩn hóa giá trị để so sánh. Một cổ phiếu $100 tăng $2 là 2%, còn $10 tăng $2 là 20%. Return % cho phép so sánh.

- **Q: Mã nào ổn định nhất và vì sao?**
  A: Là mã có volatility thấp nhất (std(return) = X%). Có thể là utility stocks, dividend stocks (ít biến động).

---

### Thành Viên 3: Visualization & Insight

#### Mục Tiêu
Biến dữ liệu thành biểu đồ dễ hiểu và viết insight có số liệu hỗ trợ.

#### Công Việc Cụ Thể

**Biểu Đồ Thiết Yếu:**

1. **Line Chart - Price Trends**
```python
# Xu hướng giá của 5 cổ phiếu lớn
top_symbols = ['AAPL', 'MSFT', 'JPM', 'JNJ', 'V']  # Ví dụ
sample_df = df[df['symbol'].isin(top_symbols)]

plt.figure(figsize=(14, 6))
for symbol in top_symbols:
    data = sample_df[sample_df['symbol'] == symbol]
    plt.plot(data['date'], data['close'], label=symbol, linewidth=2)

plt.title('Close Price Trends of Top 5 Stocks (2014-2017)', fontsize=14, fontweight='bold')
plt.xlabel('Date', fontsize=12)
plt.ylabel('Close Price ($)', fontsize=12)
plt.legend(loc='best')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('report/figures/01_price_trends.png', dpi=300, bbox_inches='tight')
plt.show()
```

**Insight:** "Stock AAPL increased from ~$80 (Jan 2014) to ~$170 (Dec 2017), a 112% gain, outperforming market average of XX%."

2. **Histogram - Return Distribution**
```python
plt.figure(figsize=(12, 5))
plt.hist(df['daily_return'].dropna() * 100, bins=100, edgecolor='black', alpha=0.7)
plt.title('Distribution of Daily Returns (2014-2017)', fontsize=14, fontweight='bold')
plt.xlabel('Daily Return (%)', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.axvline(df['daily_return'].mean() * 100, color='red', linestyle='--', 
            label=f'Mean = {df["daily_return"].mean()*100:.3f}%', linewidth=2)
plt.legend()
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('report/figures/02_return_distribution.png', dpi=300, bbox_inches='tight')
plt.show()
```

**Insight:** "Market returns are approximately normally distributed with slight negative skew, mean daily return of +0.05%, indicating slight positive bias over 4 years."

3. **Box Plot - Volatility Comparison**
```python
volatility_by_stock = df.groupby('symbol')['daily_return'].std()
top_20_volatile = volatility_by_stock.nlargest(20).index

plt.figure(figsize=(14, 6))
plt.boxplot([df[df['symbol'] == s]['daily_return'].dropna() * 100 
             for s in top_20_volatile],
            labels=top_20_volatile)
plt.title('Daily Return Distributions - Top 20 Most Volatile Stocks', 
          fontsize=14, fontweight='bold')
plt.xlabel('Stock Symbol', fontsize=12)
plt.ylabel('Daily Return (%)', fontsize=12)
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('report/figures/03_volatility_boxplot.png', dpi=300, bbox_inches='tight')
plt.show()
```

**Insight:** "Technology stocks (like AMD, NFLX) show 3x higher volatility than utility stocks (like ED, PEG), reflecting sector risk differences."

4. **Heatmap - Correlation**
```python
# Correlation giữa OHLCV
ohlc_cols = ['open', 'high', 'low', 'close', 'volume']
corr_matrix = df[ohlc_cols].corr()

plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, fmt='.3f', cmap='coolwarm', 
            center=0, vmin=-1, vmax=1, square=True, cbar_kws={'label': 'Correlation'})
plt.title('OHLCV Correlation Matrix', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('report/figures/04_correlation_heatmap.png', dpi=300, bbox_inches='tight')
plt.show()
```

**Insight:** "OHLC values have very high correlation (>0.95), as expected since they represent same trading day. Volume shows weak correlation with prices, suggesting non-linear relationship."

5. **Ranking Charts - Top/Bottom Performers**
```python
# Top 10 gains
top_gainers = (df.groupby('symbol')['close'].last() / 
               df.groupby('symbol')['close'].first() - 1).nlargest(10) * 100

plt.figure(figsize=(10, 6))
top_gainers.sort_values().plot(kind='barh', color='green', edgecolor='black')
plt.title('Top 10 Stocks by Total Return (2014-2017)', fontsize=14, fontweight='bold')
plt.xlabel('Total Return (%)', fontsize=12)
plt.ylabel('Stock Symbol', fontsize=12)
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('report/figures/05_top_gainers.png', dpi=300, bbox_inches='tight')
plt.show()
```

**Insight:** "NFLX achieved 1,800% return, while energy sector (XLE components) showed negative returns, reflecting tech boom and energy decline 2014-2017."

#### Insight Summary Template (1 trang)

```
EXECUTIVE INSIGHTS - S&P 500 STOCKS (2014-2017)

1. PRICE TRENDS
   - Top performers: NFLX (+1800%), AMZN (+500%), AAPL (+113%)
   - Worst performers: [List with %] 
   - Market average: [Calculate]
   
2. RETURN CHARACTERISTICS  
   - Average daily return: +0.05%
   - Distribution: Near-normal with slight negative skew
   - 95% of days range: -2% to +2%

3. VOLATILITY & RISK
   - Most stable stocks (volatility < 1%): [JNJ, PG, KO]
   - Highest risk stocks (volatility > 3%): [AMD, NFLX]
   - Risk/return tradeoff: Tech > Healthcare > Utilities

4. VOLUME-PRICE RELATIONSHIP
   - Weak correlation between volume and returns
   - High volume periods associated with > 0.5% move in either direction
   - Suggests volume alone cannot predict direction

5. TEMPORAL PATTERNS
   - [If any: seasonal effects, regime changes, volatility clustering]
   - No significant January effect observed
   - Market-wide volatility spikes: [Dates/Events]

6. INVESTMENT IMPLICATIONS
   - Conservative investors: Choose top 10 most stable (volatility < 1.5%)
   - Growth investors: High volatility stocks showed higher returns but with risk
   - Diversification: Low correlation between sectors suggests portfolio benefits
```

#### Deliverables
1. `notebooks/04_visualization.ipynb` (5-7 main charts with descriptions)
2. Chart PNG files in `report/figures/` (01_ to 07_)
3. `report/INSIGHTS_SUMMARY.txt` (1 page, 6 key insights with numbers)

#### Câu Hỏi Giảng Viên Có Thể Hỏi
- **Q: Tại sao dùng line chart ở đây mà không dùng bar chart?**
  A: Line chart thể hiện xu hướng thời gian (temporal flow), bar chart dùng để so sánh giữa categories. Price over time => line chart phù hợp hơn.

- **Q: Biểu đồ này cho thấy điều gì?**
  A: Phải có câu trả lời cụ thể với con số (ví dụ: "XYZ stock tăng 45% từ 2014-2017, vượt thị trường trung bình 12%")

- **Q: Insight nào là quan trọng nhất?**
  A: Phải định hướng theo mục tiêu (ví dụ: nếu mục tiêu là investment strategy => volatility ranking quan trọng nhất)

- **Q: Có bằng chứng định lượng nào cho kết luận này không?**
  A: Phải có con số từ biểu đồ hoặc bảng dữ liệu hỗ trợ mỗi kết luận

---

### Thành Viên 4: Machine Learning & Presentation

#### Mục Tiêu
Xây dựng mô hình dự đoán cơ bản, tổng hợp toàn bộ project thành presentation, luyện thuyết trình.

#### Công Việc Cụ Thể

**ML Model - Baseline Prediction:**

```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Prepare data
ml_df = df[['symbol', 'date', 'close', 'volume', 'daily_return', 
            'ma_7', 'ma_30', 'volatility_7']].dropna().copy()

# Define target: Next day's close price
ml_df['target'] = ml_df.groupby('symbol')['close'].shift(-1)
ml_df = ml_df.dropna(subset=['target'])

# Features
features = ['close', 'volume', 'daily_return', 'ma_7', 'ma_30', 'volatility_7']
X = ml_df[features]
y = ml_df['target']

# TIME-BASED SPLIT (not random!)
split_idx = int(len(ml_df) * 0.8)
X_train, X_test = X.iloc[:split_idx], X.iloc[split_idx:]
y_train, y_test = y.iloc[:split_idx], y.iloc[split_idx:]

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = model.score(X_test, y_test)

print(f"MAE: ${mae:.2f}")
print(f"RMSE: ${rmse:.2f}")
print(f"R² Score: {r2:.4f}")

# Feature importance
feature_importance = pd.DataFrame({
    'Feature': features,
    'Coefficient': model.coef_
}).sort_values('Coefficient', ascending=False)
print("\nFeature Importance:")
print(feature_importance)
```

**Model Interpretation:**
- **Target:** Predict next day's close price
- **Features:** Current OHLCV + technical indicators
- **Train/Test:** 80% historical / 20% recent (time-based split to avoid lookahead bias)
- **Baseline:** Linear regression is simple but interpretable
- **Limitations:** Only technical factors, no market sentiment or news, assumes past patterns hold

**Presentation Structure:**

```
SLIDE 1: Title Slide
- Project Title
- Team Members
- Date

SLIDE 2: Problem Statement (30 seconds)
- What question are we answering?
- Why does it matter?

SLIDE 3: Data Overview (1 min)
- Dataset: 600K+ records, 500 stocks, 2014-2017
- Columns: OHLCV
- Example: "AAPL data from Jan 2, 2014 to Dec 29, 2017"

SLIDE 4: Data Quality (1 min)
- Cleaning steps taken
- No missing values in critical columns
- OHLC validation: high >= low
- Key stat: "Processed 500+ stocks with zero duplicates"

SLIDE 5-7: EDA Highlights (3 min)
- Chart 1: Price trends (top 5 stocks)
- Chart 2: Return distribution
- Chart 3: Volatility ranking
- Key finding: "NFLX returned 1,800% vs S&P average 50%"

SLIDE 8-9: Key Insights (3 min)
- Insight 1: Tech > Traditional sectors
- Insight 2: Volatility-Return tradeoff
- Insight 3: Volume-Price relationship
- Each with supporting chart

SLIDE 10: ML Model Results (2 min)
- Target: Predict next day price
- Features: Last close, MA7, MA30, volatility
- Results: MAE = $X, RMSE = $Y, R² = Z%
- Interpretation: "Model explains Z% of variance; useful for baseline"

SLIDE 11: Investment Recommendations (2 min)
- Conservative: Choose low-volatility stocks
- Growth: Accept higher volatility for returns
- Diversification: Mix sectors to reduce risk

SLIDE 12: Conclusions & Future Work (1 min)
- What we learned
- Limitations (technical factors only)
- Future improvements (add sentiment, macro factors)

SLIDE 13: Q&A
- Thank you
- Open for questions
```

**Presentation Tips:**
- Total time: 10-12 minutes + 3-5 min Q&A
- Each person speaks 2-3 minutes
- Practice 2-3 times before presentation
- Have backup answers for common questions (see FAQ section below)

**FAQ & Standard Answers:**

| Question | Answer |
|----------|--------|
| Why this dataset? | Structured daily data, many stocks, financial relevance, good for time-series analysis |
| Data cleaning rationale? | Removed duplicates (signal errors), validated OHLC logic, converted date for time operations |
| Why linear regression? | Baseline model, interpretable, good for demo; can upgrade to ensemble/neural nets |
| Is the model good? | MAE of $X is reasonable (Z% of average price); main limitation: technical factors only |
| Can we trade with this? | No - model predicts short-term, but market has noise, sentiment, macro factors not captured |
| Which stock should I buy? | Depends on risk tolerance - low volatility stocks safer, high volatility higher potential return |
| How would you improve? | Add sentiment analysis, macro indicators (interest rates, VIX), larger feature set, ensemble models |
| Time-based split vs random? | Time data has temporal dependency - training on recent = lookahead bias. Must split chronologically. |

#### Deliverables
1. `notebooks/05_ml.ipynb` (feature eng + model + evaluation)
2. `slides/final.pptx` (12-13 slides, all team sections)
3. `presentations/SCRIPT.txt` (5-7 minute talking points)
4. `presentations/FAQ.md` (10+ Q&A prepared)

#### Câu Hỏi Giảng Viên Có Thể Hỏi
- **Q: Em dự đoán cái gì?**
  A: Giá đóng cửa ngày kế tiếp, dựa trên giá, volume, return, moving averages, volatility của ngày hiện tại.

- **Q: Vì sao chọn Linear Regression?**
  A: Đơn giản (dễ hiểu), nhanh (tốt cho demo), interpretable (xem coefficient). Có thể upgrade sang XGBoost, LSTM sau.

- **Q: Metric nào dùng để đánh giá?**
  A: MAE (Mean Absolute Error) = sai số trung bình, RMSE = penalize lỗi lớn hơn, R² = % variance explained.

- **Q: Mô hình có ý nghĩa thực tế không?**
  A: Tham khảo được nhưng không đủ - bỏ qua sentiment, tin tức, macro factors. Nên kết hợp với các factor khác.

---

## PHẦN 3: Timeline Chi Tiết

| Week | Phase | Lead | Key Activities | Output |
|------|-------|------|-----------------|--------|
| 1 | Data Understanding | Eng | Load data, check schema, count rows/symbols | `01_notebook` |
| 1 | Data Cleaning | Eng | Parse dates, validate OHLC, remove dups, save CSV | `cleaned_sp500.csv` |
| 2 | EDA | Analyst | Engineer features (return, volatility, MA), compute stats | `03_notebook` + tables |
| 2 | Visualization | Viz | Create 5-7 key charts with captions | `04_notebook` + PNGs |
| 3 | ML Modeling | ML Lead | Build baseline model, evaluate metrics | `05_notebook` + results |
| 3 | Storytelling | All | Write insights, consolidate findings, create outline | Script + narrative |
| 4 | Presentation | ML Lead | Build slides, assign speaker parts, rehearse | `final.pptx` + script |
| 4 | Final Rehearsal | All | Mock presentation, Q&A practice, polish | Ready for presentation |

---

## PHẦN 4: Checklist Hoàn Thiện Trước Khi Nộp

### ✅ Checklist Kỹ Thuật
- [ ] File dữ liệu gốc không bị sửa (S&P 500 Stock Prices 2014-2017.csv vẫn nguyên vẹn)
- [ ] File dữ liệu sạch được tạo (cleaned_sp500.csv)
- [ ] Cột date đã được convert sang datetime
- [ ] Không có duplicate theo (symbol, date)
- [ ] Missing values đã được xử lý + có giải thích
- [ ] OHLC logic được kiểm tra (high >= others, low <= others)
- [ ] Features đã được engineer (return, volatility, MA)
- [ ] Mỗi notebook chạy từ đầu đến cuối không lỗi
- [ ] Toàn bộ biểu đồ đã lưu thành ảnh (PNG, dpi=300)
- [ ] Mô hình sử dụng time-based split (không random split)

### ✅ Checklist Nội Dung
- [ ] Có mục tiêu phân tích rõ ràng (câu hỏi đang trả lời)
- [ ] EDA đủ sâu (không chỉ `.describe()`)
- [ ] Có ít nhất 5 insight chính + con số hỗ trợ
- [ ] Tất cả kết luận được hỗ trợ bởi dữ liệu (không cảm tính)
- [ ] ML model có giải thích (target, features, metric, limitation)
- [ ] Có khuyến nghị đầu tư cụ thể
- [ ] Giải thích được tại sao bỏ/giữ các bước xử lý

### ✅ Checklist Trình Bày
- [ ] Slide title rõ ràng (không chứa "Project" hay "Analysis" chung chung)
- [ ] Mỗi slide một ý chính
- [ ] Ít chữ (< 50% trang), nhiều hình
- [ ] Font, màu, bố cục nhất quán toàn bộ deck
- [ ] Biểu đồ có tiêu đề, nhãn trục, chú thích
- [ ] Có slide kết luận cuối (không kết ở slide Q&A)
- [ ] Tổng thời gian 10-12 phút (không quá 15 phút)
- [ ] Mỗi team member nói 2-3 phút (không ai hơn 5 phút)

### ✅ Checklist Làm Việc Nhóm
- [ ] Phân công rõ (ai làm notebook nào, ai nói slide nào)
- [ ] Mỗi người hiểu phần mình (có thể trả lời câu hỏi về phần mình)
- [ ] Không chỉ một người làm hết
- [ ] Tất cả code được review (không ai copy-paste mù quáng)
- [ ] Có ít nhất 2 lần rehearsal trước presentation

---

## Lưu Ý Cuối Cùng

✨ **Chất lượng > Số lượng:** Một biểu đồ tốt với insight rõ ràng hơn 10 biểu đồ bừa bãi.

✨ **Story Matters:** Giảng viên muốn nghe câu chuyện, không chỉ kỹ thuật.

✨ **Numbers Support:** Mỗi kết luận phải có con số từ dữ liệu.

✨ **Team Unity:** Presentation là của nhóm, không phải của cá nhân.

✨ **Practice Makes Perfect:** Luyện tập là chìa khóa để thuyết trình tốt.

---

**Chúc nhóm thành công! 🚀**
