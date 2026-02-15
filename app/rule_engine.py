class RuleEngine:
    def default_rules(self):
        return [
            "Follow SOLID principles",
            "Avoid performance bottlenecks",
            "Ensure secure coding practices",
            "Avoid code duplication",
            "Proper error handling"
        ]

    def merge(self, custom):
        return self.default_rules() + (custom or [])