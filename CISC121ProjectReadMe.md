# \# Quicksort for TA Grading Queue Organizer



\## Chosen problem for this project was the TA grading queue organizer.



\## To implement the solution for this problem, I decided to use a Quick Sort



\## This is an appropriate choice because you do not need to keep the list stable, as it is re-sorted each time a submission is added in order to animate the sorting of the new submission and there is no need to keep the order of two elements with the same value in the same position relative to one another when moving from the unsorted to sorted list i.e. we can assume each submission is added arbitrarily by a TA, so if two submissions have the same submission time, it doesn't matter which is input to the organizer first because it is equally valid for either one of them to be graded first. Additionally, we can assume that the TA is not grading any more than a couple hundred submissions at once at the very most, so merge sort will not outperform quicksort as it does for large arrays or linked lists



## Demo video/gif/screenshot of test



https://github.com/22hmy2/CISC-121/blob/main/Screenshot%202026-12-11%20123853.png



https://github.com/22hmy2/CISC-121/blob/main/Screenshot%202026-12-11%20123836.png



https://github.com/22hmy2/CISC-121/blob/main/Screenshot%202026-12-11%20123819.png



https://github.com/22hmy2/CISC-121/blob/main/Screenshot%202026-12-11%20123808.png



https://github.com/22hmy2/CISC-121/blob/main/Screenshot%202026-12-11%20123753.png



https://github.com/22hmy2/CISC-121/blob/main/Screenshot%202026-12-11%20123731.png



## Problem Breakdown \& Computational Thinking



**Decomposition:**



* Needs to collect submissions from user
* Needs to implement quicksort algorithm and apply to this scenario
* Needs to sort submission times from earliest to latest, meaning:
* Submission times need to be converted into some sortable object or value that will be ordered from earliest to latest
* Submission times need to be kept matched to the respective student IDs and names
* If the same submission is added twice (same ID, name, and time), this submission should not be added to the list
* The list needs to be updated at each sorting step so that it can be shown animated to user
* Since time needs to be converted into a sortable object, the format must be consistent between submissions
* Basic steps are: Converting time to datetime object which can be sorted, creating dictionary with submission times as keys and student ID and name as values, altering quicksort so that both the keys and values are sorted in the same order according the value of the dictionary values (submission times), implementing quicksort on each submission, checking that the format of the time and date are correct, then outputting the sorted list to the user



**Pattern recognition:**



* The same quicksort algorithm is implemented for each submission
* The quicksort algorithm is modified to perform the same element swaps on the keys and values at the same time by comparing the values to see which submission is later
* Yield is repeatedly used so that the output is updated at each step, allowing the sorting to be animated as it's performed
* A format list function was defined to ensure that each element on list is formatted consistently and in a user-friendly format



**Abstraction:**



* The only details that the user needs are student ID and name because submission time is only needed during sorting, meaning the user does not need to see the submission time after it's already sorted
* The user does need to see each version of the list at each step of the sorting so that it can be animated
* The user does not need to the see the format of a raw tuple list because it can be confusing and doesn't look very nice, so it should be formatted to be more user friendly



**Algorithm Design:**



* User will be shown 3 textboxes, one for student ID, one for name, and one for submission time
* User will also be shown the necessary format for date and time so that it's entered correctly, otherwise an error is shown telling user that they entered the date incorrectly
* User will need to input a value for each textbox, otherwise error will show telling user that every input needs to be given
* Algorithm will first convert the inputted submission time to a datetime object, allowing them to be sorted
* If the submission is already in the list, it doesn't need to be added again
* If the student name and ID is already in the list, only the latest submission will be counted and the other versions will be ignored.
* Otherwise, the submission time is added to a dictionary of submissions, with its key defined as a tuple of student name and student ID
* the values will be defined as one list and the keys as another, and the quick sort is then implemented
* The quick sort function splits list in two and swaps elements as it loops through the list, but it's modified so that the same element swap will be performed on each list at the same time, ensuring name, ID, and submission time are kept together
* Yield and yield from is used to update the output as each element is swapped, allowing the user to see the animated, formatted list of IDs and names produced from the sorting
* Time.sleep is added after yields to ensure there is enough delay between the execution of each line to allow the user to see the list as it sorts
* User will ultimately receive an ordered list of student IDs and names



**Flowchart:**



**https://github.com/22hmy2/CISC-121/blob/main/CISC121projectflowchart.pdf**



**Requirements:**



**https://github.com/22hmy2/CISC-121/blob/main/required.txt**



## Steps to Run



Steps for running this algorithm, assuming it is being run in a Python environment and the code is already placed inside file:



* Run cell and launch Gradio interface
* Once Gradio has launched, begin entering the first submission:

  * Add student name to box labelled for it, add ID to bo labelled for it, and add submission time for box labelled for it, formatted according to the example given below the box
  * Once all input boxes are added, press "Add submission" and watch as the sorted list is produced in the output box, labelled "Sorted list"
  * Continue to add the remaining submissions until all submissions are added, and watch as the list sorts itself





## Render Link

## Author \& AI Acknowledgment



No AI was used for this assignment, sources used are given below.



Sources:



1. GeeksforGeeks. Quick Sort. https://www.geeksforgeeks.org/dsa/quick-sort-algorithm/ (accessed 2026-12-11).
2. GeeksforGeeks. Quick Sort vs Merge Sort. https://www.geeksforgeeks.org/dsa/quick-sort-vs-merge-sort/ (accessed 2026-12-11).
3. Thevapalan, A. Python String to Datetime: Convert with Strptime() . https://www.datacamp.com/tutorial/converting-strings-datetime-objects (accessed 2026-12-11).
4. peterzurich. Formatting the elements of tuples within a given list. https://stackoverflow.com/questions/61982518/formatting-the-elements-of-tuples-within-a-given-list (accessed 2026-12-11).
5. Gradio Team. The Interface Class. https://gradio.app/guides/the-interface-class (accessed 2026-12-11).
6. GeeksforGeeks. Time.Sleep() in Python. https://www.geeksforgeeks.org/python/sleep-in-python/ (accessed 2026-12-11).
7. Robinson, S. Understanding Python’s “Yield” Keyword. https://stackabuse.com/understanding-pythons-yield-keyword/ (accessed 2026-12-11).

