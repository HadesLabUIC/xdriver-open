#!/usr/bin/python

import sys
sys.path.insert(0, "..")

from XDriver import XDriver

if __name__ == "__main__":
	XDriver.enable_browser_args(profile = "mytmpprofile")
	xd = XDriver.boot(chrome = True)

	xd.get("https://facebook.com")

	s = raw_input("Exit..")
	xd.quit(delete_profile = False) # Maintain the profile