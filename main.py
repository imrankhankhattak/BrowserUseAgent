from browser_use import Agent, Browser, ChatGoogle
from dotenv import load_dotenv
import asyncio
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

async def main():

    browser = Browser.from_system_chrome()
    task = "Find the weather in Islamabad and summarize it in one sentence."
    llm = ChatGoogle(
        model="gemini-2.5-flash"
    )

    agent = Agent(task=task, llm=llm, browser=browser)
    await agent.run()

if __name__ == "__main__":
    asyncio.run(main())