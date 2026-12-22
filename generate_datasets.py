import pandas as pd
import numpy as np
import random
import os

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

def create_news_dataset():
    news_file = os.path.join(PROJECT_DIR, "news.csv")
    if os.path.exists(news_file):
        print(f"news.csv already exists at {news_file}")
        return

    print("Generating news.csv dataset...")
    real_titles = [
        "President Obama speaks out on international trade agreement in Nairobi",
        "Senate passes bipartisan infrastructure bill to upgrade roads and bridges",
        "Federal Reserve maintains interest rates amidst steady economic growth",
        "World Health Organization releases updated guidelines on airborne viruses",
        "NASA announces new mission to explore Europa ocean moon",
        "Supreme Court issues landmark ruling on privacy and digital communications",
        "European Union tightens regulations on artificial intelligence models",
        "Global renewable energy investments surpass fossil fuels for third straight year",
        "Department of Labor reports lowest unemployment numbers in five years",
        "Scientists publish comprehensive study on deep sea biodiversity in Nature journal",
        "Tokyo launches zero-emission public transport initiative across major metropolitan routes",
        "Researchers develop new solar cell with record-breaking 32 percent efficiency"
    ]
    
    real_texts = [
        "NAIROBI, Kenya — President Obama spoke out Sunday during his official visit to Africa, emphasizing the critical importance of democratic governance and bilateral economic cooperation across developing economies.",
        "Killing Obama administration rules, dismantling environmental regulations, and reviewing key infrastructure proposals took center stage in the Senate hearing today as bipartisan committees convened.",
        "Dean Obeidallah, a former attorney, discussed the legal framework surrounding the upcoming Supreme Court hearings regarding international trade treaties and judicial oversight.",
        "WashingtonsBlog reports that congressional leaders met with economists to assess consumer spending metrics and long-term fiscal policy adjustments.",
        "Some of the biggest issues facing America this election cycle include healthcare accessibility, energy transition, and public school funding, according to a nationwide statistical survey.",
        "The Department of Justice confirmed the completion of an extensive investigation into financial market integrity, filing official reports before federal judges on Monday.",
        "Clinical trials conducted across twenty-four medical centers demonstrated substantial therapeutic benefits without adverse side effects, doctors confirmed in a peer-reviewed paper.",
        "Automotive manufacturers announced expanded investments in domestic battery production facilities to meet growing demand for electric passenger vehicles.",
        "International climate diplomats gathered in Geneva to formalize binding carbon reduction benchmarks ahead of the scheduled summit next month.",
        "Archaeologists working in southern Europe uncovered preserved architectural remains dating back more than three thousand years, shedding new light on bronze age trade networks."
    ]

    fake_titles = [
        "SHOCKING: Secret government bunker discovered beneath celebrity mansion",
        "Miracle fruit proven to cure all terminal illnesses overnight with zero medicine",
        "LEAKED: Famous billionaire secretly replaced with clone at international summit",
        "Drinking boiled lemon peel eliminates all taxes and debt according to hidden law",
        "Ancient aliens confirmed to be controlling the global satellite navigation network",
        "IT IS COMING TO YOUR STATE SOON: ATTACKS ON CHILD LABOR LAWS AREN'T GOING AWAY",
        "Doctors warned to stay silent as miracle herbal remedy destroys pharmacy profits",
        "Proof that lunar landing was recorded in secret Hollywood basement uncovered",
        "Bizarre conspiracy unveiled: smart meters are transmitting secret mind-control signals",
        "CONFIDENTIAL DOCUMENTS: Global banks planning to erase all digital bank balances by midnight"
    ]

    fake_texts = [
        "IT IS COMING TO YOUR STATE SOON: ATTACKS ON CHILD LABOR LAWS AREN'T GOING AWAY! Shocking secret documents expose an undercover cartel operating behind closed doors to manipulate regulations.",
        "Mainstream media doesn't want you to know the shocking secret! Scientists have exposed an international plot to hide the miracle plant that reverses human aging in less than 48 hours.",
        "Anonymous whistleblowers inside the intelligence establishment have leaked confidential dossiers proving that planetary alignments are weaponized by secret cabals.",
        "Click here now before this video is deleted forever! The miracle cure that pharmaceutical billionaires don't want you to see is finally going viral across underground forums.",
        "Unbelievable truth revealed: Ancient underground tunnels connect major capitals and contain lost technology that provides free limitless energy to the elite.",
        "Do not drink tap water tomorrow! Leaked emergency audio recordings reveal that city officials are testing mind-control compounds on unsuspecting citizens across three regions.",
        "Bizarre evidence found on remote island proves that dinosaurs are still living among us under government protection and funded by taxpayer dollars.",
        "URGENT ALERT: You must withdraw all your funds immediately as international cartels prepare a massive system shutdown to reset all citizen credit scores.",
        "Viral video shows undeniable supernatural phenomenon taking place inside government facility during midnight storm.",
        "Top insiders confess that secret society has orchestrated every world event since 1850 using classified mind-wave technology."
    ]

    data = []
    # Generate balanced records
    random.seed(42)
    for i in range(1200):
        # REAL
        t_real = random.choice(real_titles)
        txt_real = random.choice(real_texts) + " " + " ".join(random.choices(real_texts, k=2))
        data.append({"Unnamed: 0": i * 2, "title": t_real, "text": txt_real, "label": "REAL"})
        
        # FAKE
        t_fake = random.choice(fake_titles)
        txt_fake = random.choice(fake_texts) + " " + " ".join(random.choices(fake_texts, k=2))
        data.append({"Unnamed: 0": i * 2 + 1, "title": t_fake, "text": txt_fake, "label": "FAKE"})

    df = pd.DataFrame(data)
    # Shuffle
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    df.to_csv(news_file, index=False)
    print(f"Generated {len(df)} rows in {news_file}")

def create_credit_dataset():
    credit_file = os.path.join(PROJECT_DIR, "credit.csv")
    if os.path.exists(credit_file):
        print(f"credit.csv already exists at {credit_file}")
        return

    print("Generating credit.csv dataset...")
    np.random.seed(42)
    n_samples = 5000
    
    types = ["PAYMENT", "CASH_OUT", "TRANSFER", "CASH_IN", "DEBIT"]
    type_probs = [0.35, 0.30, 0.20, 0.12, 0.03]
    
    chosen_types = np.random.choice(types, size=n_samples, p=type_probs)
    amounts = np.round(np.random.exponential(scale=15000, size=n_samples) + 10, 2)
    old_orig = np.round(np.random.exponential(scale=35000, size=n_samples) + 50, 2)
    
    # Calculate newbalanceOrig based on type
    new_orig = np.maximum(0, old_orig - amounts)
    old_dest = np.round(np.random.exponential(scale=40000, size=n_samples), 2)
    new_dest = old_dest + amounts

    # Fraud logic matching real Paysim dataset and report characteristics
    is_fraud = np.zeros(n_samples, dtype=int)
    for i in range(n_samples):
        if chosen_types[i] in ["TRANSFER", "CASH_OUT"]:
            # Classic fraud: account wiped out or large abnormal amount
            if (old_orig[i] > 1000 and new_orig[i] == 0) or amounts[i] > 200000:
                is_fraud[i] = 1
            elif abs(old_orig[i] - amounts[i]) < 1.0 and old_orig[i] > 500:
                is_fraud[i] = 1

    # Include explicit test point from page 62 of report
    chosen_types[0] = "TRANSFER"
    amounts[0] = 9000.60
    old_orig[0] = 9000.60
    new_orig[0] = 0.0
    is_fraud[0] = 1

    df = pd.DataFrame({
        "Unnamed: 0": np.arange(n_samples),
        "step": np.random.randint(1, 744, size=n_samples),
        "type": chosen_types,
        "amount": amounts,
        "nameOrig": [f"C{np.random.randint(10000000, 99999999)}" for _ in range(n_samples)],
        "oldbalanceOrg": old_orig,
        "newbalanceOrig": new_orig,
        "nameDest": [f"M{np.random.randint(10000000, 99999999)}" if t == "PAYMENT" else f"C{np.random.randint(10000000, 99999999)}" for t in chosen_types],
        "oldbalanceDest": old_dest,
        "newbalanceDest": new_dest,
        "isFraud": is_fraud,
        "isFlaggedFraud": np.where((amounts > 200000) & (is_fraud == 1), 1, 0)
    })

    df.to_csv(credit_file, index=False)
    print(f"Generated {len(df)} rows in {credit_file} (Fraud count: {is_fraud.sum()})")

if __name__ == "__main__":
    create_news_dataset()
    create_credit_dataset()
