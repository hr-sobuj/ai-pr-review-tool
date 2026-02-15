import os

class ContextExtractor:
    def get_context(self, repo_path, folder):
        collected = []
        base = os.path.join(repo_path, folder)
        print(f"Extracting context from {base}...")
        for root, _, files in os.walk(base):
            for f in files:
                if f.endswith(".py"):
                    with open(os.path.join(root, f)) as file:
                        collected.append(file.read())
        return "\n".join(collected)[:12000]