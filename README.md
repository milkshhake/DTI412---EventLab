# EventHub practice project

## Run locally

In PowerShell, open this folder and run

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe manage.py migrate
.\venv\Scripts\python.exe manage.py runserver
```

The API is available at http://127.0.0.1:8000/api/ . The server is for local practice.

## Test

```powershell
.\venv\Scripts\python.exe manage.py test
```

Import EventHub_API_Tests.postman_collection.json into Postman and run the requests in order. The collection saves created IDs and checks response status codes. Use a fresh local database or a unique category slug and attendee email if repeating the collection.

## API

Categories, organizers, attendees and events support list, create, retrieve, update and delete under /api/<resource>/. Events support active=true, affordable_or_web=true, over_capacity=true and category=<slug> query parameters.

EventQuerySet.active joins category and organizer and prefetches attendees. affordable_or_web uses Q. over_capacity compares an annotated attendee count with max_capacity using F.

## Scope

The organizer and attendee records are ordinary data models. The requested custom email authentication is not implemented. The Postman collection is supplied for manual execution. Automated Django tests were run locally. The report uses generated source images and automated test results, with no Postman screenshots or student ID supplied.
