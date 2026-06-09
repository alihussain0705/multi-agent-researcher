from agents import build_search_agent,build_reader_agent,writer_chain,critic_chain

def run_research_pipeline(topic:str)-> dict:

    state = {}

    print("\n" + "="*50)
    print("Search agent running ...")
    print("\n" + "="*50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages":[("user",f"Find recent and relable information about {topic}")]
    })
    state["search_result"] = search_result["messages"][-1].content

    print("\n Search result ",state['search_result'])

    print("\n" + "="*50)
    print("Reader agent is scraping ...")
    print("\n" + "="*50)

    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages":[("user",
                     f"Based on the following search results about '{topic}',"
                     f"pick the most relevent URL and scrape it for deeper content.\n\n"
                     f"Search results:\n{state['search_result'][:800]}")]
    })
    state['scraped_content'] = reader_result["messages"][-1].content
    print("\nScraped content", state['scraped_content'])

    print("\n" + "="*50)
    print("Writer is drafting the report ...")
    print("\n" + "="*50)

    research_combined = (
        f"SEARCH RESULTS: {state['search_result']}\n\n"
        f"SCRAPED RESULTS: {state['scraped_content']}"
    )

    state['report'] = writer_chain.invoke({
        "topic":topic,
        "research":research_combined
    })

    print("\nFinal Report ",state['report'])

    print("\n" + "="*50)
    print("Critic is reviewing the report ...")
    print("\n" + "="*50)

    state['feedback'] = critic_chain.invoke({
        "report":state['report']
    })

    print("\nCritic report\n",state['feedback'])

    return state

if __name__ == "__main__":
    topic = input("\n Enter a research topic: ")
    run_research_pipeline(topic)