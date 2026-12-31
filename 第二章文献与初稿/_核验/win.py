import ctypes as c
u=c.windll.user32
cb=c.WINFUNCTYPE(c.c_bool,c.c_void_p,c.c_void_p)
@cb
def enum(h,p):
 pid=c.c_ulong();u.GetWindowThreadProcessId(h,c.byref(pid))
 if pid.value!=14688:return True
 buf=c.create_unicode_buffer(400);u.GetWindowTextW(h,buf,400)
 cl=c.create_unicode_buffer(100);u.GetClassNameW(h,cl,100)
 if buf.value or cl.value in ('#32770','OpusApp'):print(h,cl.value,buf.value[:100])
 if cl.value=='#32770':u.EnumChildWindows(h,enum,0)
 return True
u.EnumWindows(enum,0)
