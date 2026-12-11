import json
import os
import re
import time
import unicodedata
from datetime import datetime, timezone
import yfinance as yf

# Universo inicial de activos (puedes ampliarlo con cientos de tickers)
UNIVERSE = [
    # Acciones España (BME)
    {"ticker": "IBE.MC", "name": "Iberdrola", "category": "Acción", "market": "BME", "country": "ES"},
    {"ticker": "SAN.MC", "name": "Banco Santander", "category": "Acción", "market": "BME", "country": "ES"},
    {"ticker": "BBVA.MC", "name": "BBVA", "category": "Acción", "market": "BME", "country": "ES"},
    {"ticker": "ITX.MC", "name": "Inditex", "category": "Acción", "market": "BME", "country": "ES"},
    {"ticker": "REP.MC", "name": "Repsol", "category": "Acción", "market": "BME", "country": "ES"},
    {"ticker": "TEF.MC", "name": "Telefónica", "category": "Acción", "market": "BME", "country": "ES"},
    {"ticker": "ENG.MC", "name": "Enagás", "category": "Acción", "market": "BME", "country": "ES"},
    {"ticker": "RED.MC", "name": "Redeia", "category": "Acción", "market": "BME", "country": "ES"},

    # Acciones EE. UU. (Dividend Kings & Blue Chips)
    {"ticker": "KO", "name": "The Coca-Cola Company", "category": "Acción", "market": "NYSE", "country": "US"},
    {"ticker": "JNJ", "name": "Johnson & Johnson", "category": "Acción", "market": "NYSE", "country": "US"},
    {"ticker": "O", "name": "Realty Income", "category": "Acción", "market": "NYSE", "country": "US"},
    {"ticker": "PG", "name": "Procter & Gamble", "category": "Acción", "market": "NYSE", "country": "US"},
    {"ticker": "PEP", "name": "PepsiCo", "category": "Acción", "market": "NASDAQ", "country": "US"},
    {"ticker": "ABBV", "name": "AbbVie", "category": "Acción", "market": "NYSE", "country": "US"},
    {"ticker": "MSFT", "name": "Microsoft", "category": "Acción", "market": "NASDAQ", "country": "US"},

    # ETFs UCITS Europeos
    {"ticker": "VWCE.DE", "name": "Vanguard FTSE All-World UCITS ETF", "category": "ETF", "market": "XETRA", "country": "EU"},
    {"ticker": "CSPX.L", "name": "iShares Core S&P 500 UCITS ETF", "category": "ETF", "market": "LSE", "country": "EU"},
    {"ticker": "EUNL.DE", "name": "iShares Core MSCI World UCITS ETF", "category": "ETF", "market": "XETRA", "country": "EU"},
    {"ticker": "VHYL.DE", "name": "Vanguard FTSE All-World High Dividend Yield UCITS", "category": "ETF", "market": "XETRA", "country": "EU"},
    {"ticker": "JEGP.DE", "name": "JPMorgan Global Equity Premium Income UCITS", "category": "ETF", "market": "XETRA", "country": "EU"},
]


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[-\s]+", "-", text).strip("-")


def safe_round(val, decimals=2):
    if val is None:
        return None
    try:
        return round(float(val), decimals)
    except (ValueError, TypeError):
        return None


def build_spanish_summary(asset: dict) -> str:
    name = asset["name"]
    ticker = asset["ticker"]
    market = asset["market"]
    price = asset["price"]
    curr = asset["currency"]
    div_yield = asset["dividendYield"]

    if asset["category"] == "ETF":
        ter = asset.get("ter")
        ter_txt = f"con un ratio de gastos corrientes (TER) del {ter}% anual" if ter else "de gestión indexada"
        div_txt = (
            f"Ofrece una rentabilidad por distribución estimada del {div_yield}%."
            if div_yield and div_yield > 0
            else "Es un fondo de acumulación que reinvierte automáticamente los dividendos en el valor liquidativo."
        )
        return (
            f"{name} ({ticker}) es un fondo cotizado (ETF) negociado en {market} {ter_txt}. "
            f"Su cotización actual se sitúa en {price} {curr}. {div_txt}"
        )

    pe = asset.get("peRatio")
    payout = asset.get("payoutRatio")
    sector = asset.get("sector") or "el mercado global"
    pe_txt = f"cotiza a un PER de {pe} veces beneficios" if pe else "mantiene una valoración seguida por el consenso institucional"
    div_txt = (
        f"distribuye un dividendo anual estimado del {div_yield}% (payout del {payout}%)."
        if div_yield and div_yield > 0 and payout
        else (
            f"ofrece una rentabilidad por dividendo anual del {div_yield}%."
            if div_yield and div_yield > 0
            else "prioriza actualmente la reinversión de capital frente al reparto de dividendo."
        )
    )
    return (
        f"{name} ({ticker}) es una compañía cotizada en {market} dentro del sector {sector}. "
        f"Con un precio de {price} {curr}, {pe_txt} y {div_txt}"
    )


def fetch_asset_data(item: dict) -> dict | None:
    ticker_symbol = item["ticker"]
    print(f"Descargando datos de {ticker_symbol}...")

    try:
        tk = yf.Ticker(ticker_symbol)
        info = tk.info or {}

        hist_1m = tk.history(period="1mo")
        if hist_1m.empty:
            print(f"  [AVISO] Sin historial de precios para {ticker_symbol}")
            return None

        current_price = float(hist_1m["Close"].iloc[-1])
        prev_close = float(hist_1m["Close"].iloc[-2]) if len(hist_1m) > 1 else current_price
        change_pct = ((current_price - prev_close) / prev_close) * 100 if prev_close else 0.0

        hist_1y = tk.history(period="1y", interval="1mo")
        price_history = [
            {
                "date": idx.strftime("%Y-%m"),
                "close": round(float(row["Close"]), 2),
            }
            for idx, row in hist_1y.iterrows()
            if row["Close"] == row["Close"]
        ]

        divs = tk.dividends
        dividend_history = []
        if divs is not None and not divs.empty:
            annual_divs = divs.groupby(divs.index.year).sum()
            for year, total in annual_divs.tail(6).items():
                dividend_history.append({"year": int(year), "amount": round(float(total), 3)})

        div_rate = info.get("dividendRate") or info.get("trailingAnnualDividendRate")
        raw_yield = info.get("dividendYield")
        if div_rate and current_price > 0:
            div_yield = round((float(div_rate) / current_price) * 100, 2)
        elif raw_yield:
            div_yield = round(float(raw_yield) * 100, 2) if float(raw_yield) < 0.35 else round(float(raw_yield), 2)
        else:
            div_yield = 0.0

        raw_payout = info.get("payoutRatio")
        payout_ratio = round(float(raw_payout) * 100, 1) if raw_payout and float(raw_payout) < 5 else None

        ex_div_ts = info.get("exDividendDate")
        ex_div_date = (
            datetime.fromtimestamp(ex_div_ts, tz=timezone.utc).strftime("%Y-%m-%d")
            if isinstance(ex_div_ts, (int, float))
            else None
        )

        raw_ter = info.get("annualReportExpenseRatio") or info.get("netExpenseRatio")
        ter = round(float(raw_ter) * 100, 2) if raw_ter and float(raw_ter) < 0.1 else safe_round(raw_ter, 2)

        asset = {
            "ticker": ticker_symbol,
            "slug": slugify(f"{item['name']}-{ticker_symbol.split('.')[0]}"),
            "name": item["name"],
            "category": item["category"],
            "market": item["market"],
            "country": item["country"],
            "sector": info.get("sector") or ("Indexado / ETF" if item["category"] == "ETF" else "General"),
            "currency": info.get("currency", "EUR" if item["country"] in ["ES", "EU"] else "USD"),
            "price": round(current_price, 2),
            "changePercent": round(change_pct, 2),
            "marketCap": info.get("marketCap") or info.get("totalAssets"),
            "dividendYield": div_yield,
            "dividendRate": safe_round(div_rate, 3),
            "payoutRatio": payout_ratio,
            "exDividendDate": ex_div_date,
            "peRatio": safe_round(info.get("trailingPE"), 2),
            "forwardPE": safe_round(info.get("forwardPE"), 2),
            "priceToBook": safe_round(info.get("priceToBook"), 2),
            "ter": ter,
            "priceHistory": price_history,
            "dividendHistory": dividend_history,
            "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }

        asset["summaryEs"] = build_spanish_summary(asset)
        return asset

    except Exception as exc:
        print(f"  [ERROR] Fallo procesando {ticker_symbol}: {exc}")
        return None


def main():
    os.makedirs("src/data", exist_ok=True)
    results = []

    for item in UNIVERSE:
        data = fetch_asset_data(item)
        if data:
            results.append(data)
        time.sleep(0.6)

    output = {
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "totalAssets": len(results),
        "assets": results,
    }

    with open("src/data/assets.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"\nCompletado: {len(results)}/{len(UNIVERSE)} activos guardados en src/data/assets.json")


if __name__ == "__main__":
    main()
