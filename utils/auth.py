import config
def check_login(username, password):
    return username == config.USERNAME and password == config.PASSWORD