#!/usr/bin/python

import sys
sys.path.insert(0, "..")

from XDriver import XDriver
from xutils.Regexes import Regexes

if __name__ == "__main__":
	xd = XDriver.boot(chrome = True)

	login_urls = []
	signup_urls = []

	target = "amazon.com"
	''' Configure crawl
	'''
	xd.crawl_init(target, bfs = True, depth = 2, follow = [Regexes.AUTH])

	''' Crawl loop. If you don't need to know the URLs, you can simply do `while xd.crawl_next(): ...`
	'''
	while xd.crawl_next():
		login_forms, signup_forms = xd.get_account_forms()
		
		if login_forms:
			login_urls.append(url)
		if signup_forms:
			signup_urls.append(url)

		if login_urls and signup_urls: break

	print "Login urls: %s" % login_urls
	print "Signup urls: %s" % signup_urls

	xd.quit()