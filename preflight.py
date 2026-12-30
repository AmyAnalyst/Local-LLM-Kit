"""A portable preflight contract. Supply a snapshot from a local server."""

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class Snapshot:
    model: str
    ready: bool
    context: int


def check(
    probe: Callable[[], Snapshot], expected: str, prompt_tokens: int, output_tokens: int
) -> str:
    if not expected.strip() or prompt_tokens < 0 or output_tokens <= 0:
        raise ValueError("检查模型名称与输入输出长度")
    try:
        service = probe()
    except (TimeoutError, ConnectionError):
        return "无法连接服务"
    if not service.ready:
        return "等待服务就绪"
    if service.model != expected:
        return "请检查模型名称"
    remaining = service.context - prompt_tokens - output_tokens
    if remaining < 0:
        return f"输入需缩短 {-remaining} 个 token"
    return f"检查通过，剩余 {remaining} 个 token"
