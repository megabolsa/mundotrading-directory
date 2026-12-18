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

DAX40_TICKERS = {
    "ADS.DE", "AIR.DE", "ALV.DE", "BAS.DE", "BAYN.DE", "BEI.DE", "BMW.DE",
    "BNR.DE", "CBK.DE", "CON.DE", "DTG.DE", "DBK.DE", "DB1.DE", "DHL.DE",
    "DTE.DE", "EOAN.DE", "FRE.DE", "FME.DE", "G1A.DE", "HNR1.DE", "HEI.DE",
    "HEN3.DE", "IFX.DE", "MBG.DE", "MRK.DE", "MTX.DE", "MUV2.DE", "PAH3.DE",
    "QIA.DE", "RHM.DE", "RWE.DE", "SAP.DE", "G24.DE", "SIE.DE", "ENR.DE",
    "SHL.DE", "SY1.DE", "VOW3.DE", "VNA.DE", "ZAL.DE",
}

EUROSTOXX50_TICKERS = {
    "BBVA.MC", "IBE.MC", "ITX.MC", "SAN.MC",
    "ADS.DE", "AIR.DE", "ALV.DE", "BAS.DE", "BAYN.DE", "BMW.DE", "DBK.DE",
    "DB1.DE", "DHL.DE", "DTE.DE", "IFX.DE", "MBG.DE", "MUV2.DE", "SAP.DE",
    "SIE.DE", "VOW3.DE",
    "ABI.BR", "ADYEN.AS", "AI.PA", "ASML.AS", "AXA.PA", "BNP.PA", "CRH.IR",
    "DG.PA", "DSY.PA", "EL.PA", "ENEL.MI", "ENI.MI", "RACE.MI", "RMS.PA",
    "INGA.AS", "ISP.MI", "KER.PA", "OR.PA", "MC.PA", "NOKIA.HE", "PRX.AS",
    "SAF.PA", "SAN.PA", "SU.PA", "STLAM.MI", "TTE.PA", "UCG.MI",
}

EUROSTOXX50_EXTRA_ITEMS = [
    {"ticker": "ABI.BR", "name": "AB InBev"},
    {"ticker": "ADYEN.AS", "name": "Adyen"},
    {"ticker": "AI.PA", "name": "Air Liquide"},
    {"ticker": "ASML.AS", "name": "ASML Holding (Amsterdam)"},
    {"ticker": "AXA.PA", "name": "AXA"},
    {"ticker": "BNP.PA", "name": "BNP Paribas"},
    {"ticker": "DG.PA", "name": "Vinci"},
    {"ticker": "DSY.PA", "name": "Dassault Systèmes"},
    {"ticker": "EL.PA", "name": "EssilorLuxottica"},
    {"ticker": "ENEL.MI", "name": "Enel"},
    {"ticker": "ENI.MI", "name": "Eni"},
    {"ticker": "RACE.MI", "name": "Ferrari"},
    {"ticker": "RMS.PA", "name": "Hermès International"},
    {"ticker": "INGA.AS", "name": "ING Groep"},
    {"ticker": "ISP.MI", "name": "Intesa Sanpaolo"},
    {"ticker": "KER.PA", "name": "Kering"},
    {"ticker": "OR.PA", "name": "L'Oréal"},
    {"ticker": "MC.PA", "name": "LVMH"},
    {"ticker": "NOKIA.HE", "name": "Nokia"},
    {"ticker": "PRX.AS", "name": "Prosus"},
    {"ticker": "SAF.PA", "name": "Safran"},
    {"ticker": "SAN.PA", "name": "Sanofi"},
    {"ticker": "SU.PA", "name": "Schneider Electric"},
    {"ticker": "STLAM.MI", "name": "Stellantis"},
    {"ticker": "TTE.PA", "name": "TotalEnergies"},
    {"ticker": "UCG.MI", "name": "UniCredit"},
]

CAC40_ITEMS = [
    {"ticker": "AC.PA", "name": "Accor"},
    {"ticker": "AI.PA", "name": "Air Liquide"},
    {"ticker": "AIR.PA", "name": "Airbus (París)"},
    {"ticker": "ALO.PA", "name": "Alstom"},
    {"ticker": "MT.AS", "name": "ArcelorMittal (Ámsterdam)"},
    {"ticker": "CS.PA", "name": "AXA"},
    {"ticker": "BNP.PA", "name": "BNP Paribas"},
    {"ticker": "EN.PA", "name": "Bouygues"},
    {"ticker": "CAP.PA", "name": "Capgemini"},
    {"ticker": "CA.PA", "name": "Carrefour"},
    {"ticker": "ACA.PA", "name": "Crédit Agricole"},
    {"ticker": "BN.PA", "name": "Danone"},
    {"ticker": "DSY.PA", "name": "Dassault Systèmes"},
    {"ticker": "EDEN.PA", "name": "Edenred"},
    {"ticker": "ENGI.PA", "name": "Engie"},
    {"ticker": "EL.PA", "name": "EssilorLuxottica"},
    {"ticker": "ERF.PA", "name": "Eurofins Scientific"},
    {"ticker": "RMS.PA", "name": "Hermès International"},
    {"ticker": "KER.PA", "name": "Kering"},
    {"ticker": "LR.PA", "name": "Legrand"},
    {"ticker": "OR.PA", "name": "L'Oréal"},
    {"ticker": "MC.PA", "name": "LVMH"},
    {"ticker": "ML.PA", "name": "Michelin"},
    {"ticker": "ORA.PA", "name": "Orange"},
    {"ticker": "RI.PA", "name": "Pernod Ricard"},
    {"ticker": "PUB.PA", "name": "Publicis Groupe"},
    {"ticker": "RNO.PA", "name": "Renault"},
    {"ticker": "SAF.PA", "name": "Safran"},
    {"ticker": "SGO.PA", "name": "Saint-Gobain"},
    {"ticker": "SAN.PA", "name": "Sanofi"},
    {"ticker": "SU.PA", "name": "Schneider Electric"},
    {"ticker": "GLE.PA", "name": "Société Générale"},
    {"ticker": "STLAP.PA", "name": "Stellantis (París)"},
    {"ticker": "STMPA.PA", "name": "STMicroelectronics"},
    {"ticker": "TEP.PA", "name": "Teleperformance"},
    {"ticker": "HO.PA", "name": "Thales"},
    {"ticker": "TTE.PA", "name": "TotalEnergies"},
    {"ticker": "URW.PA", "name": "Unibail-Rodamco-Westfield"},
    {"ticker": "VIE.PA", "name": "Veolia Environnement"},
    {"ticker": "DG.PA", "name": "Vinci"},
]

CAC40_TICKERS = {item["ticker"] for item in CAC40_ITEMS}
CAC40_EXTRA_ITEMS = [item for item in CAC40_ITEMS if item["ticker"] not in EUROSTOXX50_TICKERS]
CAC40_EXTRA_TICKERS = {item["ticker"] for item in CAC40_EXTRA_ITEMS}

FTSEMIB_ITEMS = [
    {"ticker": "A2A.MI", "name": "A2A"},
    {"ticker": "AMP.MI", "name": "Amplifon"},
    {"ticker": "AVIO.MI", "name": "Avio"},
    {"ticker": "AZM.MI", "name": "Azimut Holding"},
    {"ticker": "BGN.MI", "name": "Banca Generali"},
    {"ticker": "BMED.MI", "name": "Banca Mediolanum"},
    {"ticker": "BMPS.MI", "name": "Banca Monte dei Paschi di Siena"},
    {"ticker": "BAMI.MI", "name": "Banco BPM"},
    {"ticker": "BPE.MI", "name": "BPER Banca"},
    {"ticker": "BC.MI", "name": "Brunello Cucinelli"},
    {"ticker": "BZU.MI", "name": "Buzzi"},
    {"ticker": "CPR.MI", "name": "Campari"},
    {"ticker": "ENEL.MI", "name": "Enel"},
    {"ticker": "ENI.MI", "name": "Eni"},
    {"ticker": "RACE.MI", "name": "Ferrari"},
    {"ticker": "FCT.MI", "name": "Fincantieri"},
    {"ticker": "FBK.MI", "name": "FinecoBank"},
    {"ticker": "G.MI", "name": "Assicurazioni Generali"},
    {"ticker": "HER.MI", "name": "Hera"},
    {"ticker": "ISP.MI", "name": "Intesa Sanpaolo"},
    {"ticker": "INW.MI", "name": "INWIT"},
    {"ticker": "IG.MI", "name": "Italgas"},
    {"ticker": "LDO.MI", "name": "Leonardo"},
    {"ticker": "LTMC.MI", "name": "Lottomatica Group"},
    {"ticker": "MB.MI", "name": "Mediobanca"},
    {"ticker": "MONC.MI", "name": "Moncler"},
    {"ticker": "NEXI.MI", "name": "Nexi"},
    {"ticker": "PIRC.MI", "name": "Pirelli & C."},
    {"ticker": "PST.MI", "name": "Poste Italiane"},
    {"ticker": "PRY.MI", "name": "Prysmian"},
    {"ticker": "SPM.MI", "name": "Saipem"},
    {"ticker": "SRG.MI", "name": "Snam"},
    {"ticker": "STLAM.MI", "name": "Stellantis"},
    {"ticker": "STMMI.MI", "name": "STMicroelectronics (Milán)"},
    {"ticker": "TPRO.MI", "name": "Technoprobe"},
    {"ticker": "TIT.MI", "name": "Telecom Italia"},
    {"ticker": "TEN.MI", "name": "Tenaris"},
    {"ticker": "TRN.MI", "name": "Terna"},
    {"ticker": "UCG.MI", "name": "UniCredit"},
    {"ticker": "UNI.MI", "name": "Unipol"},
]

FTSEMIB_TICKERS = {item["ticker"] for item in FTSEMIB_ITEMS}
FTSEMIB_EXTRA_ITEMS = [item for item in FTSEMIB_ITEMS if item["ticker"] not in EUROSTOXX50_TICKERS]
FTSEMIB_EXTRA_TICKERS = {item["ticker"] for item in FTSEMIB_EXTRA_ITEMS}

NASDAQ100_ITEMS = [
    {"ticker": "AAPL", "name": "Apple"},
    {"ticker": "ABNB", "name": "Airbnb"},
    {"ticker": "ADBE", "name": "Adobe"},
    {"ticker": "ADI", "name": "Analog Devices"},
    {"ticker": "ADP", "name": "Automatic Data Processing"},
    {"ticker": "ADSK", "name": "Autodesk"},
    {"ticker": "AEP", "name": "American Electric Power"},
    {"ticker": "AMAT", "name": "Applied Materials"},
    {"ticker": "AMD", "name": "Advanced Micro Devices"},
    {"ticker": "AMGN", "name": "Amgen"},
    {"ticker": "AMZN", "name": "Amazon"},
    {"ticker": "ANSS", "name": "Ansys"},
    {"ticker": "APP", "name": "AppLovin"},
    {"ticker": "ARM", "name": "Arm Holdings"},
    {"ticker": "ASML", "name": "ASML Holding"},
    {"ticker": "AVGO", "name": "Broadcom"},
    {"ticker": "AXON", "name": "Axon Enterprise"},
    {"ticker": "AZN", "name": "AstraZeneca"},
    {"ticker": "BIIB", "name": "Biogen"},
    {"ticker": "BKNG", "name": "Booking Holdings"},
    {"ticker": "BKR", "name": "Baker Hughes"},
    {"ticker": "CCEP", "name": "Coca-Cola Europacific Partners"},
    {"ticker": "CDNS", "name": "Cadence Design Systems"},
    {"ticker": "CDW", "name": "CDW"},
    {"ticker": "CEG", "name": "Constellation Energy"},
    {"ticker": "CHTR", "name": "Charter Communications"},
    {"ticker": "CMCSA", "name": "Comcast"},
    {"ticker": "COST", "name": "Costco Wholesale"},
    {"ticker": "CPRT", "name": "Copart"},
    {"ticker": "CRWD", "name": "CrowdStrike"},
    {"ticker": "CSCO", "name": "Cisco Systems"},
    {"ticker": "CSGP", "name": "CoStar Group"},
    {"ticker": "CSX", "name": "CSX"},
    {"ticker": "CTAS", "name": "Cintas"},
    {"ticker": "CTSH", "name": "Cognizant"},
    {"ticker": "DASH", "name": "DoorDash"},
    {"ticker": "DDOG", "name": "Datadog"},
    {"ticker": "DXCM", "name": "DexCom"},
    {"ticker": "EA", "name": "Electronic Arts"},
    {"ticker": "EXC", "name": "Exelon"},
    {"ticker": "FANG", "name": "Diamondback Energy"},
    {"ticker": "FAST", "name": "Fastenal"},
    {"ticker": "FTNT", "name": "Fortinet"},
    {"ticker": "GEHC", "name": "GE HealthCare"},
    {"ticker": "GFS", "name": "GlobalFoundries"},
    {"ticker": "GILD", "name": "Gilead Sciences"},
    {"ticker": "GOOG", "name": "Alphabet (Class C)"},
    {"ticker": "GOOGL", "name": "Alphabet (Class A)"},
    {"ticker": "HON", "name": "Honeywell International"},
    {"ticker": "IDXX", "name": "IDEXX Laboratories"},
    {"ticker": "ILMN", "name": "Illumina"},
    {"ticker": "INTC", "name": "Intel"},
    {"ticker": "INTU", "name": "Intuit"},
    {"ticker": "ISRG", "name": "Intuitive Surgical"},
    {"ticker": "KDP", "name": "Keurig Dr Pepper"},
    {"ticker": "KHC", "name": "Kraft Heinz"},
    {"ticker": "KLAC", "name": "KLA Corporation"},
    {"ticker": "LIN", "name": "Linde"},
    {"ticker": "LRCX", "name": "Lam Research"},
    {"ticker": "LULU", "name": "Lululemon Athletica"},
    {"ticker": "MAR", "name": "Marriott International"},
    {"ticker": "MCHP", "name": "Microchip Technology"},
    {"ticker": "MDLZ", "name": "Mondelez International"},
    {"ticker": "MELI", "name": "MercadoLibre"},
    {"ticker": "META", "name": "Meta Platforms"},
    {"ticker": "MNST", "name": "Monster Beverage"},
    {"ticker": "MRNA", "name": "Moderna"},
    {"ticker": "MRVL", "name": "Marvell Technology"},
    {"ticker": "MSFT", "name": "Microsoft"},
    {"ticker": "MSTR", "name": "MicroStrategy"},
    {"ticker": "MU", "name": "Micron Technology"},
    {"ticker": "NFLX", "name": "Netflix"},
    {"ticker": "NVDA", "name": "NVIDIA"},
    {"ticker": "NXPI", "name": "NXP Semiconductors"},
    {"ticker": "ODFL", "name": "Old Dominion Freight Line"},
    {"ticker": "ON", "name": "ON Semiconductor"},
    {"ticker": "ORLY", "name": "O'Reilly Automotive"},
    {"ticker": "PANW", "name": "Palo Alto Networks"},
    {"ticker": "PAYX", "name": "Paychex"},
    {"ticker": "PCAR", "name": "PACCAR"},
    {"ticker": "PDD", "name": "PDD Holdings"},
    {"ticker": "PEP", "name": "PepsiCo"},
    {"ticker": "PLTR", "name": "Palantir Technologies"},
    {"ticker": "PYPL", "name": "PayPal Holdings"},
    {"ticker": "QCOM", "name": "QUALCOMM"},
    {"ticker": "REGN", "name": "Regeneron Pharmaceuticals"},
    {"ticker": "ROP", "name": "Roper Technologies"},
    {"ticker": "ROST", "name": "Ross Stores"},
    {"ticker": "SBUX", "name": "Starbucks"},
    {"ticker": "SMCI", "name": "Super Micro Computer"},
    {"ticker": "SNPS", "name": "Synopsys"},
    {"ticker": "TEAM", "name": "Atlassian"},
    {"ticker": "TMUS", "name": "T-Mobile US"},
    {"ticker": "TSLA", "name": "Tesla"},
    {"ticker": "TTD", "name": "The Trade Desk"},
    {"ticker": "TTWO", "name": "Take-Two Interactive"},
    {"ticker": "TXN", "name": "Texas Instruments"},
    {"ticker": "VRSK", "name": "Verisk Analytics"},
    {"ticker": "VRTX", "name": "Vertex Pharmaceuticals"},
    {"ticker": "WBD", "name": "Warner Bros. Discovery"},
    {"ticker": "WDAY", "name": "Workday"},
    {"ticker": "WDC", "name": "Western Digital"},
    {"ticker": "XEL", "name": "Xcel Energy"},
    {"ticker": "ZS", "name": "Zscaler"},
]

NASDAQ100_TICKERS = {item["ticker"] for item in NASDAQ100_ITEMS}

DOWJONES30_TICKERS = {
    "AAPL", "AMGN", "AMZN", "CSCO", "HON", "MSFT", "NVDA",
    "AXP", "BA", "CAT", "CRM", "CVX", "DIS", "DOW", "GS", "HD", "IBM",
    "JNJ", "JPM", "KO", "MCD", "MMM", "MRK", "NKE", "PG", "SHW", "TRV",
    "UNH", "V", "VZ", "WMT",
}

DOWJONES30_EXTRA_ITEMS = [
    {"ticker": "AXP", "name": "American Express"},
    {"ticker": "BA", "name": "Boeing"},
    {"ticker": "CAT", "name": "Caterpillar"},
    {"ticker": "CRM", "name": "Salesforce"},
    {"ticker": "CVX", "name": "Chevron"},
    {"ticker": "DIS", "name": "Walt Disney"},
    {"ticker": "DOW", "name": "Dow Inc."},
    {"ticker": "GS", "name": "Goldman Sachs"},
    {"ticker": "HD", "name": "Home Depot"},
    {"ticker": "IBM", "name": "IBM"},
    {"ticker": "JNJ", "name": "Johnson & Johnson"},
    {"ticker": "JPM", "name": "JPMorgan Chase"},
    {"ticker": "KO", "name": "Coca-Cola"},
    {"ticker": "MCD", "name": "McDonald's"},
    {"ticker": "MMM", "name": "3M"},
    {"ticker": "MRK", "name": "Merck & Co."},
    {"ticker": "NKE", "name": "Nike"},
    {"ticker": "PG", "name": "Procter & Gamble"},
    {"ticker": "SHW", "name": "Sherwin-Williams"},
    {"ticker": "TRV", "name": "Travelers"},
    {"ticker": "UNH", "name": "UnitedHealth Group"},
    {"ticker": "V", "name": "Visa"},
    {"ticker": "VZ", "name": "Verizon"},
    {"ticker": "WMT", "name": "Walmart"},
]

DOWJONES30_EXTRA_TICKERS = {item["ticker"] for item in DOWJONES30_EXTRA_ITEMS}

FTSE100_ITEMS = [
    {"ticker": "III.L", "name": "3i Group"},
    {"ticker": "ABDN.L", "name": "Aberdeen Group"},
    {"ticker": "ADM.L", "name": "Admiral Group"},
    {"ticker": "AAF.L", "name": "Airtel Africa"},
    {"ticker": "ALW.L", "name": "Alliance Witan"},
    {"ticker": "AAL.L", "name": "Anglo American"},
    {"ticker": "ANTO.L", "name": "Antofagasta"},
    {"ticker": "ABF.L", "name": "Associated British Foods"},
    {"ticker": "AZN.L", "name": "AstraZeneca (Londres)"},
    {"ticker": "AUTO.L", "name": "Auto Trader Group"},
    {"ticker": "AV.L", "name": "Aviva"},
    {"ticker": "BAB.L", "name": "Babcock International"},
    {"ticker": "BA.L", "name": "BAE Systems"},
    {"ticker": "BARC.L", "name": "Barclays"},
    {"ticker": "BTRW.L", "name": "Barratt Redrow"},
    {"ticker": "BKG.L", "name": "Berkeley Group"},
    {"ticker": "BP.L", "name": "BP"},
    {"ticker": "BATS.L", "name": "British American Tobacco"},
    {"ticker": "BLND.L", "name": "British Land"},
    {"ticker": "BT-A.L", "name": "BT Group"},
    {"ticker": "CNA.L", "name": "Centrica"},
    {"ticker": "CPG.L", "name": "Compass Group"},
    {"ticker": "CONV.L", "name": "ConvaTec Group"},
    {"ticker": "CPAQ.L", "name": "Co-op Bank / Capita"},
    {"ticker": "CCH.L", "name": "Coca-Cola HBC"},
    {"ticker": "CRDA.L", "name": "Croda International"},
    {"ticker": "DCC.L", "name": "DCC"},
    {"ticker": "DGE.L", "name": "Diageo"},
    {"ticker": "EDV.L", "name": "Endeavour Mining"},
    {"ticker": "ENT.L", "name": "Entain"},
    {"ticker": "EXPN.L", "name": "Experian"},
    {"ticker": "FCIT.L", "name": "F&C Investment Trust"},
    {"ticker": "FRES.L", "name": "Fresnillo"},
    {"ticker": "GLEN.L", "name": "Glencore"},
    {"ticker": "GSK.L", "name": "GSK"},
    {"ticker": "HLN.L", "name": "Haleon"},
    {"ticker": "HLMA.L", "name": "Halma"},
    {"ticker": "HIK.L", "name": "Hikma Pharmaceuticals"},
    {"ticker": "HSBA.L", "name": "HSBC Holdings"},
    {"ticker": "ICG.L", "name": "Intermediate Capital Group"},
    {"ticker": "IHG.L", "name": "InterContinental Hotels"},
    {"ticker": "IMB.L", "name": "Imperial Brands"},
    {"ticker": "INF.L", "name": "Informa"},
    {"ticker": "ITRK.L", "name": "Intertek Group"},
    {"ticker": "JD.L", "name": "JD Sports Fashion"},
    {"ticker": "KGF.L", "name": "Kingfisher"},
    {"ticker": "LAND.L", "name": "Land Securities"},
    {"ticker": "LGEN.L", "name": "Legal & General"},
    {"ticker": "LLOY.L", "name": "Lloyds Banking Group"},
    {"ticker": "LSEG.L", "name": "London Stock Exchange Group"},
    {"ticker": "MNG.L", "name": "M&G"},
    {"ticker": "MKS.L", "name": "Marks & Spencer"},
    {"ticker": "MRO.L", "name": "Melrose Industries"},
    {"ticker": "MNDI.L", "name": "Mondi"},
    {"ticker": "NG.L", "name": "National Grid"},
    {"ticker": "NWG.L", "name": "NatWest Group"},
    {"ticker": "NXT.L", "name": "Next"},
    {"ticker": "PSON.L", "name": "Pearson"},
    {"ticker": "PSH.L", "name": "Pershing Square Holdings"},
    {"ticker": "PSN.L", "name": "Persimmon"},
    {"ticker": "PHNX.L", "name": "Phoenix Group"},
    {"ticker": "PRU.L", "name": "Prudential"},
    {"ticker": "RKT.L", "name": "Reckitt Benckiser"},
    {"ticker": "REL.L", "name": "RELX"},
    {"ticker": "RTO.L", "name": "Rentokil Initial"},
    {"ticker": "RMV.L", "name": "Rightmove"},
    {"ticker": "RIO.L", "name": "Rio Tinto"},
    {"ticker": "RR.L", "name": "Rolls-Royce Holdings"},
    {"ticker": "SGE.L", "name": "Sage Group"},
    {"ticker": "SBRY.L", "name": "Sainsbury's"},
    {"ticker": "SDR.L", "name": "Schroders"},
    {"ticker": "SMT.L", "name": "Scottish Mortgage Investment Trust"},
    {"ticker": "SVT.L", "name": "Severn Trent"},
    {"ticker": "SHEL.L", "name": "Shell"},
    {"ticker": "SMIN.L", "name": "Smiths Group"},
    {"ticker": "SN.L", "name": "Smith & Nephew"},
    {"ticker": "SPX.L", "name": "Spirax Group"},
    {"ticker": "SSE.L", "name": "SSE"},
    {"ticker": "STAN.L", "name": "Standard Chartered"},
    {"ticker": "STJ.L", "name": "St. James's Place"},
    {"ticker": "TW.L", "name": "Taylor Wimpey"},
    {"ticker": "TSCO.L", "name": "Tesco"},
    {"ticker": "ULVR.L", "name": "Unilever"},
    {"ticker": "UU.L", "name": "United Utilities"},
    {"ticker": "VOD.L", "name": "Vodafone Group"},
    {"ticker": "WEIR.L", "name": "Weir Group"},
    {"ticker": "WTB.L", "name": "Whitbread"},
    {"ticker": "WPP.L", "name": "WPP"},
]

FTSE100_TICKERS = {item["ticker"] for item in FTSE100_ITEMS}

ETF_ITEMS = [
    # Globales y Renta Variable Internacional
    {"ticker": "IWDA.AS", "name": "iShares Core MSCI World UCITS ETF", "benchmark": "MSCI World", "dist": "Acumulación"},
    {"ticker": "VWRA.L", "name": "Vanguard FTSE All-World UCITS ETF (Acc)", "benchmark": "FTSE All-World", "dist": "Acumulación"},
    {"ticker": "VWRL.L", "name": "Vanguard FTSE All-World UCITS ETF (Dist)", "benchmark": "FTSE All-World", "dist": "Distribución"},
    {"ticker": "ACWI", "name": "iShares MSCI ACWI ETF", "benchmark": "MSCI ACWI", "dist": "Distribución"},
    {"ticker": "VXUS", "name": "Vanguard Total International Stock ETF", "benchmark": "FTSE Global All Cap ex-US", "dist": "Distribución"},
    {"ticker": "EEM", "name": "iShares MSCI Emerging Markets ETF", "benchmark": "MSCI Emerging Markets", "dist": "Distribución"},
    {"ticker": "IEMG", "name": "iShares Core MSCI Emerging Markets ETF", "benchmark": "MSCI EM IMI", "dist": "Distribución"},

    # EE. UU. (S&P 500, Nasdaq, Total Market, Small Caps)
    {"ticker": "VOO", "name": "Vanguard S&P 500 ETF", "benchmark": "S&P 500", "dist": "Distribución"},
    {"ticker": "SPY", "name": "SPDR S&P 500 ETF Trust", "benchmark": "S&P 500", "dist": "Distribución"},
    {"ticker": "CSPX.L", "name": "iShares Core S&P 500 UCITS ETF (Acc)", "benchmark": "S&P 500", "dist": "Acumulación"},
    {"ticker": "VTI", "name": "Vanguard Total Stock Market ETF", "benchmark": "CRSP US Total Market", "dist": "Distribución"},
    {"ticker": "QQQ", "name": "Invesco QQQ Trust (Nasdaq-100)", "benchmark": "Nasdaq-100", "dist": "Distribución"},
    {"ticker": "QQQM", "name": "Invesco NASDAQ 100 ETF", "benchmark": "Nasdaq-100", "dist": "Distribución"},
    {"ticker": "CNDX.L", "name": "iShares NASDAQ 100 UCITS ETF (Acc)", "benchmark": "Nasdaq-100", "dist": "Acumulación"},
    {"ticker": "DIA", "name": "SPDR Dow Jones Industrial Average ETF", "benchmark": "Dow Jones 30", "dist": "Distribución"},
    {"ticker": "IWM", "name": "iShares Russell 2000 ETF", "benchmark": "Russell 2000", "dist": "Distribución"},

    # Europa
    {"ticker": "EXSA.DE", "name": "iShares STOXX Europe 600 UCITS ETF (DE)", "benchmark": "STOXX Europe 600", "dist": "Distribución"},
    {"ticker": "SX5E.EX", "name": "iShares Core EURO STOXX 50 UCITS ETF", "benchmark": "EURO STOXX 50", "dist": "Acumulación"},
    {"ticker": "VGK", "name": "Vanguard FTSE Europe ETF", "benchmark": "FTSE Developed Europe", "dist": "Distribución"},
    {"ticker": "FEZ", "name": "SPDR EURO STOXX 50 ETF", "benchmark": "EURO STOXX 50", "dist": "Distribución"},

    # Dividendos y Valor
    {"ticker": "SCHD", "name": "Schwab U.S. Dividend Equity ETF", "benchmark": "Dow Jones U.S. Dividend 100", "dist": "Distribución"},
    {"ticker": "VYM", "name": "Vanguard High Dividend Yield ETF", "benchmark": "FTSE High Dividend Yield", "dist": "Distribución"},
    {"ticker": "NOBL", "name": "ProShares S&P 500 Dividend Aristocrats ETF", "benchmark": "S&P 500 Dividend Aristocrats", "dist": "Distribución"},
    {"ticker": "JEPI", "name": "JPMorgan Equity Premium Income ETF", "benchmark": "Renta Variable EE. UU. + Opciones", "dist": "Distribución"},
    {"ticker": "IDVY.AS", "name": "iShares EURO Dividend UCITS ETF", "benchmark": "EURO STOXX Select Dividend 30", "dist": "Distribución"},

    # Sectores y Temáticos
    {"ticker": "XLK", "name": "Technology Select Sector SPDR Fund", "benchmark": "Tecnología S&P 500", "dist": "Distribución"},
    {"ticker": "VGT", "name": "Vanguard Information Technology ETF", "benchmark": "Tecnología EE. UU.", "dist": "Distribución"},
    {"ticker": "SMH", "name": "VanEck Semiconductor ETF", "benchmark": "Semiconductores EE. UU.", "dist": "Distribución"},
    {"ticker": "XLF", "name": "Financial Select Sector SPDR Fund", "benchmark": "Financiero S&P 500", "dist": "Distribución"},
    {"ticker": "XLE", "name": "Energy Select Sector SPDR Fund", "benchmark": "Energía S&P 500", "dist": "Distribución"},
    {"ticker": "XLV", "name": "Health Care Select Sector SPDR Fund", "benchmark": "Salud S&P 500", "dist": "Distribución"},
    {"ticker": "ARKK", "name": "ARK Innovation ETF", "benchmark": "Innovación Disruptiva", "dist": "Distribución"},

    # Renta Fija y Monetario
    {"ticker": "BND", "name": "Vanguard Total Bond Market ETF", "benchmark": "Bonos EE. UU. Aggregate", "dist": "Distribución"},
    {"ticker": "AGG", "name": "iShares Core U.S. Aggregate Bond ETF", "benchmark": "Bloomberg U.S. Aggregate", "dist": "Distribución"},
    {"ticker": "TLT", "name": "iShares 20+ Year Treasury Bond ETF", "benchmark": "Bonos Tesoro EE. UU. +20 años", "dist": "Distribución"},
    {"ticker": "IB01.L", "name": "iShares $ Treasury Bond 0-1yr UCITS ETF", "benchmark": "Bonos Tesoro EE. UU. 0-1 año", "dist": "Acumulación"},
    {"ticker": "CSH2.PA", "name": "Amundi Smart Overnight Return UCITS ETF", "benchmark": "Tipo Interbancario (€STR)", "dist": "Acumulación"},

    # Materias Primas y Oro
    {"ticker": "GLD", "name": "SPDR Gold Shares", "benchmark": "Precio del Oro (USD)", "dist": "Acumulación"},
    {"ticker": "IAU", "name": "iShares Gold Trust", "benchmark": "Precio del Oro (USD)", "dist": "Acumulación"},
    {"ticker": "SLV", "name": "iShares Silver Trust", "benchmark": "Precio de la Plata (USD)", "dist": "Acumulación"},
]

ETF_TICKERS = {item["ticker"] for item in ETF_ITEMS}
ETF_META_MAP = {item["ticker"]: item for item in ETF_ITEMS}

ETF_SECTOR_MAP = {
    "realestate": "Real Estate",
    "real_estate": "Real Estate",
    "consumer_cyclical": "Consumer Cyclical",
    "basic_materials": "Basic Materials",
    "consumer_defensive": "Consumer Defensive",
    "technology": "Technology",
    "communication_services": "Communication Services",
    "financial_services": "Financial Services",
    "utilities": "Utilities",
    "industrials": "Industrials",
    "energy": "Energy",
    "healthcare": "Healthcare",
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

    # --- DAX 40 ALEMANIA (XETRA) ---
    {"ticker": "ADS.DE", "name": "Adidas"},
    {"ticker": "AIR.DE", "name": "Airbus SE (Xetra)"},
    {"ticker": "ALV.DE", "name": "Allianz"},
    {"ticker": "BAS.DE", "name": "BASF"},
    {"ticker": "BAYN.DE", "name": "Bayer"},
    {"ticker": "BEI.DE", "name": "Beiersdorf"},
    {"ticker": "BMW.DE", "name": "BMW"},
    {"ticker": "BNR.DE", "name": "Brenntag"},
    {"ticker": "CBK.DE", "name": "Commerzbank"},
    {"ticker": "CON.DE", "name": "Continental"},
    {"ticker": "DTG.DE", "name": "Daimler Truck"},
    {"ticker": "DBK.DE", "name": "Deutsche Bank"},
    {"ticker": "DB1.DE", "name": "Deutsche Börse"},
    {"ticker": "DHL.DE", "name": "DHL Group"},
    {"ticker": "DTE.DE", "name": "Deutsche Telekom"},
    {"ticker": "EOAN.DE", "name": "E.ON"},
    {"ticker": "FRE.DE", "name": "Fresenius"},
    {"ticker": "FME.DE", "name": "Fresenius Medical Care"},
    {"ticker": "G1A.DE", "name": "GEA Group"},
    {"ticker": "HNR1.DE", "name": "Hannover Rück"},
    {"ticker": "HEI.DE", "name": "Heidelberg Materials"},
    {"ticker": "HEN3.DE", "name": "Henkel"},
    {"ticker": "IFX.DE", "name": "Infineon Technologies"},
    {"ticker": "MBG.DE", "name": "Mercedes-Benz Group"},
    {"ticker": "MRK.DE", "name": "Merck KGaA"},
    {"ticker": "MTX.DE", "name": "MTU Aero Engines"},
    {"ticker": "MUV2.DE", "name": "Munich Re"},
    {"ticker": "PAH3.DE", "name": "Porsche SE"},
    {"ticker": "QIA.DE", "name": "Qiagen"},
    {"ticker": "RHM.DE", "name": "Rheinmetall"},
    {"ticker": "RWE.DE", "name": "RWE"},
    {"ticker": "SAP.DE", "name": "SAP"},
    {"ticker": "G24.DE", "name": "Scout24"},
    {"ticker": "SIE.DE", "name": "Siemens"},
    {"ticker": "ENR.DE", "name": "Siemens Energy"},
    {"ticker": "SHL.DE", "name": "Siemens Healthineers"},
    {"ticker": "SY1.DE", "name": "Symrise"},
    {"ticker": "VOW3.DE", "name": "Volkswagen"},
    {"ticker": "VNA.DE", "name": "Vonovia"},
    {"ticker": "ZAL.DE", "name": "Zalando"},

    # --- RESTO EURO STOXX 50 ---
    *EUROSTOXX50_EXTRA_ITEMS,

    # --- RESTO CAC 40 FRANCIA (EURONEXT PARÍS) ---
    *CAC40_EXTRA_ITEMS,

    # --- RESTO FTSE MIB ITALIA (BORSA ITALIANA) ---
    *FTSEMIB_EXTRA_ITEMS,

    # --- NASDAQ 100 EE. UU. (NASDAQ) ---
    *NASDAQ100_ITEMS,

    # --- RESTO DOW JONES 30 EE. UU. (NYSE) ---
    *DOWJONES30_EXTRA_ITEMS,

    # --- FTSE 100 REINO UNIDO (LONDRES) ---
    *FTSE100_ITEMS,

    # --- ETFs SELECCIONADOS (40) ---
    *ETF_ITEMS,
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


def calc_volatility_1y(candles: list) -> float | None:
    """Volatilidad anualizada (%) usando hasta las últimas 252 sesiones."""
    window = candles[-253:] if len(candles) > 253 else candles
    closes = [c[4] for c in window if c[4] and c[4] > 0]
    if len(closes) < 21:
        return None
    daily_returns = []
    for i in range(1, len(closes)):
        prev_c = closes[i - 1]
        curr_c = closes[i]
        if prev_c > 0:
            daily_returns.append((curr_c - prev_c) / prev_c)
    if len(daily_returns) < 20:
        return None
    mean_r = sum(daily_returns) / len(daily_returns)
    variance = sum((r - mean_r) ** 2 for r in daily_returns) / (len(daily_returns) - 1)
    if variance < 0:
        return None
    return safe_round(math.sqrt(variance) * math.sqrt(252) * 100.0, 2)


def calc_max_drawdown(candles: list) -> float | None:
    """Caída máxima desde máximos (%) dentro del periodo descargado (hasta 5 años en ETFs)."""
    closes = [c[4] for c in candles if c[4] and c[4] > 0]
    if len(closes) < 2:
        return None
    peak = closes[0]
    max_dd = 0.0
    for c in closes[1:]:
        if c > peak:
            peak = c
        if peak > 0:
            dd = ((c - peak) / peak) * 100.0
            if dd < max_dd:
                max_dd = dd
    res = safe_round(max_dd, 2)
    return 0.0 if res == -0.0 else res


def extract_etf_expense_ratio(info: dict, funds_data) -> float | None:
    # 1. annualReportExpenseRatio viene habitualmente en decimal (0.0020 -> 0.20%)
    raw_annual = safe_round(info.get("annualReportExpenseRatio"), 6)
    if raw_annual is not None and 0 < raw_annual < 0.1:
        return safe_round(raw_annual * 100, 2)

    # 2. Intentar desde funds_data.fund_operations si está disponible en esta versión de yfinance
    if funds_data is not None:
        try:
            ops = funds_data.fund_operations
            if ops is not None and not ops.empty:
                for idx_label, row in ops.iterrows():
                    if "expense ratio" in str(idx_label).lower():
                        for col_val in row.values:
                            num = safe_round(col_val, 6)
                            if num is not None and 0 < num < 0.1:
                                return safe_round(num * 100, 2)
        except Exception:
            pass

    # 3. Fallback a netExpenseRatio (según la versión de yfinance viene en % o en decimal)
    raw_net = safe_round(info.get("netExpenseRatio"), 6)
    if raw_net is not None and raw_net > 0:
        if raw_net < 0.02:
            return safe_round(raw_net * 100, 2)
        if raw_net <= 5.0:
            return safe_round(raw_net, 2)

    return None


def extract_etf_sectors(funds_data) -> list[dict] | None:
    if funds_data is None:
        return None
    try:
        weights = funds_data.sector_weightings
        if not isinstance(weights, dict) or not weights:
            return None
        numeric_items = []
        for k, v in weights.items():
            num = safe_round(v, 6)
            if num is not None and num > 0:
                numeric_items.append((str(k).strip().lower(), num))
        if not numeric_items:
            return None

        total = sum(v for _, v in numeric_items)
        scale_factor = 100.0 if total <= 1.5 else 1.0

        result = []
        for k, v in numeric_items:
            name = ETF_SECTOR_MAP.get(k, k.replace("_", " ").title())
            weight_pct = safe_round(v * scale_factor, 2)
            if weight_pct is not None and weight_pct > 0:
                result.append({"name": name, "weight": weight_pct})

        result.sort(key=lambda x: x["weight"], reverse=True)
        return result if result else None
    except Exception:
        return None


def build_spanish_summary(asset: dict) -> str:
    name = asset["name"]
    ticker = asset["ticker"]
    price = asset["price"]
    curr = asset["currency"]
    div_yield = asset["dividendYield"]

    if asset.get("isEtf"):
        benchmark = asset.get("benchmark") or "su índice de referencia"
        dist = asset.get("distribution") or "réplica de mercado"
        ter = asset.get("expenseRatio")
        ter_txt = f" con un TER anual del {ter}%" if ter is not None else ""
        dist_txt = (
            f"ofrece una rentabilidad por distribución cercana al {div_yield}%."
            if div_yield and div_yield > 0
            else "reinventa/acumula sus rendimientos según su política."
        )
        return (
            f"{name} ({ticker}) es un ETF ({dist}) enfocado en {benchmark}{ter_txt}. "
            f"Cotiza a {price} {curr} y {dist_txt}"
        )

    index_name = asset["index"]
    pe = asset.get("peRatio")
    payout = asset.get("payoutRatio")
    if asset.get("isNasdaq100") or asset.get("isDowJones30"):
        default_sector = "la bolsa estadounidense"
    elif asset.get("isFtse100"):
        default_sector = "la bolsa de Londres"
    elif asset.get("isFtseMib"):
        default_sector = "la bolsa italiana"
    elif asset.get("isCac40"):
        default_sector = "la bolsa francesa"
    elif asset.get("isDax40"):
        default_sector = "la bolsa alemana"
    elif asset.get("isEuroStoxx50") and not asset.get("inContinuo"):
        default_sector = "la bolsa europea"
    else:
        default_sector = "la bolsa española"
    sector = asset.get("sector") or default_sector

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
    is_etf = ticker_symbol in ETF_TICKERS
    is_ibex = ticker_symbol in IBEX35_TICKERS
    is_dax = ticker_symbol in DAX40_TICKERS
    is_eurostoxx = ticker_symbol in EUROSTOXX50_TICKERS
    is_cac40 = ticker_symbol in CAC40_TICKERS
    is_ftse_mib = ticker_symbol in FTSEMIB_TICKERS
    is_nasdaq = ticker_symbol in NASDAQ100_TICKERS
    is_dow = ticker_symbol in DOWJONES30_TICKERS
    is_ftse = ticker_symbol in FTSE100_TICKERS
    is_us = is_nasdaq or is_dow
    is_spanish = ticker_symbol.endswith(".MC")

    try:
        tk = yf.Ticker(ticker_symbol)

        hist = tk.history(period="5y" if is_etf else "3y", interval="1d")
        if hist is None or hist.empty:
            print(f"  [OMITIDO] Sin velas para {ticker_symbol}")
            return None

        info = {}
        try:
            info = tk.info or {}
        except Exception:
            info = {}

        raw_currency = (info.get("currency") or "").strip()
        is_pence = (
            raw_currency in ("GBp", "GBX")
            or (ticker_symbol.endswith(".L") and raw_currency == "" and float(hist["Close"].dropna().iloc[-1]) > 150)
        )
        scale = 0.01 if is_pence else 1.0

        candles = []
        for idx, row in hist.iterrows():
            o_val = safe_round(float(row["Open"]) * scale if row["Open"] is not None else None, 3)
            h_val = safe_round(float(row["High"]) * scale if row["High"] is not None else None, 3)
            l_val = safe_round(float(row["Low"]) * scale if row["Low"] is not None else None, 3)
            c_val = safe_round(float(row["Close"]) * scale if row["Close"] is not None else None, 3)
            if None not in (o_val, h_val, l_val, c_val):
                candles.append([idx.strftime("%Y-%m-%d"), o_val, h_val, l_val, c_val])

        if not candles:
            return None

        current_price = safe_round(candles[-1][4], 2)
        prev_close = safe_round(candles[-2][4], 2) if len(candles) > 1 else current_price
        change_pct = safe_round(((current_price - prev_close) / prev_close) * 100, 2) if prev_close else 0.0

        returns = {
            "7d": calc_period_return(candles, days_back=7),
            "1m": calc_period_return(candles, days_back=30),
            "3m": calc_period_return(candles, days_back=90),
            "6m": calc_period_return(candles, days_back=180),
            "ytd": calc_period_return(candles, ytd=True),
            "1y": calc_period_return(candles, days_back=365),
            "3y": calc_period_return(candles, days_back=1090),
        }
        if is_etf:
            returns["5y"] = calc_period_return(candles, days_back=1820)

        return_12m = returns["1y"]["pct"] if returns["1y"] else None

        dividend_history = []
        raw_div_rate = info.get("dividendRate") or info.get("trailingAnnualDividendRate")
        div_rate = safe_round(float(raw_div_rate) * scale, 3) if raw_div_rate is not None else None
        try:
            divs = tk.dividends
            if divs is not None and not divs.empty:
                annual_divs = divs.groupby(divs.index.year).sum()
                for year, total in annual_divs.tail(6).items():
                    d_val = safe_round(float(total) * scale, 3)
                    if d_val is not None:
                        dividend_history.append({"year": int(year), "amount": d_val})

                if div_rate is None:
                    one_year_ago = datetime.now(timezone.utc).timestamp() - 365 * 86400
                    recent = [
                        float(v) * scale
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

        ex_div_date = format_ts_date(info.get("exDividendDate"))
        div_pay_date = format_ts_date(info.get("dividendDate"))

        raw_cap = info.get("marketCap") or info.get("totalAssets")
        market_cap = int(raw_cap) if isinstance(raw_cap, (int, float)) and not math.isnan(raw_cap) else None

        employees = info.get("fullTimeEmployees")
        employees_int = int(employees) if isinstance(employees, (int, float)) and not math.isnan(employees) else None
        city = info.get("city")
        raw_country = info.get("country")

        if is_etf:
            etf_meta = ETF_META_MAP.get(ticker_symbol, {})

            funds_data = None
            try:
                funds_data = tk.funds_data
            except Exception:
                funds_data = None

            expense_ratio = extract_etf_expense_ratio(info, funds_data)
            sector_exposure = extract_etf_sectors(funds_data)

            # Morningstar (1 a 5 estrellas, si Yahoo Finance lo devuelve)
            raw_ms_rating = info.get("morningStarOverallRating") or info.get("morningstarOverallRating")
            morningstar_rating = None
            if raw_ms_rating is not None:
                try:
                    ms_int = int(round(float(raw_ms_rating)))
                    if 1 <= ms_int <= 5:
                        morningstar_rating = ms_int
                except (ValueError, TypeError):
                    pass

            # Riesgo Morningstar (1 a 5; como texto para no confundir con la escala europea SRI 1-7)
            raw_ms_risk = info.get("morningStarRiskRating") or info.get("morningstarRiskRating")
            risk_rating = None
            if raw_ms_risk is not None:
                try:
                    rk_int = int(round(float(raw_ms_risk)))
                    if 1 <= rk_int <= 5:
                        risk_rating = f"{rk_int} / 5 (Morningstar)"
                except (ValueError, TypeError):
                    pass

            inception_date = format_ts_date(info.get("fundInceptionDate"))

            raw_aum = info.get("totalAssets") or info.get("netAssets") or raw_cap
            aum = (
                int(raw_aum)
                if isinstance(raw_aum, (int, float)) and not math.isnan(raw_aum) and raw_aum > 0
                else None
            )

            spread = None
            bid_val = safe_round(info.get("bid"), 4)
            ask_val = safe_round(info.get("ask"), 4)
            if bid_val and ask_val and bid_val > 0 and ask_val >= bid_val:
                mid = (bid_val + ask_val) / 2.0
                if mid > 0:
                    sp = ((ask_val - bid_val) / mid) * 100.0
                    if 0 <= sp <= 5.0:
                        spread = safe_round(sp, 3)

            volatility = calc_volatility_1y(candles)
            max_drawdown = calc_max_drawdown(candles)

            currency_code = "GBP" if is_pence else (raw_currency or ("EUR" if ticker_symbol.endswith((".AS", ".DE", ".PA", ".EX")) else "USD"))
            market_code = "ETF"
            index_label = etf_meta.get("benchmark") or "ETF"
            country_code = "GB" if is_pence else ("EU" if currency_code == "EUR" else "US")
            headquarters = info.get("fundFamily") or ("Gestora UCITS / Global" if currency_code == "EUR" else "Gestora EE. UU.")
            slug_source = f"{item['name']}-{ticker_symbol.replace('.', '-')}-etf"

            asset = {
                "ticker": ticker_symbol,
                "slug": slugify(slug_source),
                "name": item["name"],
                "category": "ETF",
                "isEtf": True,
                "benchmark": etf_meta.get("benchmark"),
                "distribution": etf_meta.get("dist"),
                "expenseRatio": expense_ratio,
                "morningstarRating": morningstar_rating,
                "riskRating": risk_rating,
                "inceptionDate": inception_date,
                "trackingDifference": None,
                "aum": aum,
                "spread": spread,
                "volatility": volatility,
                "maxDrawdown": max_drawdown,
                "sectorExposure": sector_exposure,
                "countryExposure": None,
                "market": market_code,
                "index": index_label,
                "isIbex35": False,
                "isDax40": False,
                "isEuroStoxx50": False,
                "isCac40": False,
                "isFtseMib": False,
                "isNasdaq100": False,
                "isDowJones30": False,
                "isFtse100": False,
                "inContinuo": False,
                "country": country_code,
                "sector": info.get("category") or "Fondo Cotizado (ETF)",
                "industry": etf_meta.get("dist") or "ETF",
                "website": info.get("website"),
                "employees": None,
                "headquarters": headquarters,
                "currency": currency_code,
                "price": current_price,
                "changePercent": change_pct if change_pct is not None else 0.0,
                "return12m": return_12m,
                "returns": returns,
                "marketCap": market_cap,
                "dividendYield": div_yield,
                "dividendRate": div_rate,
                "payoutRatio": None,
                "exDividendDate": ex_div_date,
                "dividendDate": div_pay_date,
                "peRatio": None,
                "priceToBook": None,
                "trailingEps": None,
                "roe": None,
                "debtToEquity": None,
                "profitMargin": None,
                "evToEbitda": None,
                "analystConsensus": None,
                "candles": candles,
                "dividendHistory": dividend_history,
                "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            }
            asset["summaryEs"] = build_spanish_summary(asset)
            print(f"  [OK ETF] {ticker_symbol} ({current_price} {currency_code})")
            return sanitize_json(asset)

        raw_payout = safe_round(info.get("payoutRatio"), 4)
        payout_ratio = safe_round(raw_payout * 100, 1) if (raw_payout is not None and raw_payout < 5) else None

        raw_t_mean = info.get("targetMeanPrice")
        raw_t_high = info.get("targetHighPrice")
        raw_t_low = info.get("targetLowPrice")
        target_mean = safe_round(float(raw_t_mean) * scale, 2) if raw_t_mean is not None else None
        target_high = safe_round(float(raw_t_high) * scale, 2) if raw_t_high is not None else None
        target_low = safe_round(float(raw_t_low) * scale, 2) if raw_t_low is not None else None
        analyst_count = info.get("numberOfAnalystOpinions")
        rec_raw = (info.get("recommendationKey") or "").lower()
        rec_label = RECOMMENDATION_MAP.get(rec_raw)
        upside_pct = (
            safe_round(((target_mean - current_price) / current_price) * 100, 2)
            if (target_mean and current_price > 0)
            else None
        )

        if raw_country in (None, "Spain") and is_spanish:
            country_name = "España"
        elif raw_country in (None, "Germany") and is_dax:
            country_name = "Alemania"
        elif raw_country in (None, "France") and is_cac40:
            country_name = "Francia"
        elif raw_country in (None, "Italy") and is_ftse_mib:
            country_name = "Italia"
        elif raw_country in (None, "United Kingdom") and is_ftse:
            country_name = "Reino Unido"
        elif raw_country in (None, "United States") and is_us:
            country_name = "Estados Unidos"
        else:
            country_name = raw_country or (
                "Reino Unido" if is_ftse else (
                    "Italia" if is_ftse_mib else (
                        "Estados Unidos" if is_us else ("Alemania" if is_dax else "Europa")
                    )
                )
            )
        headquarters = f"{city}, {country_name}" if city else country_name

        if is_nasdaq:
            market_code = "NASDAQ"
            index_label = "Nasdaq 100"
            country_code = "US"
            default_currency = "USD"
            default_sector = "Mercado Estadounidense"
            default_industry = "Cotizada NASDAQ"
        elif ticker_symbol in DOWJONES30_EXTRA_TICKERS:
            market_code = "NYSE"
            index_label = "Dow Jones 30"
            country_code = "US"
            default_currency = "USD"
            default_sector = "Mercado Estadounidense"
            default_industry = "Cotizada NYSE"
        elif is_ftse:
            market_code = "LSE"
            index_label = "FTSE 100"
            country_code = "GB"
            default_currency = "GBP"
            default_sector = "Mercado Británico"
            default_industry = "Cotizada LSE"
        elif ticker_symbol in FTSEMIB_EXTRA_TICKERS:
            market_code = "BIT"
            index_label = "FTSE MIB"
            country_code = "IT"
            default_currency = "EUR"
            default_sector = "Mercado Italiano"
            default_industry = "Cotizada Borsa Italiana"
        elif ticker_symbol in CAC40_EXTRA_TICKERS:
            market_code = "EURONEXT"
            index_label = "CAC 40"
            country_code = "FR"
            default_currency = "EUR"
            default_sector = "Mercado Francés"
            default_industry = "Cotizada Euronext París"
        elif is_dax:
            market_code = "XETRA"
            index_label = "DAX 40"
            country_code = "DE"
            default_currency = "EUR"
            default_sector = "Mercado Alemán"
            default_industry = "Cotizada XETRA"
        elif is_spanish:
            market_code = "BME"
            index_label = "IBEX 35" if is_ibex else "Mercado Continuo"
            country_code = "ES"
            default_currency = "EUR"
            default_sector = "Mercado Español"
            default_industry = "Cotizada BME"
        else:
            market_code = "EURONEXT"
            index_label = "Euro Stoxx 50"
            country_code = "EU"
            default_currency = "EUR"
            default_sector = "Mercado Europeo"
            default_industry = "Cotizada Eurozona"

        currency_code = "GBP" if is_pence else (raw_currency or default_currency)

        slug_base = ticker_symbol.split(".")[0]
        if is_nasdaq:
            slug_source = f"{item['name']}-{slug_base}-nasdaq"
        elif ticker_symbol in DOWJONES30_EXTRA_TICKERS:
            slug_source = f"{item['name']}-{slug_base}-nyse"
        elif is_ftse:
            slug_source = f"{item['name']}-{slug_base}-lse"
        elif ticker_symbol in FTSEMIB_EXTRA_TICKERS:
            slug_source = f"{item['name']}-{slug_base}-it"
        elif ticker_symbol in CAC40_EXTRA_TICKERS:
            slug_source = f"{item['name']}-{slug_base}-fr"
        elif is_eurostoxx and not is_spanish and not is_dax:
            slug_source = f"{item['name']}-{slug_base}-eu"
        else:
            slug_source = f"{item['name']}-{slug_base}"

        asset = {
            "ticker": ticker_symbol,
            "slug": slugify(slug_source),
            "name": item["name"],
            "category": "Acción",
            "isEtf": False,
            "market": market_code,
            "index": index_label,
            "isIbex35": is_ibex,
            "isDax40": is_dax,
            "isEuroStoxx50": is_eurostoxx,
            "isCac40": is_cac40,
            "isFtseMib": is_ftse_mib,
            "isNasdaq100": is_nasdaq,
            "isDowJones30": is_dow,
            "isFtse100": is_ftse,
            "inContinuo": is_spanish,
            "country": country_code,
            "sector": info.get("sector") or default_sector,
            "industry": info.get("industry") or default_industry,
            "website": info.get("website"),
            "employees": employees_int,
            "headquarters": headquarters,
            "currency": currency_code,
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
        print(f"  [OK] {ticker_symbol} ({current_price} {asset['currency']})")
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

    print(f"\nCompletado: {len(results)} activos guardados.")


if __name__ == "__main__":
    main()
