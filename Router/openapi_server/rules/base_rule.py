class BaseRule:

    def __init__(self, **args):
        pass

    def trigger(self, body):
        pass

    def effect(self, body):
        pass

    def end(self, body):
        return True