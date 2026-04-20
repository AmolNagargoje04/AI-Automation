from agents import research_agent, summary_agent, code_agent

# Research + Summary Pipeline
def research_pipeline(query):
    detailed_output = research_agent(query)
    final_output = summary_agent(detailed_output)
    return final_output


# Code + Explanation Pipeline
def code_pipeline(query):
    code_output = code_agent(query)
    explanation = summary_agent(code_output)
    return explanation


# Auto Smart Pipeline
def auto_pipeline(query):
    if "code" in query.lower():
        return code_pipeline(query)
    else:
        return research_pipeline(query)