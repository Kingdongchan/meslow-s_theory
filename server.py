from http.server import HTTPServer, BaseHTTPRequestHandler
 
class server_maker(BaseHTTPRequestHandler):
    def do_GET(self):
        
        if self.path == "/theory.html":
                
            self.send_response(200)
            
            self.send_header("content-type", "text/html; charset=utf-8")
            self.end_headers()
            
            with open("theory.html") as t:
                content = t.read() 
                
                self.wfile.write(content.encode("utf-8"))
                
        elif self.path == "/style.css":
           
            self.send_response(200)
            
            self.send_header("content-type", "text/css; charset=utf-8")
            self.end_headers()
            
            with open("style.css") as t:
                content = t.read() 
                
                self.wfile.write(content.encode("utf-8"))
                 
            # with open("style.css") as s:
            #     style = s.read()
                
            #     self.wfile.write(style.encode("utf-8"))
server = HTTPServer(("",8000), server_maker)

try:
    server.serve_forever()
except:
    pass