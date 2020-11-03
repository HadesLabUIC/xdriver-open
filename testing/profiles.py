#!/usr/bin/python

import sys
sys.path.insert(0, "..")

from XDriver import XDriver

if __name__ == "__main__":

	XDriver.enable_browser_args(profile = "mytmpprofile", disable_notifications = False)
	driver = XDriver.boot(firefox = True)

	driver.get("https://facebook.com")

	s = raw_input("Exit..")
	driver.quit(delete_profile = False)