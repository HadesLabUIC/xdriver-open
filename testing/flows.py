#!/usr/bin/python

import sys
sys.path.insert(0, "..")
import json

from XDriver import XDriver

if __name__ == "__main__":
	XDriver.enable_internal_proxy()
	# XDriver.enable_browser_args(virtual = True)
	driver = XDriver.boot(chrome = True)

	test_url = "reddit.com"
	
	flow = driver.get_redirection_flow(test_url)

	print json.dumps(flow, indent = 4)

	s = raw_input("Exit..")

	driver.quit()
