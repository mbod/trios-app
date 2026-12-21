
# Trios as a site for collaboration
## Investigating challenges for human, AI and hybrid human-AI small groups

Matthew Brook O'Donnell and Marlon Twyman

## Overview

This app is a part of a larger research project focused on communication patterns of three member groups (trios) collaborating to complete tasks. 

Trios can consist of:

1. All humans
2. All agents (LLMs)
3. Hybrid teams
   - 2 LLMs + 1 human
   - 2 humans + 1 LLM 

The app implements a web-based chatroom to facilitate communication between trio members as they work to complete tasks.

-----



* [Running the app](#running)
* [Background](#background)
* 




## Running App

* There are two components
 
  1. Chatroom app server
     - Flask app that serves the chatroom and manages websocket traffic
  2. Agent Manager
     - Manages LLM agent connections over websockets to the chatroom app
	 

### Setup 

1. Create and activate Python virtual environment
   - For example:
     ```
     python3.13 -m venv .venv
	 source .venv/bin/activate
	 pip install -r requirements.txt
	 
	 ```
	 
2. Start two server components (each in a separate terminal with venv activated)

   1. Chatroom
      ```
	  
	  python app.py
	  
	  ```
   2. Agent manager
      ```
	  
	  python agent_manager.py
	  
	  ```




-----

## Background

This research project concerns the communication patterns of small
groups with three members. The trio is the unit of analysis because
adding a third member to a dyad transforms group dynamics and
complexity with implications for human interaction with AI
systems. Most AI systems are reliant on either dyadic interactions
between a human and large language model (LLM), or an agentic loop or
harness composed of a team of AI agents with some level of human
supervision. However, neither of these reflect the dynamics of the
foundational unit of a group, the trio. Communication patterns in
trios can be unpredictable and generate multiple configurations of
group member interaction. This is due to the variety of interaction
where information may either be broadcast to the entire group or
shared through a series of one-to-one interactions; structurally, this
has implications on information sharing and knowledge state
management. These aspects can greatly affect how humans interact with
agents embedded in AI systems.



#### Presentations and publications

- [Poster Abstract](abstract.md) and [Poster](documentation/presentations/odonnell_twyman_challenges_for_AI_and_Human-AI_teams_in_Collaborative_Trios.pdf) from [NSF AI-SDM Workshop on Human-AI Complementarity for Decision Making](https://www.cmu.edu/ai-sdm/research/human-ai-workshop/index.html) (Sept 24-25, 2026 @ CMU)






