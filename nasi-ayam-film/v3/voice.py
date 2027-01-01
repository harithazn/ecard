"""FILM=name voice.py OUTDIR"""
import sys, os, runpy; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film
src = open(film.V2+'/voice.py').read().replace("def ph(word, shot):", "HAND.update(FILMHAND)\nWEAK.update({\"don't\": 'dˈOnt', \"didn't\": 'dˈɪdᵊnt', \"isn't\": 'ˈɪzᵊnt', 'this': 'ðˈɪs', 'then': 'ðˈɛn', 'they': 'ðA', 'its': 'ɪts', 'was': 'wʌz', 'while': 'wˌIl', 'only': 'ˈOnli', 'any': 'ˈɛni', 'until': 'əntˈɪl', 'through': 'θɹˈu'})\ndef ph(word, shot):", 1).replace("cue['_words'] = {}; d = cue['plating']; cue['_words']['plating'] = [round(sum(a+b for a, b, _ in d[:k]), 3) for k in range(4)]", "pass").replace("A recipe for nasi ayam with pandan, kicap, star anise and cardamom.", "A Malaysian recipe: "+film.F['title']+". Milo, kek batik, ayam masak merah, pecah minyak, cucur udang.")
exec(compile(src, 'voice', 'exec'), dict(__name__='__main__', FILMHAND=film.F['hand']))
