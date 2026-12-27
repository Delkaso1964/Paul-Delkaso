def schedule(requests):
    return sorted(requests, key=lambda r: (-r['priority'], r['id']))

if __name__ == '__main__':
    print(schedule([{'id':'A','priority':1},{'id':'B','priority':2}]))
