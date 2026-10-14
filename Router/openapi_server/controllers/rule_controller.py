from openapi_server.rules.base_rule import BaseRule

class RuleController:

    def __init__(self):
        self.rules = []

    def addRule(self, rule : BaseRule):
        self.rules.append(rule)

    def run(self, body):
        # Trigger phase
        triggered_rules = []
        for rule in self.rules:
            if rule.trigger(body):
                triggered_rules.append(rule)
        # Effect phase
        for rule in triggered_rules:
            rule.effect(body)
        # End phase
        while triggered_rules != []:
            rule = triggered_rules.pop(0)
            end = rule.end(body)
            if not end:
                triggered_rules.append(rule)