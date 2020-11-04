#!/usr/bin/python

import sys
sys.path.insert(0, "..")

import json

from XDriver import XDriver

if __name__ == "__main__":
	XDriver.enable_internal_proxy() # XDriver dedicated proxy
	XDriver.enable_proxy(port = 8080) # Custom proxy you might want to enable
	driver = XDriver.boot(chrome = True)

	target = "http://instagram.com"
	spoofed_origin = "http://evil.com"
	driver.spoof_headers(domain_headers = [{"domain" : ".instagram.com", "headers" : {"Origin" : spoofed_origin}}])

	res = driver.get_redirection_flow(target)
	print json.dumps(res, indent = 4)

	s = raw_input("Exit..")
	driver.quit()