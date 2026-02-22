from google.oauth2 import service_account
from googleapiclient.discovery import build

credentials = service_account.Credentials.from_service_account_file(
    "llm-proyecto-487419-fb2b975668e4.json",
    scopes=["https://www.googleapis.com/auth/calendar"],
)
service = build("calendar", "v3", credentials=credentials)

CALENDAR_ID = "juandagarcial@gmail.com"

# Insertar el calendario en la lista de la service account
print("📌 Suscribiendo la service account al calendario...")
try:
    service.calendarList().insert(body={"id": CALENDAR_ID}).execute()
    print("✅ Calendario añadido exitosamente!\n")
except Exception as e:
    print(f"⚠️  {e}\n")

# Listar calendarios
result = service.calendarList().list().execute()
calendars = result.get("items", [])

print(f"Calendarios encontrados: {len(calendars)}\n")
for cal in calendars:
    print(f"  Nombre: {cal['summary']}")
    print(f"  ID:     {cal['id']}")
    print(f"  Acceso: {cal.get('accessRole', 'N/A')}")
    print()
