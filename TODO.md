# TODO: Fix Patient Data Saving and ASGI Import Error

## Completed
- [x] Updated `app/config.py` to provide default values for required settings (supabase_url, supabase_key, supabase_service_role_key, database_url, secret_key) to prevent import failures when .env is incomplete or missing.
- [x] Modified `run.py` to import the FastAPI app directly (`from app.main import app`) and pass it to `uvicorn.run()` instead of using the string "app.main:app", ensuring the app can be imported and started from the project root directory.
- [x] Fixed ASGI import error: The error "Could not import module 'main'" occurs when running `uvicorn main:app --reload` from BACKEND directory because the app is in `app/main.py`. Correct commands: `uvicorn app.main:app --reload` from BACKEND, or `python run.py` from project root.

## Pending
- [ ] Ensure `.env` file exists in `BACKEND/` directory with correct `DATABASE_URL` (e.g., `postgresql://postgres:password@localhost/medical_hub` based on alembic.ini). If using Supabase, update accordingly.
- [ ] Run database migrations if needed: From `BACKEND/` directory, execute `alembic upgrade head` to apply any pending migrations.
- [ ] Start the server: From project root (`Medical-Hub-main_d`), run `python Medical-Hub-main/BACKEND/run.py`. Verify it starts without the "Could not import module 'main'" error.
- [ ] Test patient creation: Use a tool like curl or Postman to send a POST request to `http://localhost:8000/api/getid/` with form data (name, email, password, contact, dob, aadhar_no, gender, blood_group, address, city, state, pincode). Check the response for a generated `health_id` and verify the data is saved in the database.
- [ ] If patient data still not saving, check server logs for errors (e.g., IntegrityError for duplicate aadhar/email, or health_id collision). Add logging in `crud.py` if needed for debugging.
- [ ] Test patient visit submission: POST to `http://localhost:8000/api/patient_history/` with visit data, using the health_id as patient_id.

## Notes
- Patient IDs (health_id) are auto-generated in `UserProfile.generate_health_id()` using name, DOB, Aadhar, and timestamp. If collisions occur (rare), consider improving the generation logic (e.g., add more randomness).
- Database tables are created automatically on app startup via `Base.metadata.create_all()`.
- If issues persist, ensure PostgreSQL is running and accessible with the provided DATABASE_URL.
