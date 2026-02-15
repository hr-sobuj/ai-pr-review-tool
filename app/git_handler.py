import logging
from git import Repo

class GitHandler:
    def get_diff(self, repo_path, base_branch, compare_branch, folder):
        repo = Repo(repo_path)
        return repo.git.diff(f"{base_branch}..{compare_branch}", "--", folder)