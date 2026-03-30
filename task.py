from crewai import Task

def reputed_source_task(agent,topic):
    return Task(
        description = (f"Find the most reputed sources for the {topic}\n"
        "for general news - BBC , CNN , NDTV , india today\n"
        "for political news - timesnow , republic the hindu\n"
        "for business news - CNBC , Bloomberg , Reuters , Wall Street Journal\n"
        "for Sports news - ESPN , BBC Sport , Sky Sports, cricbuz\n"
        "for tech news - techcrunch , verge , wired\n"
        "for entertainment news - pinkvilla , bollywood hungama, E! news\n"),
        expected_output = "List of reputed sources of that particlar topic",
        agent = agent,
    )

def data_collection_Task(agent,topic):
    return Task(
        description = (f"Find the relevant news of the {topic} given to you\n"
        "1 - Check the topic and search the web for relevant news\n"
        "2 - The news collected should be labled with the source it got collected from\n"),
        expected_output = "news - souce",
        agent = agent,
    )

def Source_validator_Task(agent):
    return Task(
        description = ("validate the news that is given to you\n"
        "1 - Check if the news is reliable\n"
        "2 - Check wether the news and source match\n"
        "3 - Remove all the data from unreliable sources\n"),
        expected_output = "Validated list of news",
        agent = agent,

    )

def Source_analyzer_Task(agent):
    return Task(
        description = ("analyze the validated news by searching the web for the precedents\n"
        "1 - extract key insights and summarize\n"),
        expected_output="Validated list of sources",
        agent=agent,
    )

def source_report_task(agent):
    return Task(
        description=(
            "Create a final structured article using the analyzed news\n"
            "make sure the report is easy to read and is very understandable\n"
        ),
        expected_output="Final report",
        agent=agent
    )