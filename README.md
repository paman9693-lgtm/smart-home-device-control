# Smart Home Device Control

A Django dashboard for adding electronic devices and saving their ON/OFF status.
The dashboard simulates device state in the database; controlling real appliances
requires an IoT or hardware integration.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. Add a device, then use its switch to save its
ON/OFF state. The original calculator is available at `/calculator/`.

## Tests

```powershell
python manage.py test devices calculator
```
