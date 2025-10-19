import os, ssl, http.server


def main():
  httpd = http.server.HTTPServer(('', 8081), http.server.SimpleHTTPRequestHandler)
  context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
  context.load_cert_chain(certfile="cert.crt", keyfile="cert.key")
  httpd.socket = context.wrap_socket(httpd.socket, server_side=True)

  os.chdir('web')

  httpd.serve_forever()


if __name__ == "__main__":
  main()
