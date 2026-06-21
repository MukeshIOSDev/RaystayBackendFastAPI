# RaystayBackendFastAPI

Think of this structure like a Professional Restaurant:

  1. The 3-Layer Flow (The "Restaurant" Analogy)

  ┌────────────┬───────────────────┬──────────┬─────────────────────────────────────────────────────────────────────┐
  │ Layer      │ Folder            │ Analogy  │ Responsibility                                                      │
  ├────────────┼───────────────────┼──────────┼─────────────────────────────────────────────────────────────────────┤
  │ API        │ app/api/          │ The      │ Takes the request from the user, checks if it's valid, and hands    │
  │            │                   │ Waiter   │ the result back.                                                    │
  │ Service    │ app/services/     │ The Chef │ Contains the "secret sauce" (Business Logic). It doesn't care about │
  │            │                   │          │ the database or the internet; it just knows how to process data.    │
  │ Repository │ app/repositories/ │ The      │ The only one allowed to touch the Database. It fetches or saves raw │
  │            │                   │ Pantry   │ data.                                                               │
  └────────────┴───────────────────┴──────────┴─────────────────────────────────────────────────────────────────────┘
  ---

  2. Trace a Request (The "Life of a GET Request")

  If you want to understand the code, follow this path for GET /privacy-policy:

   1. Entry Point (app/api/v1/endpoints/legal.py):
       * The user hits the URL.
       * The router.get function triggers.
       * It asks for the LegalService via Depends().
   2. The Logic (app/services/legal_service.py):
       * The Service says: "I need a document of type PRIVACY_POLICY."
       * It calls the Repository.
   3. The Database (app/repositories/legal_repository.py):
       * The Repository runs the SQL (using SQLAlchemy) to find the record in sql_app.db.
       * It returns the data back up the chain.

  ---

  3. Folder Breakdown for Beginners

   * app/models/: These are your Database Tables. If you want a new table, you add a class here.
   * app/schemas/: These are Data Filters. They define what data is allowed to enter (Request) or leave (Response) your
     API. It prevents passwords from being sent to the frontend accidentally.
   * app/core/: The "Brain". It holds your secret keys, configuration, and settings.
   * app/main.py: The "Glue". It connects all the routers together.

  ---

  4. How to Learn This Project

  Don't try to learn it all at once. Do this:

   1. Read app/api/v1/endpoints/legal.py: This is where the URLs live.
   2. Look at app/schemas/legal.py: See how we define what a "Legal Document" looks like.
   3. Use the Swagger Docs (/docs): It’s the best way to see the "Result" of your code without looking at files.