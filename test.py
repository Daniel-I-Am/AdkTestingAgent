import asyncio
import vertexai
from vertexai import agent_engines

PROJECT_ID = "ysp-agentspace"
LOCATION = "europe-west1"


async def main():
    # Initialize the Vertex AI SDK
    vertexai.init(
        project=PROJECT_ID,
        location=LOCATION,
    )

    remote_app = agent_engines.get(
        resource_name='projects/ysp-agentspace/locations/europe-west1/reasoningEngines/2354415034882326528',
    )

    remote_session = await remote_app.async_create_session(user_id="u_456")
    print(remote_session)

    async for event in remote_app.async_stream_query(
        user_id="u_456",
        session_id=remote_session["id"],
        message="whats the weather in new york",
    ):
        print(event)


asyncio.run(main())
