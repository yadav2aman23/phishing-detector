# =========================
# feature.py
# =========================

from urllib.parse import urlparse
import re


class FeatureExtraction:

    def __init__(self, url):
        self.url = url

    def having_IP_Address(self):

        match = re.match(
            r"(([01]?\d\d?|2[0-4]\d|25[0-5])\.){3}([01]?\d\d?|2[0-4]\d|25[0-5])",
            self.url
        )

        if match:
            return -1
        return 1

    def URL_Length(self):

        if len(self.url) < 54:
            return 1

        elif 54 <= len(self.url) <= 75:
            return 0

        return -1

    def Shortining_Service(self):

        match = re.search(
            'bit.ly|goo.gl|tinyurl|ow.ly|t.co',
            self.url
        )

        if match:
            return -1

        return 1

    def having_At_Symbol(self):

        if '@' in self.url:
            return -1

        return 1

    def double_slash_redirecting(self):

        pos = self.url.rfind('//')

        if pos > 6:
            return -1

        return 1

    def Prefix_Suffix(self):

        if '-' in urlparse(self.url).netloc:
            return -1

        return 1

    def having_Sub_Domain(self):

        dots = urlparse(self.url).netloc.count('.')

        if dots == 1:
            return 1

        elif dots == 2:
            return 0

        return -1

    def SSLfinal_State(self):

        if self.url.startswith("https"):
            return 1

        return -1

    def Domain_registeration_length(self):

        return 1

    def Favicon(self):

        return 1

    def getFeaturesList(self):

        return [

            self.having_IP_Address(),
            self.URL_Length(),
            self.Shortining_Service(),
            self.having_At_Symbol(),
            self.double_slash_redirecting(),
            self.Prefix_Suffix(),
            self.having_Sub_Domain(),
            self.SSLfinal_State(),
            self.Domain_registeration_length(),
            self.Favicon()

        ]