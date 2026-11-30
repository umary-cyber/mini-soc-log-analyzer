testcase1
 normal iput  192.168.1.1.10
 login success
status pass

testcase2
normal-input 192.168.1.15
login failed
status failed

testcase3
suspicious ip-input 192.168.1.15
status alert

testcase4
invallid ip
status alert

testcase5
unknown event
status alert

testcase6
incorrect log format
status alert

testcase7
empty log file
status alert
