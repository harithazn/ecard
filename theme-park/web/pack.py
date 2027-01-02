# Gathers the pictures for the web page: pack 0 is everything small, the others are the rides, street by street. Result: web/packs
import json, base64, os
H = os.path.dirname(os.path.abspath(__file__)); A = H + '/../assets'; P = json.load(open(A + '/park.json')); D = json.load(open(A + '/demo.json')); os.makedirs(H + '/packs', exist_ok=True); b = lambda f: [f, base64.b64encode(open(f'{A}/{f}', 'rb').read()).decode()]
small = [e['file'] for e in P['things'] if e['kind'] not in ('ride', 'item')] + [w['file'] for w in P['ways']] + ['ground/grass.png']; F = {e['kind'] + '/' + e['id']: e['file'] for e in P['things']}
rides = [F[k] for k, x, y in sorted((p for p in D['put'] if p[0].startswith('ride/')), key=lambda p: (p[2], p[1]))]; N = 6; n = -(-len(rides) // N); packs = [small] + [rides[i * n:(i + 1) * n] for i in range(N)]
for i, p in enumerate(packs): json.dump([b(f) for f in p], open(f'{H}/packs/{i}.json', 'w'), separators=(',\n', ':')); print(i, len(p), os.path.getsize(f'{H}/packs/{i}.json') // 1024, 'KB')
D['packs'] = N; json.dump(D, open(H + '/packs/demo.json', 'w'), separators=(',', ':')); json.dump(dict(things=[e for e in P['things'] if e['kind'] != 'item']), open(H + '/packs/park.json', 'w'), separators=(',', ':'))
