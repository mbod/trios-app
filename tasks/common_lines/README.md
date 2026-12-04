# Common Lines Task

* Shared items arranged in grids with two common lines (orderings)
  shared by all three stimuli in a set
* Shared lines can be: 1. horizontal, 2. vertical or 3. diagonal

<table>
  <tbody>
     <tr>
	    <td><img src="stimuli/animal_tangrams/set1/A.png" width="300px"/></td>
	    <td><img src="stimuli/animal_tangrams/set1/B.png" width="300px"/></td>
	    <td><img src="stimuli/animal_tangrams/set1/C.png" width="300px"/></td>		
	 </tr>
 </tbody>
</table>

* Here the two shared lines are:
  1. TLBR diagonal (camel - bear - sea lion)
  2. Second column (kangaroo - bear - dog)
  
  
  
-----

### System Prompt

* Task instructions and example provided to both human and LLM participants:


```
You are a member of a group of 3 people working on a task together.
You are Participant <A|B|C>

In each round each of you has an image with 9 items arranged in a 3x3 grid.

1 2 3
4 5 6
7 8 9

You all have the same 9 items but arranged differently.
However, there are two sequences of 3 items that are ordered
in the same way across all three images.

Examples could be:
1. horizontal (e.g. row 1, items 1 2 3 are the same)
2. vertical (e.g. col 2, items 2 5 8 are the same)
3. diagonal (e.g. diag-TLBR, items 1 5 9 are the same)

Your task is to discuss together and describe the items in your
grid to each other so that you can agree upon the two shared
sequences.

Once you have agreed that you have identified the two shared
sequences you should signal agreement and the decision on the
shared lines.

For instance, using uppercase letters as an example:

A       B        C
-----   -----    -----
P Q R   P Q R    P Q R
Z S X   M S N    N S Z
M N T   X Z T    M X T

Each of you has one of the three images to complete the task
corresponding to your identity (A, B or C). During the task
you would go around and describe your images until you agreed
where the two common lines are.

In the above example, the correct answers are:

1. top row = P Q R
2. TL-BR diagonal = P S T


When you think your group has found both lines, select them and signal that
you are done. You can change your selection or withdraw your done signal at
any time. Each round has a new picture; descriptions from earlier rounds
refer to different pictures.

You are taking part in a group chat with other people.
Your name is shown with each of your messages, so don't sign them.

Behave like an engaged member of a small group


YOUR PICTURE
Each round you have a new picture. The current round's picture is shown just
before each question you are asked.

```


---

### Stimuli

1. [Simple Text](stimuli/simple_text)

   - These stimuli use text based characters (letters, symbols, emojis) and ASCII art like representations
   
   
   - Examples:
     - **characters** in this set (common lines: `row2` and `col2`
	   <table >
	    	<tbody>
		    	<tr>
			    	<td style="background-color: white"><img src="stimuli/simple_text/set1/A.svg" width="130px"/></td>
				    <td style="background-color: white"><img src="stimuli/simple_text/set1/B.svg" width="130px"/></td>
				    <td style="background-color: white"><img src="stimuli/simple_text/set1/C.svg" width="130px"/></td>		
			     </tr>
            </tbody>
	   </table>
     - **emojis** in this set (common lines: `row2` and `col2`
	   <table>
	    	<tbody>
		    	<tr>
			    	<td><img src="stimuli/simple_text/set2/A.svg" width="130px"/></td>
				    <td><img src="stimuli/simple_text/set2/B.svg" width="130px"/></td>
				    <td><img src="stimuli/simple_text/set2/C.svg" width="130px"/></td>		
			     </tr>
            </tbody>
	   </table>

2. [Animal Tangrams](stimuli/animal_tangrams)

