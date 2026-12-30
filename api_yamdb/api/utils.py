from datetime import timedelta

from django.core import signing

SALT = 'yamdb_confirmation'
MAX_AGE = timedelta(minutes=15)


def generate_confirmation_code(user_id):
    return signing.dumps({'user_id': user_id}, salt=SALT)


def validate_confirmation_code(code):
    try:
        data = signing.loads(
            code, salt=SALT, max_age=MAX_AGE.total_seconds(),
        )
    except signing.BadSignature:
        return None
    return data.get('user_id')
