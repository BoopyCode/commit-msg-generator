#!/usr/bin/env python3
"""
Git Commit Message Generator - Because thinking is hard.
Generates 'meaningful' commit messages that sound professional
but are actually just random corporate buzzword soup.
"""

import random
import sys

def generate_commit_message():
    """
    The secret sauce: random words + conventional commit prefix.
    This is basically how senior devs do it anyway.
    """
    
    # Conventional commit prefixes - pick one, any one!
    prefixes = ['feat', 'fix', 'docs', 'style', 'refactor', 'test', 'chore']
    
    # Action verbs that sound important but mean nothing
    verbs = ['implement', 'optimize', 'enhance', 'streamline', 'leverage', 
             'synergize', 'facilitate', 'orchestrate', 'revolutionize']
    
    # Technical-sounding nouns
    nouns = ['paradigm', 'framework', 'pipeline', 'ecosystem', 'interface',
             'architecture', 'workflow', 'infrastructure', 'stack']
    
    # Corporate buzzwords for extra credibility
    buzzwords = ['scalable', 'robust', 'agile', 'cloud-native', 'AI-driven',
                 'blockchain-enabled', 'quantum-ready', 'cyber-secure']
    
    # Randomly assemble our masterpiece
    prefix = random.choice(prefixes)
    verb = random.choice(verbs)
    noun = random.choice(nouns)
    buzzword = random.choice(buzzwords)
    
    # Sometimes add scope because why not
    scopes = ['(api)', '(ui)', '(backend)', '(frontend)', '(database)']
    scope = random.choice(scopes) if random.random() > 0.5 else ''
    
    # 50% chance to add breaking change indicator for drama
    breaking = '!' if random.random() > 0.5 else ''
    
    # The actual message - profound, isn't it?
    message = f"{prefix}{scope}{breaking}: {verb} {buzzword} {noun}"
    
    # 30% chance to add body text (empty lines for authenticity)
    if random.random() > 0.7:
        body_verbs = ['Address', 'Resolve', 'Mitigate', 'Proactively handle']
        body_nouns = ['edge cases', 'technical debt', 'legacy code', 'user feedback']
        message += f"\n\n{random.choice(body_verbs)} {random.choice(body_nouns)}."
    
    return message

def main():
    """
    Main function - because every script needs one.
    Prints commit message and copies to clipboard if possible.
    """
    msg = generate_commit_message()
    print("\nYour AI-generated, enterprise-ready commit message:\n")
    print(f"{msg}\n")
    
    # Try to copy to clipboard (optional bonus feature)
    try:
        import pyperclip
        pyperclip.copy(msg)
        print("(Also copied to clipboard because you're lazy)")
    except ImportError:
        print("(Install 'pyperclip' for auto-copy magic)")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())