#!/usr/bin/python

import sys
sys.path.insert(0, "..")

from XDriver import XDriver

if __name__ == "__main__":
	driver = XDriver.boot(chrome = True)

	driver.get("https://facebook.com")

	driver.reboot()

	driver.get("https://facebook.com")

	s = raw_input("Exit..")
	driver.quit()