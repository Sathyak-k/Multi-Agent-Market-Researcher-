from crewai import Task

def market_analysis(agent, company):
    return Task(
        description=f"Research the market trends of {company}",
        expected_output="Market research report in text format",
        agent=agent
    )

def financial_analysis(agent, company):
    return Task(
        description=f"Analyze financial performance of {company}",
        expected_output="Financial report in text format",
        agent=agent
    )

def reporting_analysis(agent, company):
    return Task(
        description=f"Create final report for {company}",
        expected_output="Final combined report",
        agent=agent
    )

def price_comparison_task(agent, product):
    return Task(
        description=f"Compare price of {product}",
        expected_output="Price comparison report",
        agent=agent
    )