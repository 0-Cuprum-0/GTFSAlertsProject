from http.server import BaseHTTPRequestHandler, HTTPServer
import threading
import time
import socket
import sys
import json

UDP_PORT = 8082

def get_timestamp():

        with open("/home/cuprum/GTFSAlertsProject/json/data.json" , "r") as file:
            return json.load(file)["timestamp"]



class MyHandler(BaseHTTPRequestHandler):


       def do_GET(self):
        if self.path == "/hello_there":

            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b"Hello, World!")
        elif self.path == "/timestamp":
            ts = get_timestamp()
            print(ts)
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(f"{ts}".encode())
        elif self.path == "/data":
            with open("/home/cuprum/GTFSAlertsProject/json/data.json" , "r") as file:
                body= json.load(file)

            response_body = json.dumps(body).encode("utf-8")
            #response_body = file.read()

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response_body)))
            self.end_headers()

            self.wfile.write(response_body)

        else:
            body = {
                "error": "Route not found"
            }

            response_body = json.dumps(body).encode("utf-8")

            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response_body)))
            self.end_headers()

            self.wfile.write(response_body)


def run(server_class=HTTPServer, handler_class=MyHandler, port=8000):
    server_address = ('0.0.0.0', port)
    httpd = server_class(server_address, handler_class)
    httpd.serve_forever()




def udp_send():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    while True: 
        host = "localhost"

        hostname = socket.gethostname()
        IPAddr = socket.gethostbyname(hostname)

        s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        msg = str(get_timestamp()).encode('utf-8')
        
        # '<broadcast>' shouts to the entire Wi-Fi network, not localhost
        s.sendto(msg, ('<broadcast>', UDP_PORT))
        print("sending: ", get_timestamp())
        time.sleep(2)
        s.sendto(msg, (host, UDP_PORT))

if __name__ == "__main__":
    udp_thread = threading.Thread(target=udp_send, daemon = True)
    udp_thread.start()
    run()
    
    
