import os
import urllib.request
import urllib.error

INPUT_FILE = "input.txt"
GITHUB_PREFIX = "https://github.com/"
TIMEOUT = 15

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def read_urls():
    with open(INPUT_FILE) as file:
        return [line.strip() for line in file if line.strip()]

def check_url(opener, url):
    request = urllib.request.Request(url, method="HEAD")
    try:
        opener.open(request, timeout=TIMEOUT)
        return None
    except urllib.error.HTTPError as error:
        if error.code in (301, 302, 307, 308):
            return "renamed: " + url + " -> " + str(error.headers.get("Location"))
        if error.code == 404:
            return "missing: " + url
        return "http " + str(error.code) + ": " + url
    except urllib.error.URLError as error:
        return "failed: " + url + " (" + str(error.reason) + ")"

def main():
    if not os.path.isfile(INPUT_FILE):
        print("Place GitHub links in " + INPUT_FILE + ", each on its own line.")
        return
    opener = urllib.request.build_opener(NoRedirect)
    for url in read_urls():
        if not url.startswith(GITHUB_PREFIX):
            print("invalid: " + url + " (must start with " + GITHUB_PREFIX + ")")
            continue
        result = check_url(opener, url)
        if result:
            print(result)

if __name__ == "__main__":
    main()
