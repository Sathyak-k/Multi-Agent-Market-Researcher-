import streamlit as st
from crewai import Crew, Process
from agents import (
    reporting_analyst,
    market_research_analyst,
    financial_analyst,
    product_price_analyst
)
from tasks import (
    reporting_analysis,
    market_analysis,
    financial_analysis,
    price_comparison_task
)

st.title("Multi-Agent Market Researcher")

mode = st.radio(
    "Select Mode",
    ["Company Research", "Product Price Comparison"]
)

name = st.text_input("Enter Company/Product Name")

if st.button("Generate Analysis"):

    if not name:
        st.warning("Enter a name first")
    else:

        if mode == "Company Research":

            tasks = [
                market_analysis(market_research_analyst, name),
                financial_analysis(financial_analyst, name),
                reporting_analysis(reporting_analyst, name)
            ]

            agents = [
                market_research_analyst,
                financial_analyst,
                reporting_analyst
            ]

        else:

            tasks = [
                price_comparison_task(product_price_analyst, name)
            ]

            agents = [product_price_analyst]

        crew = Crew(
            agents=agents,
            tasks=tasks,
            process=Process.sequential,
            verbose=True
        )

        try:
            result = crew.kickoff()

            # 🔥 CRASH FIX HERE
            if isinstance(result, list):
                result = "\n".join(str(i) for i in result)
            else:
                result = str(result)

            st.success("Analysis Generated")
            st.write(result)

        except Exception as e:
            st.error(f"Error: {str(e)}")