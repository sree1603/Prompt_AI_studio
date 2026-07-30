import crewai.llms.cache as _crewai_cache
_crewai_cache.mark_cache_breakpoint = lambda msg: msg

from dotenv import load_dotenv
from crewai import LLM

from config import MODEL, TEMPERATURE

load_dotenv()

llm = LLM(
    model=MODEL,
    temperature=TEMPERATURE,
    is_litellm=True
)