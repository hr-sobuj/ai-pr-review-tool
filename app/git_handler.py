import logging
import os
from git import Repo, exc, GitCommandError

class GitHandler:
    def get_diff(self, repo_path, base_branch, compare_branch, folder):
        if not repo_path or not os.path.exists(repo_path):
            logging.error("Repository path does not exist: %s", repo_path)
            raise FileNotFoundError(
                f"Repository path does not exist inside the container: {repo_path}. "
                "Please mount the repository into the container or provide the correct path."
            )

        try:
            repo = Repo(repo_path)
        except exc.NoSuchPathError:
            logging.exception("No such path for git.Repo: %s", repo_path)
            raise FileNotFoundError(
                f"No git repository found at: {repo_path}. Ensure the path points to a valid git repo."
            )

        # Resolve branches: prefer local heads, otherwise try fetching and use origin/<branch> if available.
        resolved = {}
        for branch in (base_branch, compare_branch):
            if not branch:
                resolved[branch] = branch
                continue

            # Helper to check a ref exists
            def ref_exists(ref_name: str) -> bool:
                try:
                    repo.git.rev_parse('--verify', ref_name)
                    return True
                except GitCommandError:
                    return False

            if ref_exists(f'refs/heads/{branch}'):
                resolved[branch] = branch
                continue

            # Try fetching from remotes to see if branch exists remotely
            logging.info("Local branch %s not found, attempting to fetch remotes...", branch)
            try:
                try:
                    repo.remotes.origin.fetch()
                except Exception:
                    repo.git.fetch('--all')
            except Exception as fetch_exc:
                logging.warning("Fetch attempt failed: %s", fetch_exc)

            # Re-check local head
            if ref_exists(f'refs/heads/{branch}'):
                resolved[branch] = branch
                continue

            # Check remote-tracking branch
            if ref_exists(f'refs/remotes/origin/{branch}'):
                resolved[branch] = f'origin/{branch}'
                continue

            logging.error("Branch not found after fetch: %s", branch)
            raise ValueError(
                f"Branch '{branch}' not found in repository at {repo_path}. "
                "Make sure the branch exists locally (git fetch && git checkout <branch>) "
                "or provide the correct branch name (or full ref like origin/<branch>)."
            )

        # Use resolved branch names (may be origin/<branch>) for the diff
        left = resolved.get(base_branch, base_branch)
        right = resolved.get(compare_branch, compare_branch)

        try:
            return repo.git.diff(f"{left}..{right}", "--", folder)
        except GitCommandError as e:
            logging.exception("git diff failed: %s", e)
            raise ValueError(f"git diff failed: {e.stderr or str(e)}")