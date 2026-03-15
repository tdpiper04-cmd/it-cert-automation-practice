
#!/usr/bin/env python3

import re



def validate_user(username, minlen):

    """Checks if the received username matches the required conditions."""

    if type(username) != str:

        raise TypeError("username must be a string")

    if minlen < 1:

        raise ValueError("minlen must be at least 1")

    

    # Usernames can't be shorter than minlen

    if len(username) < minlen:

        return False

    

    # Rule 1: Must start with a letter: ^[a-z]

    # Rule 2: Followed by letters, numbers, dots, or underscores: [a-z0-9._]*

    # Rule 3: Must go until the end of the string: $

    if not re.match('^[a-z][a-z0-9._]*$', username):

        return False

        

    return True



# --- Test Cases ---

print(validate_user("blue.kale", 3))       # Expected: True

print(validate_user(".blue.kale", 3))      # Expected: False (Starts with a dot)

print(validate_user("red_quinoa", 4))      # Expected: True

print(validate_user("_red_quinoa", 4))     # Expected: False (Starts with underscore)


