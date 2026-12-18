
# Tasks

### Overview

* [Background concepts and theory](#background)
* [Current Tasks](#tasks)
* [Task folder structure and files](#folders)


---

<a name="background" id="background" />

### Background concepts and theory


* Key goals of the Trios Project align with classic work focused on
  group dynamics and communication, such as that by Bales, on the
  nature of group roles and interactions, and McGrath, on the nature
  and range of types of tasks carried out in small groups. In the
  selection and design of tasks, the project aims to include tasks
  that represent the range of tasks outlined in the [Circumplex Model
  of Group
  Tasks](https://en.wikipedia.org/wiki/Circumplex_model_of_group_tasks).



The collaborative communication tasks included in the Trios Project
are informed by a history of work in group interaction and task doing,
particularly Hackman (1968) and later McGrath (1984).


McGrath (1984) proposed a typology for eight types of task, grouped into four _quadrants_:

* Quadrant 1 - Generative Tasks 
  * Type 1 - _Planning tasks_
  * Type 2 - _Creativity tasks_
* Quadrant 2 - Choice Tasks
  * Type 3 - _Problem tasks_
  * Type 4 - _Decision tasks_
* Quadrant 3 - Negotiation Tasks
  * Type 5 - _Cognitive conflict tasks_
  * Type 6 - _Mixed motive tasks_
* Quadrant 4 - Execution Tasks
  * Type 7 - _Contest tasks_
  * Type 8 - _Performance tasks_


<img src="../documentation/img/mcgrath_table5-1_tasks.png" width="400px" 
     alt="McGrath (1984) Table 5.1 Task Types"
/>




<img src="../documentation/img/mcgrath_figure5-1_circumplex.png" width="400px"
     alt="McGrath (1984 Figure 5.1 Task Circumplex"
/>



---

<a name="tasks" id="tasks" />

### Tasks


### 1. [Common lines](common_lines)

### 2. [Spot the difference](spot_the_difference)

### 3. [Matching](matching)

### 4. [Maze](maze)

### 5. [Negotiation](megotiation)

### 6. Collaborative Creation



<a name="folders" id="folders" >

### Task Folders

* Each task type has a folder in the `task` folder with:
  1. Task type specification file (`task.yaml`) that provides details
     of the **actions**, **prompts**, **stimuli type**, **answer structure**, **task engine**, **rules** and **variants**
  2. Task specific prompt templates (using `jinja2`):
     - `system.j2` (required) - overall task description and instructions seen by both human and LLM trio members.


* Default prompts, shared across all tasks (unless overwritten in specific task folder) are in the `tasks/_shared` folder:
  1. [`conduct.j2`](_shared/conduct.j2) - advice and directions for
     how agents should behave and interact as group members doing the
     task
  2. [`decide.j2`](_shared_decide.j2) - suggestions to agent given
     current conversation context (e.g. last speaker, message and any
     cues about who is typing) concern whether and when to a. speak or
     b. not speak
  3. [`silence.j2`](_shared/silence.j2) - used when there has been
     silience in the group conversation for a specified length of time
     and provides agent with suggestions on whether to break the
     silence
  4. [`turn.j2`](_shared/turn.j2) - suggestions for agent on whether
     and how to create a turn and how to structure the message
     including possible actions




  
  
