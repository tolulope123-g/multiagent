from src.agent.agent import build_search_agent, build_reader_agent, writer_chain, critic_chain

def run_research_pipeline(topic: str)-> str:

    state={}

    #search agent working
    print("\n"+" ="*50)
    print("step 1 - search agent is working ...")
    print("="*50)

    search_agent =build_search_agent()
    search_results = search_agent.invoke({
        "messages":[("user", f"Search for recent and reliable information on the topic: {topic}")]
    })

    state["search_results"] = search_results['messages'][-1].content[:800]

    print("\n search result ", state['search_results'])

    #reader agent
    print("\n"+" ="*50)
    print("step 2 - reader agent is working ...")
    print("="*50)

    reader_agent =  build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
        )]
    })


    state["scraped_content"] = reader_result['messages'][-1].content
    print("\n scraped conntent: \n", state['scraped_content'])



    #writer chain

    print("\n"+" ="*50)
    print("step 3 - writer agent is working ...")   
    print("="*50)

    research_combined = (
        f"SEARCH RESULTS : \n{state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"

    )

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\n Final report\n ", state['report'])


    #critic report 

    print("\n"+" ="*50)
    print("step 4 - critic is reviewing the report ")
    print("="*50)


    state["feedback"] = critic_chain.invoke({
        "report": state['report'] 
    })


    print("\n critic report \n", state['feedback'])


    return state 