from flask import Flask
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

app = Flask(__name__)

@app.route("/")
def home():
    try:
        vault_url = "https://vaishnavi-kv.vault.azure.net/"

        credential = DefaultAzureCredential()
        client = SecretClient(
            vault_url=vault_url,
            credential=credential
        )

        db_name = client.get_secret("DbName").value
        db_password = client.get_secret("DbPassword").value

        return f"""
        <html>
        <body>
            <h1>Key Vault Integration Successful</h1>
            <p><b>DbName:</b> {db_name}</p>
            <p><b>DbPassword:</b> {db_password}</p>
        </body>
        </html>
        """

    except Exception as e:
        return f"<h2>Error</h2><pre>{str(e)}</pre>"
