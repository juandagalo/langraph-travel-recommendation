from datetime import datetime, timedelta, timezone

from google.oauth2 import service_account
from googleapiclient.discovery import build

SERVICE_ACCOUNT_FILE = "llm-proyecto-487419-fb2b975668e4.json"
SCOPES = ["https://www.googleapis.com/auth/calendar"]
CALENDAR_ID = "juandagarcial@gmail.com"


def main():
    # Autenticación
    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=SCOPES,
    )
    service = build("calendar", "v3", credentials=credentials)

    print("🔑 Autenticación exitosa!")
    print(f"📧 Service Account: {credentials.service_account_email}\n")

    # Detectar calendarios accesibles
    calendar_id = CALENDAR_ID
    try:
        calendar_list = service.calendarList().list().execute()
        calendars = calendar_list.get("items", [])
    except Exception as e:
        print(f"❌ Error listando calendarios: {e}")
        calendars = []

    print("📅 Calendarios accesibles:")
    if calendars:
        for cal in calendars:
            print(f"  - {cal['summary']} (ID: {cal['id']})")
        calendar_id = calendars[0]["id"]
    else:
        print("  (ninguno compartido, usando calendario de la service account)")
    print()

    # Crear evento de prueba para mañana
    tomorrow = datetime.now(timezone.utc) + timedelta(days=1)
    event_start = tomorrow.replace(hour=10, minute=0, second=0, microsecond=0)
    event_end = event_start + timedelta(hours=1)

    event_body = {
        "summary": "Evento de prueba - LLM Calendar",
        "description": "Evento creado automáticamente para probar la integración.",
        "start": {"dateTime": event_start.isoformat(), "timeZone": "UTC"},
        "end": {"dateTime": event_end.isoformat(), "timeZone": "UTC"},
    }

    print("➕ Creando evento de prueba para mañana...")
    try:
        created = service.events().insert(calendarId=calendar_id, body=event_body).execute()
        print(f"✅ Evento creado: {created['summary']}")
        print(f"   ID:     {created['id']}")
        print(f"   Inicio: {created['start']['dateTime']}")
        print(f"   Link:   {created.get('htmlLink', 'N/A')}\n")
    except Exception as e:
        print(f"❌ Error creando evento: {e}\n")
        return

    # Consultar eventos de los próximos 7 días
    now = datetime.now(timezone.utc)
    cal_name = calendars[0]["summary"] if calendars else "Service Account Calendar"
    print(f"📆 Eventos en '{cal_name}' (próximos 7 días):")

    try:
        events_result = service.events().list(
            calendarId=calendar_id,
            timeMin=now.isoformat(),
            timeMax=(now + timedelta(days=7)).isoformat(),
            singleEvents=True,
            orderBy="startTime",
        ).execute()

        events = events_result.get("items", [])
        if not events:
            print("  No hay eventos en los próximos 7 días.")
        else:
            for ev in events:
                start = ev["start"].get("dateTime", ev["start"].get("date"))
                summary = ev.get("summary", "(sin título)")
                print(f"  {start} - {summary}")
    except Exception as e:
        print(f"❌ Error consultando eventos: {e}")

    print("\n✅ Test completado!")


if __name__ == "__main__":
    main()
