import uuid
import base64

def suid():
    # Generate a standard UUID using uuid4()
    standard_uuid = uuid.uuid4()
    # Encode the UUID to base64 and convert to a string
    short_uuid = base64.urlsafe_b64encode(standard_uuid.bytes).decode('utf-8')[:8]
    return short_uuid