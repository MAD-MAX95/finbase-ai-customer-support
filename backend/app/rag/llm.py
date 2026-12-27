import logging
import time

from google import genai
from google.genai import types

from app.core.config import GEMINI_API_KEY, GEMINI_MODEL


logger = logging.getLogger(__name__)


class GeminiLLM:

    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        self.model = GEMINI_MODEL

    def generate_response(self, prompt):

        max_attempts = 3

        for attempt in range(max_attempts):

            try:
                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.2,
                        max_output_tokens=1024
                    )
                )

                if not response.text:
                    raise RuntimeError(
                        "Gemini returned an empty response"
                    )

                return response.text.strip()

            except Exception as error:

                error_message = str(error).lower()

                retryable = any(
                    term in error_message
                    for term in [
                        "503",
                        "429",
                        "unavailable",
                        "high demand",
                        "resource_exhausted",
                        "500",
                        "502",
                        "504"
                    ]
                )

                if not retryable or attempt == max_attempts - 1:
                    logger.exception("Gemini API request failed")
                    raise

                wait_time = attempt + 1

                logger.warning(
                    "Gemini temporarily unavailable. "
                    "Retrying in %s seconds...",
                    wait_time
                )

                time.sleep(wait_time)