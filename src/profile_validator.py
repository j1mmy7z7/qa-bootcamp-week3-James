
# the Userprofile could be created to a class if we want to enforce strict objects
# dictonaries with keys could work like typescript objects
# isNotified will just have to take in a dict then check the keys to asser values
# The setting field could just be omitted from a dictonary , if the functoin cannot find a setting field
# we just return false
# If settings is present but the dict inside is empty then it returns false
# instead of ? we just don't enter the data at all.


user_one = {
  'id': 1,
  'username': "user_one",
  'settings': {'notifications': True}
}

user_two = {
    'id': 2,
    'username': 'user_two'
}

user_thee = {
    'id': 3,
    'username': 'user_three',
    'settings': None
}


def is_notified(user: dict) -> bool:
    settings = user.get('settings') or {}
    return settings.get('notifications', False)


print(f'user with notification --{is_notified(user_one)}')
print(f'user with no settings field --{is_notified(user_two)}')
print(f'use with settings but no notification --{is_notified(user_thee)}')
