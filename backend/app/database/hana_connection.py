from hdbcli import dbapi
from dotenv import load_dotenv
from pathlib import Path
import os

# Load .env from backend root
env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=env_path)

def get_hana_connection():

    print("HANA_HOST =", os.getenv("HANA_HOST"))
    print("HANA_PORT =", os.getenv("HANA_PORT"))
    print("HANA_USER =", os.getenv("HANA_USER"))
    print("HANA_PASSWORD =", "Loaded" if os.getenv("HANA_PASSWORD") else "NOT FOUND")

    connection = dbapi.connect(
        address=os.getenv("HANA_HOST"),
        port=int(os.getenv("HANA_PORT")),
        user=os.getenv("HANA_USER"),
        password=os.getenv("HANA_PASSWORD"),
        encrypt=os.getenv("HANA_ENCRYPT", "true").lower() == "true",
        sslValidateCertificate=os.getenv("HANA_SSL_VALIDATE", "false").lower() == "true"
    )

    return connection