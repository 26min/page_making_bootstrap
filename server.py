from http.server import BaseHTTPRequestHandler, HTTPServer
import os

PORT = 8000


class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path

        # Определяем, какой файл открывать в зависимости от адреса в браузере
        if path == "/" or path == "/index":
            file_name = "index.html"
        elif path == "/catalog":
            file_name = "catalog.html"
        elif path == "/category":
            file_name = "category.html"
        elif path == "/contacts":
            file_name = "contacts.html"
        else:
            # Если адрес введен неверно — отдаем ошибку 404
            self.send_response(404)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(bytes("<h3>Ошибка 404: Страница не найдена</h3>", "utf-8"))
            return

        # Проверяем физическое наличие файла в папке проекта
        if os.path.exists(file_name):
            self.send_response(200)
            # В соответствии с заданием меняем Content-type на text/html
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()

            # Читаем файл через требуемый with open()
            with open(file_name, "r", encoding="utf-8") as file:
                html_content = file.read()

            self.wfile.write(bytes(html_content, "utf-8"))
        else:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(bytes(f"<h3>Ошибка: Файл {file_name} не найден в папке проекта!</h3>", "utf-8"))


def run():
    server_address = ("", PORT)
    httpd = HTTPServer(server_address, MyHandler)
    print(f"Сервер запущен! Откройте в браузере: http://localhost:{PORT}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер успешно остановлен.")


if __name__ == "__main__":
    run()
