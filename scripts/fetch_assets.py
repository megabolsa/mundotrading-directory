import json
import math
import os
import re
import time
import unicodedata
from datetime import datetime, timedelta, timezone
import yfinance as yf

IBEX35_TICKERS = {
    "ANA.MC", "ANE.MC", "ACX.MC", "ACS.MC", "AENA.MC", "AMS.MC", "MTS.MC",
    "SAB.MC", "SAN.MC", "BKT.MC", "BBVA.MC", "CABK.MC", "CLNX.MC", "COL.MC",
    "ENG.MC", "ELE.MC", "FER.MC", "FDR.MC", "GRF.MC", "IAG.MC", "IBE.MC",
    "ITX.MC", "IDR.MC", "ROVI.MC", "LOG.MC", "MAP.MC", "MRL.MC", "NTGY.MC",
    "PUIG.MC", "RED.MC", "REP.MC", "SCYR.MC", "SLR.MC", "TEF.MC", "UNI.MC",
}

UNIVERSE = [
    # --- IBEX 35 (35 valores) ---
    {"ticker": "ANA.MC", "name": "Acciona"},
    {"ticker": "ANE.MC", "name": "Acciona Energía"},
    {"ticker": "ACX.MC", "name": "Acerinox"},
    {"ticker": "ACS.MC", "name": "ACS"},
    {"ticker": "AENA.MC", "name": "Aena"},
    {"ticker": "AMS.MC", "name": "Amadeus IT Group"},
    {"ticker": "MTS.MC", "name": "ArcelorMittal"},
    {"ticker": "SAB.MC", "name": "Banco Sabadell"},
    {"ticker": "SAN.MC", "name": "Banco Santander"},
    {"ticker": "BKT.MC", "name": "Bankinter"},
    {"ticker": "BBVA.MC", "name": "BBVA"},
    {"ticker": "CABK.MC", "name": "CaixaBank"},
    {"ticker": "CLNX.MC", "name": "Cellnex Telecom"},
    {"ticker": "COL.MC", "name": "Colonial SFL"},
    {"ticker": "ENG.MC", "name": "Enagás"},
    {"ticker": "ELE.MC", "name": "Endesa"},
    {"ticker": "FER.MC", "name": "Ferrovial"},
    {"ticker": "FDR.MC", "name": "Fluidra"},
    {"ticker": "GRF.MC", "name": "Grifols"},
    {"ticker": "IAG.MC", "name": "IAG"},
    {"ticker": "IBE.MC", "name": "Iberdrola"},
    {"ticker": "ITX.MC", "name": "Inditex"},
    {"ticker": "IDR.MC", "name": "Indra Sistemas"},
    {"ticker": "ROVI.MC", "name": "Laboratorios Rovi"},
    {"ticker": "LOG.MC", "name": "Logista"},
    {"ticker": "MAP.MC", "name": "Mapfre"},
    {"ticker": "MRL.MC", "name": "Merlin Properties"},
    {"ticker": "NTGY.MC", "name": "Naturgy"},
    {"ticker": "PUIG.MC", "name": "Puig Brands"},
    {"ticker": "RED.MC", "name": "Redeia"},
    {"ticker": "REP.MC", "name": "Repsol"},
    {"ticker": "SCYR.MC", "name": "Sacyr"},
    {"ticker": "SLR.MC", "name": "Solaria"},
    {"ticker": "TEF.MC", "name": "Telefónica"},
    {"ticker": "UNI.MC", "name": "Unicaja"},

    # --- RESTO DEL MERCADO CONTINUO ESPAÑOL (BME) ---
    {"ticker": "ADZ.MC", "name": "Adolfo Domínguez"},
    {"ticker": "AEDAS.MC", "name": "AEDAS Homes"},
    {"ticker": "AIR.MC", "name": "Airbus"},
    {"ticker": "AI.MC", "name": "Airtificial Intelligence"},
    {"ticker": "ALNT.MC", "name": "Alantra Partners"},
    {"ticker": "ALM.MC", "name": "Almirall"},
    {"ticker": "AMP.MC", "name": "Amper"},
    {"ticker": "EAT.MC", "name": "AmRest Holdings"},
    {"ticker": "APAM.MC", "name": "Aperam"},
    {"ticker": "ARM.MC", "name": "Árima Real Estate"},
    {"ticker": "A3M.MC", "name": "Atresmedia"},
    {"ticker": "ATRY.MC", "name": "Atrys Health"},
    {"ticker": "ADX.MC", "name": "Audax Renovables"},
    {"ticker": "AZK.MC", "name": "Azkoyen"},
    {"ticker": "BKY.MC", "name": "Berkeley Energía"},
    {"ticker": "RIO.MC", "name": "Bodegas Riojanas"},
    {"ticker": "BAIN.MC", "name": "Borges Agricultural"},
    {"ticker": "CAF.MC", "name": "CAF"},
    {"ticker": "GCO.MC", "name": "Catalana Occidente"},
    {"ticker": "CMO.MC", "name": "Cementos Molins"},
    {"ticker": "CIE.MC", "name": "CIE Automotive"},
    {"ticker": "CBAV.MC", "name": "Clínica Baviera"},
    {"ticker": "CCEP.MC", "name": "Coca-Cola Europacific Partners"},
    {"ticker": "ALB.MC", "name": "Corporación Financiera Alba"},
    {"ticker": "OLE.MC", "name": "Deoleo"},
    {"ticker": "DIA.MC", "name": "DIA"},
    {"ticker": "MDF.MC", "name": "Duro Felguera"},
    {"ticker": "EBRO.MC", "name": "Ebro Foods"},
    {"ticker": "EDR.MC", "name": "eDreams ODIGEO"},
    {"ticker": "ENO.MC", "name": "Elecnor"},
    {"ticker": "ENC.MC", "name": "Ence Energía y Celulosa"},
    {"ticker": "ECR.MC", "name": "Ercros"},
    {"ticker": "EZE.MC", "name": "Ezentis"},
    {"ticker": "FAE.MC", "name": "Faes Farma"},
    {"ticker": "FCC.MC", "name": "FCC"},
    {"ticker": "GALQ.MC", "name": "GAM"},
    {"ticker": "GEST.MC", "name": "Gestamp Automoción"},
    {"ticker": "DOM.MC", "name": "Global Dominion"},
    {"ticker": "GRE.MC", "name": "Grenergy Renovables"},
    {"ticker": "GSJ.MC", "name": "Grupo San José"},
    {"ticker": "HBX.MC", "name": "HBX Group"},
    {"ticker": "IBG.MC", "name": "Iberpapel Gestión"},
    {"ticker": "ISUR.MC", "name": "Inmobiliaria del Sur"},
    {"ticker": "RJF.MC", "name": "Laboratorios Reig Jofre"},
    {"ticker": "LRE.MC", "name": "Lar España"},
    {"ticker": "LDA.MC", "name": "Línea Directa Aseguradora"},
    {"ticker": "LGT.MC", "name": "Lingotes Especiales"},
    {"ticker": "MEL.MC", "name": "Meliá Hotels International"},
    {"ticker": "MVC.MC", "name": "Metrovacesa"},
    {"ticker": "MCM.MC", "name": "Miquel y Costas"},
    {"ticker": "MTB.MC", "name": "Montebalito"},
    {"ticker": "NTH.MC", "name": "Naturhouse Health"},
    {"ticker": "HOME.MC", "name": "Neinor Homes"},
    {"ticker": "NXT.MC", "name": "Nextil"},
    {"ticker": "NEA.MC", "name": "Nicolás Correa"},
    {"ticker": "NYE.MC", "name": "Nyesa Valores"},
    {"ticker": "OHLA.MC", "name": "OHLA"},
    {"ticker": "ORY.MC", "name": "Oryzon Genomics"},
    {"ticker": "PHM.MC", "name": "PharmaMar"},
    {"ticker": "PRM.MC", "name": "Prim"},
    {"ticker": "PRS.MC", "name": "Prisa"},
    {"ticker": "PSG.MC", "name": "Prosegur"},
    {"ticker": "CASH.MC", "name": "Prosegur Cash"},
    {"ticker": "RLIA.MC", "name": "Realia Business"},
    {"ticker": "R4.MC", "name": "Renta 4 Banco"},
    {"ticker": "REN.MC", "name": "Renta Corporación"},
    {"ticker": "SOL.MC", "name": "Soltec Power Holdings"},
    {"ticker": "SQRL.MC", "name": "Squirrel Media"},
    {"ticker": "TLGO.MC", "name": "Talgo"},
    {"ticker": "TRE.MC", "name": "Técnicas Reunidas"},
    {"ticker": "TUB.MC", "name": "Tubacex"},
    {"ticker": "TRG.MC", "name": "Tubos Reunidos"},
    {"ticker": "VID.MC", "name": "Vidrala"},
    {"ticker": "VIS.MC", "name": "Viscofan"},
    {"ticker": "VOC.MC", "name": "Vocento"},
]

RECOMMENDATION_MAP = {
    "strong_buy": "Compra fuerte",
    "buy": "Comprar",
    "hold": "Mantener",
    "underperform": "Infraponderar",
    "sell": "Vender",
}


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[-\s]+", "-", text).strip("-")


def safe_round(val, decimals=2):
    if val is None:
        return None
    try:
        num = float(val)
        if math.isnan(num) or math.isinf(num):
            return None
        return round(num, decimals)
    except (ValueError, TypeError):
        return None


def safe_pct(val, decimals=2):
    """Convierte ratios decimales de Yahoo Finance (ej. 0.145 -> 14.5%) con seguridad."""
    num = safe_round(val, 6)
    if num is None:
        return None
    return safe_round(num * 100, decimals)


def format_ts_date(ts) -> str | None:
    if isinstance(ts, (int, float)) and not math.isnan(ts) and ts > 0:
        try:
            return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d")
        except Exception:
            return None
    return None


def sanitize_json(obj):
    if isinstance(obj, float):
        return None if (math.isnan(obj) or math.isinf(obj)) else obj
    if isinstance(obj, dict):
        return {k: sanitize_json(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [sanitize_json(v) for v in obj]
    return obj


def calc_period_return(candles: list, days_back: int | None = None, ytd: bool = False) -> dict | None:
    if len(candles) < 2:
        return None

    latest_dt = datetime.strptime(candles[-1][0], "%Y-%m-%d")
    latest_close = candles[-1][4]
    earliest_dt = datetime.strptime(candles[0][0], "%Y-%m-%d")

    base_candle = None
    if ytd:
        prev_year_candles = [c for c in candles if datetime.strptime(c[0], "%Y-%m-%d").year < latest_dt.year]
        if prev_year_candles:
            base_candle = prev_year_candles[-1]
        else:
            base_candle = candles[0]
    elif days_back is not None:
        target_dt = latest_dt - timedelta(days=days_back)
        if earliest_dt > target_dt + timedelta(days=20):
            return None
        candidates = [c for c in candles if datetime.strptime(c[0], "%Y-%m-%d") <= target_dt]
        base_candle = candidates[-1] if candidates else candles[0]

    if not base_candle or not base_candle[4] or base_candle[4] == 0:
        return None

    base_price = base_candle[4]
    diff_eur = safe_round(latest_close - base_price, 2)
    diff_pct = safe_round(((latest_close - base_price) / base_price) * 100, 2)
    return {
        "baseDate": base_candle[0],
        "basePrice": safe_round(base_price, 2),
        "diffEur": diff_eur,
        "pct": diff_pct,
    }


def build_spanish_summary(asset: dict) -> str:
    name = asset["name"]
    ticker = asset["ticker"]
    index_name = asset["index"]
    price = asset["price"]
    curr = asset["currency"]
    div_yield = asset["dividendYield"]
    pe = asset.get("peRatio")
    payout = asset.get("payoutRatio")
    sector = asset.get("sector") or "la bolsa española"

    pe_txt = f"cotiza con un PER de {pe} veces beneficios" if pe else "presenta una valoración seguida por el mercado"
    div_txt = (
        f"distribuye un dividendo anual estimado del {div_yield}% (payout del {payout}%)."
        if div_yield and div_yield > 0 and payout
        else (
            f"ofrece una rentabilidad por dividendo anual del {div_yield}%."
            if div_yield and div_yield > 0
            else "no registra actualmente reparto de dividendo ordinario."
        )
    )
    return (
        f"{name} ({ticker}) es una compañía cotizada en el {index_name} dentro del sector {sector}. "
        f"Con una cotización de {price} {curr}, {pe_txt} y {div_txt}"
    )


def fetch_asset_data(item: dict) -> dict | None:
    ticker_symbol = item["ticker"]
    is_ibex = ticker_symbol in IBEX35_TICKERS

    try:
        tk = yf.Ticker(ticker_symbol)

        # 1. Historial de velas diarias (3 años)
        hist_3y = tk.history(period="3y", interval="1d")
        if hist_3y is None or hist_3y.empty:
            print(f"  [OMITIDO] Sin velas para {ticker_symbol}")
            return None

        candles = []
        for idx, row in hist_3y.iterrows():
            o_val = safe_round(row["Open"], 3)
            h_val = safe_round(row["High"], 3)
            l_val = safe_round(row["Low"], 3)
            c_val = safe_round(row["Close"], 3)
            if None not in (o_val, h_val, l_val, c_val):
                candles.append([idx.strftime("%Y-%m-%d"), o_val, h_val, l_val, c_val])

        if not candles:
            return None

        current_price = safe_round(candles[-1][4], 2)
        prev_close = safe_round(candles[-2][4], 2) if len(candles) > 1 else current_price
        change_pct = safe_round(((current_price - prev_close) / prev_close) * 100, 2) if prev_close else 0.0

        # Rentabilidades acumuladas por plazos
        returns = {
            "7d": calc_period_return(candles, days_back=7),
            "1m": calc_period_return(candles, days_back=30),
            "3m": calc_period_return(candles, days_back=90),
            "6m": calc_period_return(candles, days_back=180),
            "ytd": calc_period_return(candles, ytd=True),
            "1y": calc_period_return(candles, days_back=365),
            "3y": calc_period_return(candles, days_back=1090),
        }
        return_12m = returns["1y"]["pct"] if returns["1y"] else None

        # 2. Metadatos fundamentales y consenso de analistas
        info = {}
        try:
            info = tk.info or {}
        except Exception:
            info = {}

        # 3. Historial de dividendos (cantidad total pagada por acción cada año)
        dividend_history = []
        div_rate = safe_round(info.get("dividendRate") or info.get("trailingAnnualDividendRate"), 3)
        try:
            divs = tk.dividends
            if divs is not None and not divs.empty:
                annual_divs = divs.groupby(divs.index.year).sum()
                for year, total in annual_divs.tail(6).items():
                    d_val = safe_round(total, 3)
                    if d_val is not None:
                        dividend_history.append({"year": int(year), "amount": d_val})

                if div_rate is None:
                    one_year_ago = datetime.now(timezone.utc).timestamp() - 365 * 86400
                    recent = [
                        float(v)
                        for ts, v in divs.items()
                        if ts.timestamp() >= one_year_ago and not math.isnan(float(v))
                    ]
                    if recent:
                        div_rate = safe_round(sum(recent), 3)
        except Exception:
            pass

        raw_yield = safe_round(info.get("dividendYield"), 4)
        if div_rate and current_price > 0:
            div_yield = safe_round((div_rate / current_price) * 100, 2) or 0.0
        elif raw_yield is not None:
            div_yield = safe_round(raw_yield * 100, 2) if raw_yield < 0.35 else safe_round(raw_yield, 2)
            div_yield = div_yield or 0.0
        else:
            div_yield = 0.0

        raw_payout = safe_round(info.get("payoutRatio"), 4)
        payout_ratio = safe_round(raw_payout * 100, 1) if (raw_payout is not None and raw_payout < 5) else None

        ex_div_date = format_ts_date(info.get("exDividendDate"))
        div_pay_date = format_ts_date(info.get("dividendDate"))

        raw_cap = info.get("marketCap")
        market_cap = int(raw_cap) if isinstance(raw_cap, (int, float)) and not math.isnan(raw_cap) else None

        # Consenso de analistas
        target_mean = safe_round(info.get("targetMeanPrice"), 2)
        target_high = safe_round(info.get("targetHighPrice"), 2)
        target_low = safe_round(info.get("targetLowPrice"), 2)
        analyst_count = info.get("numberOfAnalystOpinions")
        rec_raw = (info.get("recommendationKey") or "").lower()
        rec_label = RECOMMENDATION_MAP.get(rec_raw)
        upside_pct = (
            safe_round(((target_mean - current_price) / current_price) * 100, 2)
            if (target_mean and current_price > 0)
            else None
        )

        # Empleados y sede corporativa
        employees = info.get("fullTimeEmployees")
        employees_int = int(employees) if isinstance(employees, (int, float)) and not math.isnan(employees) else None
        city = info.get("city")
        country_name = "España" if (info.get("country") in (None, "Spain")) else info.get("country")
        headquarters = f"{city}, {country_name}" if city else country_name

        asset = {
            "ticker": ticker_symbol,
            "slug": slugify(f"{item['name']}-{ticker_symbol.split('.')[0]}"),
            "name": item["name"],
            "category": "Acción",
            "market": "BME",
            "index": "IBEX 35" if is_ibex else "Mercado Continuo",
            "isIbex35": is_ibex,
            "inContinuo": True,
            "country": "ES",
            "sector": info.get("sector") or "Mercado Español",
            "industry": info.get("industry") or "Cotizada BME",
            "website": info.get("website"),
            "employees": employees_int,
            "headquarters": headquarters,
            "currency": info.get("currency") or "EUR",
            "price": current_price,
            "changePercent": change_pct if change_pct is not None else 0.0,
            "return12m": return_12m,
            "returns": returns,
            "marketCap": market_cap,
            "dividendYield": div_yield,
            "dividendRate": div_rate,
            "payoutRatio": payout_ratio,
            "exDividendDate": ex_div_date,
            "dividendDate": div_pay_date,
            "peRatio": safe_round(info.get("trailingPE") or info.get("forwardPE"), 2),
            "priceToBook": safe_round(info.get("priceToBook"), 2),
            "trailingEps": safe_round(info.get("trailingEps"), 2),
            "roe": safe_pct(info.get("returnOnEquity"), 2),
            "debtToEquity": safe_round(info.get("debtToEquity"), 1),
            "profitMargin": safe_pct(info.get("profitMargins"), 2),
            "evToEbitda": safe_round(info.get("enterpriseToEbitda"), 2),
            "analystConsensus": {
                "targetMean": target_mean,
                "targetHigh": target_high,
                "targetLow": target_low,
                "count": int(analyst_count) if isinstance(analyst_count, (int, float)) else None,
                "recommendation": rec_label,
                "upsidePercent": upside_pct,
            },
            "candles": candles,
            "dividendHistory": dividend_history,
            "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }

        asset["summaryEs"] = build_spanish_summary(asset)
        print(f"  [OK] {ticker_symbol} ({current_price} EUR)")
        return sanitize_json(asset)

    except Exception as exc:
        print(f"  [ERROR] {ticker_symbol}: {exc}")
        return None


def main():
    os.makedirs("src/data", exist_ok=True)
    results = []
    seen = set()

    for item in UNIVERSE:
        if item["ticker"] in seen:
            continue
        seen.add(item["ticker"])
        data = fetch_asset_data(item)
        if data:
            results.append(data)
        time.sleep(0.5)

    results.sort(key=lambda x: x["name"].lower())

    output = sanitize_json({
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "totalAssets": len(results),
        "assets": results,
    })

    with open("src/data/assets.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, separators=(",", ":"), allow_nan=False)

    print(f"\nCompletado: {len(results)} acciones españolas guardadas.")


if __name__ == "__main__":
    main()
