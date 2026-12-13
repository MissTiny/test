from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>我的小网页</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      font-family: Arial, "Microsoft YaHei", sans-serif;
      color: #183153;
      background: linear-gradient(135deg, #dbeafe, #fce7f3);
    }
    .card {
      width: min(520px, calc(100% - 40px));
      padding: 48px;
      text-align: center;
      border-radius: 24px;
      background: rgba(255, 255, 255, 0.92);
      box-shadow: 0 20px 50px rgba(51, 65, 85, 0.15);
    }
    h1 { margin: 0 0 16px; font-size: 40px; }
    p { margin: 0 0 28px; color: #64748b; }
    button {
      border: 0;
      border-radius: 999px;
      padding: 12px 24px;
      color: white;
      background: #2563eb;
      font-size: 16px;
      cursor: pointer;
    }
    button:hover { background: #1d4ed8; }
  </style>
</head>
<body>
  <main class="card">
    <h1>你好，世界！</h1>
    <p>这是一个由 Python 服务器运行的小网页。</p>
    <button id="helloButton">点我打招呼</button>
  </main>
  <script>
    document.getElementById("helloButton").addEventListener("click", () => {
      alert("欢迎来到我的小网页！");
    });
  </script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return

        body = HTML.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print("%s - %s" % (self.address_string(), format % args))


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("网页已启动：http://127.0.0.1:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n服务器已停止")
    finally:
        server.server_close()
