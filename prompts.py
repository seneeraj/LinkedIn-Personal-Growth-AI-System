def positioning_prompt(resume_text, linkedin_url):
    return f"""
    Analyze this profile:

    Resume:
    {resume_text}

    LinkedIn: {linkedin_url}

    Identify:
    - Niche
    - Target audience
    - Unique positioning
    - Monetization angle
    """

def content_ideas_prompt(niche, audience):
    return f"""
    Act as a LinkedIn growth strategist.

    Niche: {niche}
    Audience: {audience}

    Generate:
    - 7 saturated content patterns
    - 10 viral post ideas that break them
    """

def hooks_prompt(idea):
    return f"""
    Generate 15 hooks for this idea:

    {idea}

    Categories:
    - Curiosity
    - Contrarian
    - Emotional
    - Specific
    - Authority

    Rank top 5.
    """

def post_prompt(idea, audience):
    return f"""
    Create LinkedIn post:

    Idea: {idea}
    Audience: {audience}

    Include:
    - Hook
    - Body
    - CTA
    """

def optimize_prompt(post):
    return f"""
    Rewrite this post to maximize:
    - Read time
    - Engagement
    - Saves

    Post:
    {post}
    """

def branding_prompt(post):
    return f"""
    Rewrite in 3 tones:
    - Direct
    - Insightful
    - Premium

    Post:
    {post}
    """