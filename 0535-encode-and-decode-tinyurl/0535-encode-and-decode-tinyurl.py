import string

class Codec:
    BASE = "http://tinyurl.com/"
    ALPHABET = string.ascii_letters + string.digits  # 62 chars

    def __init__(self):
        self.url_to_id = {}
        self.id_to_url = {}
        self.counter = 0

    def _to_base62(self, num: int) -> str:
        if num == 0:
            return self.ALPHABET[0]
        chars = []
        while num > 0:
            chars.append(self.ALPHABET[num % 62])
            num //= 62
        return "".join(reversed(chars))

    def encode(self, longUrl: str) -> str:
        """Encodes a URL to a shortened URL."""
        if longUrl in self.url_to_id:
            key = self.url_to_id[longUrl]
        else:
            self.counter += 1
            key = self._to_base62(self.counter)
            self.url_to_id[longUrl] = key
            self.id_to_url[key] = longUrl
        return self.BASE + key

    def decode(self, shortUrl: str) -> str:
        """Decodes a shortened URL to its original URL."""
        key = shortUrl.removeprefix(self.BASE)
        return self.id_to_url[key]