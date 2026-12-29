from http.server import HTTPServer, BaseHTTPRequestHandler
from kittenml import KittenTTS
import soundfile as sf, json, io

tts = KittenTTS("KittenML/kitten-tts-2")

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != '/tts':
            self.send_response(404); self.end_headers(); return
        length = int(self.headers.get('Content-Length', 0))
        body = json.loads(self.rfile.read(length) or b'{}')
        audio = tts.generate(body.get('text',''), voice=body.get('voice','Bruno'))
        buf = io.BytesIO()
        sf.write(buf, audio, tts.sample_rate, format='WAV')
        buf.seek(0)
        self.send_response(200)
        self.send_header('Content-Type', 'audio/wav')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(buf.read())

HTTPServer(('0.0.0.0', 8765), Handler).serve_forever()
