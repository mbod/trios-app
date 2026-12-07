"""
Condition files: specify who is in the group and how each agent behaves.

A condition file is placed in `config/conditions/<name>.yaml`.

Each participant is either `human` or an agent model and any settings that differ from the defaults are added.
"""

import re
from pathlib import Path
from typing import Any, Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field, field_validator

CONFIG_DIR = Path(__file__).resolve().parent / "config"
NAME_PATTERN = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
PROVIDERS = {"openai", "anthropic", "google_genai", "ollama"}
Range = tuple[float, float]


class AgentSettings(BaseModel):
    """
    Setting for one agent

    These are the default settings for any agent. Condition files can
    override any of these settings.
    Changing a default changes every condition that relies on it,
    including one already run. The session log always records the
    values actually used.
    """

    model_config = ConfigDict(extra="forbid")

    # model
    model: str                              # "provider:name", e.g. "openai:gpt-5-nano"
    model_settings: dict[str, Any] = {}     # passed to provider, e.g. reasoning mode
    base_url: str | None = None             # for local or OpenAI compatible models
    temperature: float | None = None

    # Timing
    think_time: Range = (1.0, 3.0)          # pause before deciding whether to speak
    cooldown_after_reply: Range = (2,8)     # quiet period after speaking
    cooldown_after_silence: Range = (6, 14) # quiet period after breaking a silence

    # Breaking silences
    silence_wait: float = 6                 # how long the initial room silence should be
    silence_check_every: Range = (4,8)
    silence_chance: float = Field(0.25, ge=0, le=1)


    # Behavior (strategies.py has details of turn taking strategies)
    turn_taking: str = "act_only"
    speak_when: list[Literal["asked", "new_info", "unsure", "want_to_act", "done"]] = \
        ["asked", "new_info", "done"]                # decide_then_act only: reasons to take a turn
    defer: bool = True                               # decide_then_act only: stay quiet if someone else is better placed
    interrupt: Literal["send_anyway", "cancel"] = "send_anyway"    # what to do if a new message comes as agent is composing one
    memory: Literal["full", "none"] = "full"

    perception: Literal["raw", "image", "self_description"] = "raw"
    
    # Messages
    max_words: int | None = None            # sent to model to restrict output
    typing_wpm: Range | None = None         # None messages appear instantly once generated

    @field_validator("model")
    @classmethod
    def check_model(cls, value: str) -> str:
        provider, sep, name = value.partition(":")
        if not sep or not name or provider not in PROVIDERS:
            raise ValueError(f"model must be 'provider:name' with provider name of {sorted(PROVIDERS)}. Provided value {value}")
        return value


    @property
    def provider(self) -> str:
        return self.model.partition(":")[0]



class Condition(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    description: str = ""
    seed: int | None = None
    participants: dict[str, Literal["human"] | AgentSettings]
    rules: dict[str, Any] = {}
    
    @property
    def agent_ids(self) -> list[str]:
        return [part for part, kind in self.participants.items() if kind != "human"]

    @property
    def human_ids(self) -> list[str]:
        return [part for part, kind in self.participants.items() if kind == "human"]

    def agent(self, participant: str) -> AgentSettings:
        settings = self.participants.get(participant)
        if not isinstance(settings, AgentSettings):
            raise ValueError(f"{participant} is not an agent in condition {self.name}")
        return settings


def describe_condition(c: Condition) -> str:
    """
    Describe a condition from a condition YAML
    """
    lines = []
    for p, s in c.participants.items():
        if s == "human":
            lines.append(f"{p}: human")
            continue
        bits = [s.model, f"perception {s.perception}", f"turn_taking {s.turn_taking}"]
        if s.max_words:
            bits.append(f"max {s.max_words} words")
        if s.typing_wpm:
            bits.append(f"typing {s.typing_wpm[0]:g}-{s.typing_wpm[1]:g} wpm")
        lines.append(f"{p}: " + ", ".join(bits))

    if c.rules:
        lines.append(f"rules {c.rules} (move these to a task variant)")

    return "\n".join(lines)
            

    
def load_condition(name: str) -> Condition:
    if not NAME_PATTERN.match(name):
        raise ValueError(f"invalid condition name '{name}'")
    path = CONFIG_DIR / "conditions" / f"{name}.yaml"
    if not path.is_file():
        raise ValueError(f"no condition file at {path}")
    with open(path) as f:
        data = yaml.safe_load(f) or {}

    return Condition(name=name, **data)

def list_conditions() -> list[str]:
    folder = CONFIG_DIR / "conditions"
    return sorted(p.stem for p in folder.glob("*.yaml") if NAME_PATTERN.match(p.stem))


class ModelsFile(BaseModel):
    model_config = ConfigDict(extra="forbid")
    provider_defaults: dict[str, dict[str, Any]] = Field(default_factory=dict)
    profiles: dict[str, dict[str, Any]] = Field(default_factory=dict)
    limits: dict[str, int] = Field(default_factory=dict)
    
class ModelRegistry:
    def __init__(self, path: Path = CONFIG_DIR / "models.yaml"):
        f = ModelsFile(**(yaml.safe_load(path.read_text()) or {}))
        self.defaults = f.provider_defaults
        self.limits = f.limits
        self.profiles = {name: self._build(spec) for name, spec in f.profiles.items()}
        
