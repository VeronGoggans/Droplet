from droplet import Droplet
from droplet.core.exceptions import RateLimitExceededError

cache = Droplet(mode='persistent')
cache.rate_limit('user123', 100, 60)

try:
    for i in range(101):
        cache.increment_rate_limit('user123')
except RateLimitExceededError as e:
    print(str(e))
    print('server returning 426')

print('server continueing without crashing')
