from youtubesearchpython import VideosSearch
try:
    print('creating VideosSearch...')
    v = VideosSearch('test', limit=1)
    print('created, results length:', len(v.result().get('result', [])))
except Exception as e:
    import traceback
    traceback.print_exc()
    print('ERROR:', e)
