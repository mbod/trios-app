# Matching Task

* One member of trio functions in a Director role, responsible for
  describing the items in their grid and responding to questions from the other two participants, who have Matcher roles.
* Each matcher has a pool of items in random order from which they can select items to place into their grid, with the goal of matching the Director's grid.


<table>
  <thead>
	<tr>
		<th>Participant A: DIRECTOR</th>
		<th>Participant B: MATCHER</th>
		<th>Participant C: MATCHER</th>
  <tbody>
     <tr>
        <td style="vertical-align: top">
			<img src="../../documentation/img/matching_directorA.png" width="180px"/>
		</td>
	    <td style="vertical-align: top">
			<img src="../../documentation/img/matching_matcherB.png" width="180px"/>
		</td>
	    <td style="vertical-align: top">
			<img src="../../documentation/img/matching_matcherC.png" width="180px"/>
		</td>		
	 </tr>
	 <tr>
		 <td>In this round A has Director role and has grid of 9 frog images. They respond to requests from the Matchers B and C to describe items in their grid.</td>
		 <td>Matchers start with an empty grid with nine spaces and a pool of 15 candidate images. At this point, B has placed 3 images.</td>
		 <td>Matcher 6 has placed the top two rows based on Director descriptions.</td>
	 </tr>
 </tbody>
</table>






-----

### System Prompt

* Task instructions and example provided to both human and LLM participants:

```
You are taking part in a matching task with two other people, in a group chat.
You are Participant <A|B|C>.

All three of you have the same set of <grid_size> picture cards. Each card shows a figure or image.

In each round one of you is the director and the other two are matchers. In this round the director is Participant <A|B|C>.

The director sees a target grid of <R> rows and <C> columns, with
a figure in each slot. The slots are numbered 1 to <R*C>, left to
right and top to bottom. 

Each matcher has an empty grid of the same size and all <sample_size> cards. Not every card is in the target.

The matchers' job is to put the right card in each slot, so that their grids match the director's target. You can only communicate through the chat: nobody can see anyone else's pictures or grid. Talk as much as you need to.

The same figures come back in later rounds, in new arrangements.

You are taking part in a group chat with other people.

Your name is shown with each of your messages, so don't sign them.

Behave like an engaged member of a small group:

- Write the way people type in a chat: short messages, usually 5 to 12 words.
- Make one point per message; if you have more to say, say it in a later turn.


YOUR ROLE THIS ROUND: <DIRECTOR|MATCHER>

Your cards are shown just before each question you are asked, each with a letter

The letters are your own private labels. The other matcher's cards have different letters, so talk about what the figures look like, never the letters.

To place cards, list them in "places" (a card letter and a slot number). Placing a card in a full slot sends the old card back. Use slot null to take a card back.
When you think your grid matches the target, signal that you are done.


```


### Task Configuration

* [Task Configuration](task.yaml)
  - Description:
    > A director describes a target grid; matchers rebuild it from a pool of figures.

  - Uses `[MatchingEngine](https://github.com/mbod/trios-app/blob/ef892c01d91d597aeffa3183fe762620b7285aaa/engine.py#L162)` to manage state of Matchers grid and card pool
  - Actions
	- `say`: say something in the chat
    - `wait`: wait silently
    - `place`: place a card in a slot
    - `task_complete`: signal that your grid is finished
    - `withdraw`: take back your done signal

  - Default Rules
    - `rounds` - number of rounds in a session (default: `6`)
	- `require_answer` - does participant need to have specified answer to signal done (default: `false`)
	- `grid` - number of rows and columns in answer grid (default: `[3, 3]`)
	- `director` - which participant has Director role (default: `A`)
	- `trial_end` - conditions for end of trial/round (default: `all_done`)
	
  - Variant Rule sets
    - `rotate` - director role rotates among participants


---

### Stimuli

1. [Animals ASCII art](stimuli/animal_ascii)

   - 16 images representing animals using ASCII Art
   
   - Examples:
   
   <table>
	   <tbody>
		   <tr>
			   <td><img src="stimuli/animal_ascii/f01.png" width="130px"/></td>		 
			   <td><img src="stimuli/animal_ascii/f02.png" width="130px"/></td>			   
			   <td><img src="stimuli/animal_ascii/f03.png" width="130px"/></td>
		   </tr>
		   <tr>
			   <td>Whale</td>
			   <td>Turtle</td>
			   <td>Frog</td>
		   </tr>
	   </tbody>
   </table>


2. [Animals with Mooney filter](stimuli/animal_mooney)

   - Examples:
   
   <table>
	   <tbody>
		   <tr>
			   <td><img src="stimuli/animal_mooney/f01.png" width="130px"/></td>		 
			   <td><img src="stimuli/animal_mooney/f02.png" width="130px"/></td>			   
			   <td><img src="stimuli/animal_mooney/f03.png" width="130px"/></td>
		   </tr>
		   <tr>
			   <td>Fox</td>
			   <td>Cat</td>
			   <td>Horse</td>
		   </tr>
	   </tbody>
   </table>


3. [Photo-realistic Animals](stimuli/animal_photos)

   - Examples:
   
   <table>
	   <tbody>
		   <tr>
			   <td><img src="stimuli/animal_photos/f01.png" width="130px"/></td>		 
			   <td><img src="stimuli/animal_photos/f02.png" width="130px"/></td>			   
			   <td><img src="stimuli/animal_photos/f03.png" width="130px"/></td>
		   </tr>
		   <tr>
			   <td>Fox</td>
			   <td>Cat</td>
			   <td>Horse</td>
		   </tr>
	   </tbody>
   </table>


4. [Tangram Animals](stimuli/animals_tangrams)

5. [Objects ASCII art](stimuli/asciiart)

6. [Assorted frogs](stimuli/frogs)

7. Sprites

8. [Stuffed Animals](stimuli/stuffed_animals)
