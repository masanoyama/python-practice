def get_level(msg):
    try:
        return msg.split()[0]
    except IndexError:
        return None

print(get_level("ERROR disk full"))   # ERROR
print(get_level("INFO start"))        # INFO
print(get_level(123))                  # None