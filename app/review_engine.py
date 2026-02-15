import logging
from app.git_handler import GitHandler
from app.context_extractor import ContextExtractor
from app.rule_engine import RuleEngine
from app.prompt_builder import PromptBuilder
from app.llm_client import LLMClient
from app.model_manager import ModelManager

class ReviewEngine:
    def __init__(self):
        self.git = GitHandler()
        self.context = ContextExtractor()
        self.rules = RuleEngine()
        self.prompt = PromptBuilder()
        self.llm = LLMClient()
        self.model = ModelManager()

    def run(self, request):
        self.model.ensure_model()

        diff = self.git.get_diff(
            request.repo_path,
            request.base_branch,
            request.compare_branch,
            request.folder
        )
                
        context = self.context.get_context(
            request.repo_path,
            request.folder
        )
                
        rules = self.rules.merge(request.custom_rules)

        prompt = self.prompt.build(
            diff,
            context,
            rules,
            {
                "description": request.pr_description,
                "requirements": request.business_requirements,
                "goal": request.ultimate_goal
            }
        )

        review = self.llm.generate(prompt)

        return {"review": review}