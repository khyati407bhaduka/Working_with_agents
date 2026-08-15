from agno.agent import Agent
from agno.models.google import Gemini
from agno.models.openai import OpenAIChat
from agno.tools.reasoning import ReasoningTools
from agno.tools.yfinance import YFinanceTools

from dotenv import load_dotenv

load_dotenv()

agent =Agent(
    model=Gemini(id="gemini-3.6-flash"),
    tools=[
        ReasoningTools(add_instructions=True),
        YFinanceTools(enable_stock_price=True,enable_analyst_recommendations=True,enable_company_info=True, enable_company_news=True),
    ],
        instructions=[
        "Use tables to display data.",
        "Only output the report, no other text.",
        "When using the analyze tool, always provide a title argument.",
        "Use the think tool before analyzing the gathered information.",
    ],
    markdown=True)

agent.print_response( input="write a report on NVDA",stream=True)