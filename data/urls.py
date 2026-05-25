BASE_URL = 'https://stellarburgers.education-services.ru'

# API
REGISTER_ENDPOINT = '/api/auth/register'
LOGIN_ENDPOINT = '/api/auth/login'
USER_ENDPOINT = '/api/auth/user'
INGREDIENTS_ENDPOINT = '/api/ingredients'
ORDERS_ENDPOINT = '/api/orders'

# Страницы — профиль на /account, история на /account/order-history
LOGIN_URL = BASE_URL + '/login'
FORGOT_PASSWORD_URL = BASE_URL + '/forgot-password'
RESET_PASSWORD_URL = BASE_URL + '/reset-password'
PROFILE_URL = BASE_URL + '/account'
ORDER_HISTORY_URL = BASE_URL + '/account/order-history'
FEED_URL = BASE_URL + '/feed'
