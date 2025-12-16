# Account Plan Generator - Streamlit Form

A simple web form that submits account data to your n8n workflow for automated account plan generation.

## Features

- Password-protected access
- Clean form interface for entering account details
- Submits directly to n8n webhook
- Includes sector type selection (for fiscal year logic)
- Optional previous engagement field

## Local Development

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create secrets file:
   ```bash
   mkdir -p .streamlit
   cp secrets.toml.example .streamlit/secrets.toml
   ```

3. Edit `.streamlit/secrets.toml` with your password and webhook URL

4. Run locally:
   ```bash
   streamlit run app.py
   ```

## Deploy to Streamlit Cloud

1. Push this folder to a GitHub repository

2. Go to [share.streamlit.io](https://share.streamlit.io)

3. Click "New app" and connect your repo

4. Set the main file path to `app.py`

5. Before deploying, add your secrets:
   - Click "Advanced settings"
   - In the "Secrets" section, add:
     ```toml
     password = "your-secure-password"
     webhook_url = "https://jonny1521.app.n8n.cloud/webhook/account-plan-generator"
     ```

6. Deploy!

## Important Notes

### Webhook URLs

n8n has two webhook URLs:
- **Test URL**: `https://xxx.app.n8n.cloud/webhook-test/account-plan-generator` 
  - Only works when you click "Listen for test event"
- **Production URL**: `https://xxx.app.n8n.cloud/webhook/account-plan-generator`
  - Works when workflow is activated

Make sure to:
1. Use the **Production URL** (without `-test`) in your secrets
2. **Activate your n8n workflow** before using the form

### Timeout Handling

The form has a 30-second timeout. If your n8n workflow takes longer to process, you'll see a timeout warning but the workflow will continue running in the background.
