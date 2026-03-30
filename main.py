from crewai import Crew
from agent import source_analyzer,source_collector,source_validator,Article_generator,reputed_source
from task import source_report_task,Source_analyzer_Task,Source_validator_Task,data_collection_Task,reputed_source_task
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def main():
    
    # Sample code to explain
    topic = input("Enter the news you want:")

    Topic = f"find the latest news abot {topic} make sure that it is relevant and recent"
    # Create agent
    reputed_sources = reputed_source()
    analyze_agent = source_analyzer()
    collection_agent = source_collector()
    reporting_agent = Article_generator()
    validate_agent = source_validator()
    
    # Create task
    task0 = reputed_source_task(reputed_sources, Topic)
    task1 = data_collection_Task(collection_agent, Topic)
    task1.context = [task0]
    task2 = Source_validator_Task(validate_agent)
    task2.context = [task1]
    task3 = Source_analyzer_Task(analyze_agent)
    task3.context = [task2]
    task4 = source_report_task(reporting_agent)
    task4.context = [task3]
    
    # Create crew
    crew = Crew(
        agents=[reputed_sources,collection_agent,validate_agent,analyze_agent,reporting_agent],
        tasks=[task0,task1,task2,task3,task4],
        verbose=True
    )
    
    # Run the crew
    result = crew.kickoff()
    
    print("\n===== FINAL OUTPUT =====\n")
    print(result)


if __name__ == "__main__":
    main()