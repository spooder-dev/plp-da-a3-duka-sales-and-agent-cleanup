import pandas as pd


def clean_agent_data(txns, agents):
    """
    Cleans the mobile money transaction dataset and merges it
    with the agent register.

    Parameters
    ----------
    txns : pandas.DataFrame
        Transaction dataset.

    agents : pandas.DataFrame
        Agent register.

    Returns
    -------
    clean_df : pandas.DataFrame
        Cleaned and merged transaction data.

    log : list
        Summary of the cleaning steps performed.
    """

    log = []

    # -----------------------------
    # Remove duplicate transactions
    # -----------------------------
    before = len(txns)

    txns = txns.drop_duplicates(
        subset="txn_id",
        keep="first"
    )

    removed = before - len(txns)

    log.append(
        f"Removed {removed} duplicate transactions."
    )

    # -----------------------------
    # Standardise transaction types
    # -----------------------------
    txns["txn_type"] = (
        txns["txn_type"]
        .str.strip()
        .str.lower()
        .replace({
            "deposit": "Deposit",
            "withdrawal": "Withdrawal"
        })
    )

    log.append(
        "Standardised transaction types."
    )

    # -----------------------------
    # Convert amount to numeric
    # -----------------------------
    txns["amount"] = pd.to_numeric(
        txns["amount"],
        errors="coerce"
    )

    # -----------------------------
    # Convert transaction date
    # -----------------------------
    txns["txn_date"] = pd.to_datetime(
        txns["txn_date"],
        errors="coerce"
    )

    log.append(
        "Converted amount and txn_date to correct data types."
    )

    # -----------------------------
    # Flag missing values
    # -----------------------------
    txns["amount_imputed"] = txns["amount"].isna()

    median_amount = txns["amount"].median()

    txns["amount"] = txns["amount"].fillna(
        median_amount
    )

    log.append(
        "Imputed missing amounts using the median."
    )

    # -----------------------------
    # Detect outliers
    # -----------------------------
    Q1 = txns["amount"].quantile(0.25)

    Q3 = txns["amount"].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR

    upper = Q3 + 1.5 * IQR

    txns["is_outlier"] = (
        (txns["amount"] < lower)
        |
        (txns["amount"] > upper)
    )

    log.append(
        "Flagged outliers using the IQR method."
    )

    # -----------------------------
    # Merge with agents
    # -----------------------------
    clean_df = txns.merge(
        agents,
        on="agent_id",
        how="left"
    )

    unknown_agents = clean_df["county"].isna().sum()

    log.append(
        f"Found {unknown_agents} transactions with unknown agents."
    )

    return clean_df, log