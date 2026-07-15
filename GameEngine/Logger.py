

class Logger:

    loggerName = None
    logLevel = None
    def __init__(self, loggerName, logLevel = "OFF"):
        self.loggerName = loggerName
        self.logLevel = logLevel


    def info(self, message):
        if not self.logLevel == "OFF":
            print("%s[info] - %s" % (self.loggerName, message))

    def debug(self, message):
        if not self.logLevel == "OFF":
            print("%s[debug] - %s" % (self.loggerName, message))
