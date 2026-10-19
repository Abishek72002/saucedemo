import configparser
import os

config = configparser.RawConfigParser()
config.read(os.path.join(os.path.dirname(os.path.dirname(__file__)), "configuration", "config.ini"))


class ReadProperties:

    @staticmethod
    def get_url():
        baseurl = config.get('settings','base_url')
        return baseurl

    @staticmethod
    def get_browser():
        browser = config.get('settings', 'browser')
        return browser