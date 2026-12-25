# prabhath-sample-calc
A simple arithmetic calculator built using Python and Streamlit

## Google sign-in

Any Google account allowed by your OAuth consent settings can use the calculator.

1. Run `py -3 -m pip install -r requirements.txt`.
2. In [Google Cloud](https://console.cloud.google.com/auth/clients), configure the OAuth audience and create a Web application client. Register `http://localhost:8501/oauth2callback` as an authorized redirect URI. Add test users if your external app is in testing.
3. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`. Fill in the Google client ID and client secret. Generate a separate cookie secret with `py -3 -c "import secrets; print(secrets.token_urlsafe(32))"` and paste it into `cookie_secret`. Keep these values private.
4. Run `py -3 -m streamlit run calculator.py`. Open `http://localhost:8501`, sign in, perform a calculation, and sign out from the sidebar.

For deployment, configure the same sections in your host's secrets settings. Set `redirect_uri` to your public HTTPS app URL followed by `/oauth2callback` and register that exact URI with Google.
