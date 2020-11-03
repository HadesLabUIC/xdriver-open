#!/usr/bin/python

import sys
sys.path.insert(0, "..")

import json

from XDriver import XDriver

if __name__ == "__main__":	
	XDriver.enable_security_checks()
	# XDriver.enable_browser_args(virtual = True)
	driver = XDriver.boot(firefox = True)

	target = "http://instagram.com"

	ret = driver.evaluate_policies(target, cors = True)
	
	print json.dumps(ret, indent = 4)

	s = raw_input("Exit..")

	driver.quit()
