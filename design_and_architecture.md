# Design and Architecture


| File              | Function |
| ----------------- | --- |
|  agent_manager.py | |
|  app.py           | |
|  run.py           | |
|                   | |
|  agent.py         | |
|  commands.py      | |
|  config.py        | |
|  engine.py        | |
|  event_log.py     | |
|  `[llm.py](llm.py)`           | Uses `langchain` to provide interface to various LLMs, including structured output |
|  maze.py          | |
|  `[session.py](session.py)`       | Class to manage a trio run of a task, called a **session**|
|  `[strategies.py](strategies.py)`    | Definition and implementation of agent strategies<br/><li> `act_only` - each LLM step results in decision and possible action in single query <br/><li> `decide_then_act` - two stage, 1. decision -> 2. possible action |
|  tasks.py         | |



