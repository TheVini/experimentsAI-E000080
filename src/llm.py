"""Local LLM helper (vLLM, Qwen2.5-7B-Instruct-AWQ), deterministic greedy decoding."""
import os

MODEL = "Qwen/Qwen2.5-7B-Instruct-AWQ"
SYSTEM = "You answer questions about a tool output. Reply with the requested facts only, no explanation."


def load(max_len=8192, prefix_caching=True):
    from vllm import LLM
    return LLM(model=MODEL, dtype="half", max_model_len=max_len, gpu_memory_utilization=float(os.environ.get("GPU_UTIL", "0.80")),
               enable_prefix_caching=prefix_caching, seed=0, enforce_eager=False)


def chat(llm, prompts, max_tokens=96):
    from vllm import SamplingParams
    sp = SamplingParams(temperature=0.0, max_tokens=max_tokens)
    msgs = [[{"role": "system", "content": SYSTEM}, {"role": "user", "content": p}] for p in prompts]
    return [o.outputs[0].text for o in llm.chat(msgs, sp)]


def chat_msgs(llm, msgs, max_tokens=320):
    """msgs: list of message lists (system + user), greedy decoding."""
    from vllm import SamplingParams
    sp = SamplingParams(temperature=0.0, max_tokens=max_tokens)
    return [o.outputs[0].text for o in llm.chat(msgs, sp)]
