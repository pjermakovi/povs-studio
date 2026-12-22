import http.server,os,functools
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s,p):
        r=super().translate_path(p); return r+".html" if not os.path.exists(r) and os.path.exists(r+".html") else r
    def log_message(s,*a):pass
http.server.ThreadingHTTPServer(("127.0.0.1",8123),functools.partial(H,directory="/tmp/pst")).serve_forever()
