
# Tasks

### Overview

* [Overview](#overview)
* [Current Tasks](#tasks)
* [Task folder structure and files](#folders)
* [Background concepts and theory](#background)

---
### Overview


* Key goals of the Trios Project align with classic work focused on
  group dynamics and communication, such as that by Bales, on the
  nature of group roles and interactions, and McGrath, on the nature
  and range of types of tasks carried out in small groups. 
  
* In the selection and design of tasks, the project aims to include
  tasks that represent the range of tasks outlined in the [Circumplex
  Model of Group
  Tasks](https://en.wikipedia.org/wiki/Circumplex_model_of_group_tasks),
  that cover _generation_, _choice_, _negotiation_ and _execution_
  tasks. A number of the tasks are adapation from previous research,
  where possible in small group, particular trio contexts, or the
  extension of dyadic tasks for trios.

* See [background and theory](#background) section below for more details.

---

<a name="tasks" id="tasks" />

### Tasks


### 1. [Common lines](common_lines)

* Each participant has a grid of common items, but with different
  placement. There are, however, a specified number of shared lines of
  items (horizontal, vertical or diagonal) between the three
  grids. The group task is to discover and agree upon these shared
  lines.

### 2. [Spot the difference](spot_the_difference)

* Each participant has a version of a shared image/scene with a
  certain number of differences distributed across the three
  images. The group task is to discover and agree upon the specified
  number of differences.

### 3. [Matching](matching)

* Participants in the trio are assigned to one of two roles. The
  _Director_ has access to the answer for an arrangement problem
  (e.g. an arrangement of symbols, emojis or images in a 3x3
  grid). The two _Matchers_ each have an empty grid and a pool of
  candidate items. The group task is for each of the Matchers to
  complete their grids to match that of the Director.


### 4. [Maze](maze)

* The group has to complete a maze together by moving from a specified
  start to an end position. Each participant has only a partial
  representation of the maze (only some of the wall and open cells
  shown with the remaining unknown). 

### 5. [Negotiation](megotiation)

* 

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




---  
  

<a name="background" id="background" />

### Background concepts and theory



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


