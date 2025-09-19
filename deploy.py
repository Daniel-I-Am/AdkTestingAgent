import asyncio
import vertexai
from vertexai import agent_engines

from agent import root_agent

PROJECT_ID = "ysp-agentspace"
LOCATION = "europe-west1"
STAGING_BUCKET = "gs://ysp-agentspace-agent-engine-deployments"


async def main():
    # Initialize the Vertex AI SDK
    vertexai.init(
        project=PROJECT_ID,
        location=LOCATION,
        staging_bucket=STAGING_BUCKET,
    )

    # Wrap the agent in an AdkApp object
    app = agent_engines.AdkApp(
        agent=root_agent,
        enable_tracing=True,
    )

    remote_app = agent_engines.update(
        resource_name='projects/ysp-agentspace/locations/europe-west1/reasoningEngines/2354415034882326528',
        agent_engine=app,
        requirements=[
            "google-cloud-aiplatform[adk,agent_engines]"   
            "google-adk",
            "python-dotenv",
            "cloudpickle",
            "pydantic",
            "google-auth",
            "tqdm",
            "requests",
        ]
    )

    #remote_app = agent_engines.create(
    #    agent_engine=app,
    #    requirements=[
    #        "google-cloud-aiplatform[adk,agent_engines]"   
    #    ]
    #)

    print(f"Deployment finished!")
    print(f"Resource Name: {remote_app.resource_name}")


asyncio.run(main())

