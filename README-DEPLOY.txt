RENDER DEPLOYMENT

1. Put these files in one GitHub repository:
   - index.html
   - quiz_server.py
   - requirements.txt
   - Allinonefinal.csv  (you must copy this from your computer; it was not uploaded here)

2. In Render, choose New -> Web Service and connect the repository.
3. Runtime: Python 3
4. Build command: pip install -r requirements.txt
5. Start command: python quiz_server.py
6. Deploy. Render will provide a public https://....onrender.com URL.

IMPORTANT BEHAVIOUR
- This hosted copy is read-only: visitors cannot delete questions or edit explanations in the shared CSV.
- Quiz progress and bookmarks are stored in each visitor's own browser (localStorage/IndexedDB/cookie), not in one shared server file. Different friends therefore do not overwrite each other's progress.
- Render's free service filesystem is not durable. Do not rely on server-side file edits or uploads persisting across deploys/restarts.
- Keep Allinonefinal.csv in the same repository folder as index.html and quiz_server.py. The filename must match exactly, including capitalization.
- Do not upload the .bak backup unless you specifically need it.
