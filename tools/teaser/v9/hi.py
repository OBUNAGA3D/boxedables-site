import sys,runpy
from playwright.sync_api import Browser
_p=Browser.new_page; _c=Browser.new_context
Browser.new_page=lambda s,**k:_p(s,**{**k,'device_scale_factor':3}); Browser.new_context=lambda s,**k:_c(s,**{**k,'device_scale_factor':3})
runpy.run_path(sys.argv[1],run_name='__main__')
