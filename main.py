import os
import subprocess
import datetime
from dotenv import load_dotenv

load_dotenv()

# Database config (from your Django settings)
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")

def backup_postgres():
    # Directory for storing backups
    backup_dir = os.getenv("BACKUP_DIR")
    os.makedirs(backup_dir, exist_ok=True)

    # File with timestamp
    # timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    timestamp = datetime.datetime.now().strftime("%d-%b-%Y")
    backup_file = os.path.join(backup_dir, f"{DB_NAME}_backup_{timestamp}.sql")

    # Set environment variable for password (avoids password prompt)
    env = os.environ.copy()
    env["PGPASSWORD"] = DB_PASSWORD

    try:
        with open(backup_file, "w") as f:
            subprocess.run(
                [
                    "pg_dump",
                    "-h", DB_HOST,
                    "-p", DB_PORT,
                    "-U", DB_USER,
                    DB_NAME,
                ],
                stdout=f,
                stderr=subprocess.PIPE,
                text=True,
                check=True,
                env=env,
            )
        print(f"✅ Backup successful! File saved at: {backup_file}")
    except subprocess.CalledProcessError as e:
        print("❌ Backup failed!")
        print(e.stderr)

if __name__ == "__main__":
    backup_postgres()
