# This computer only. Add a name here if you really serve it elsewhere.
import os as _os
ALLOWED_HOSTS = [h for h in _os.getenv("ALLOWED_HOSTS", "localhost,127.0.0.1,crm-service").split(",") if h]
CORS_ALLOW_ALL_ORIGINS = False          # allowing any website while also sending
CORS_ALLOWED_ORIGINS = [                # credentials let any page act as the user
    "http://localhost:3000", "http://127.0.0.1:3000",
    "http://localhost:5273", "http://127.0.0.1:5273",
]
CORS_ALLOW_CREDENTIALS = True
