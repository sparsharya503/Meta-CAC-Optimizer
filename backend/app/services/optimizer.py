class Optimizer:
    def decide_budget(self, metrics):
        # Very simple rule-based logic for MVP
        if metrics["cpa"] < metrics["target_cpa"]:
            return metrics["current_budget"] * 1.2
        else:
            return metrics["current_budget"] * 0.8