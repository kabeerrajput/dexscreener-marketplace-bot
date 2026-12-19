# DEX Screener Marketplace Ad Order Bot

A Python and Selenium script that places a token advertisement order on marketplace.dexscreener.com and pays for it through Helio with a Phantom wallet.

## What it does

- Signs in to the marketplace with a Google account
- Fills in the advertisement order (chain, token address, title, pitch, image)
- Connects and unlocks a Phantom wallet browser extension
- Fills in the billing details and submits the payment

**Warning:** this script submits a real payment. Read the code before running it.

## Setup

Requires Python 3.10+ and Google Chrome.

1. `pip install -r requirements.txt`
2. Put the Phantom extension in the project folder as `phantom/` and `phantom.crx` (not included).
3. Set these environment variables:

```
GOOGLE_EMAIL=
GOOGLE_PASSWORD=
PHANTOM_WALLET_PIN=
PHANTOM_WALLET_PASSWORD=
SOLANA_TOKEN_ADDRESS=
IMAGE_DIRECTORY=
TITLE_TEXT=
PITCH_TEXT=
PAY_FULL_NAME=
PAY_EMAIL=
PAY_COUNTRY=
PAY_ADDRESS=
PAY_STREET_NAME=
PAY_STREET_NUMBER=
PAY_POST_ZIP_CODE=
```

4. Run `python MarketPlace.py`

Page selectors depend on the websites' current layout and may need updating.
