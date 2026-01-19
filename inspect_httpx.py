import httpx
import inspect
print('httpx', getattr(httpx, '__version__', None))
print('post:', httpx.post)
try:
    print('signature:', inspect.signature(httpx.post))
except Exception as e:
    print('signature error:', e)
