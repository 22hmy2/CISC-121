# -*- coding: utf-8 -*-

import time
import os
import gradio as gr
from datetime import datetime

# Define format list function to improve formatting of output

def format_list(input):
  # Use enumerate to go through each index and value in list
  # Output: 1. Name    ID: Student ID
  return "\n".join(
      f"{i}. {Name} (ID: {ID})" for i, (ID, Name) in enumerate(input, start=1))
  # Define function with input submission time
def convert(submission_time):
  format = '%b %d %Y %I %M%p'
  # Define format of date time object to convert
  submission_time_ = datetime.strptime(submission_time, format)
  # Convert input to datetime object using specified format
  # Output: Datetime object
  return submission_time_
# Define function swap with input of array and elements i and j
def swap(arr, i, j):
  # Swap positions of i and j in array
  arr[i], arr[j] = arr[j], arr[i]
# Define function with input of keys and values of dictionary and the lowest and highest element index
def partition(keys, values, low, high):
  # Define pivot as last element in array
  pivot = keys[high]
  # Define i as first element
  i = low - 1
  # Loop through each following element
  for j in range(low, high):
    # Check if element j is less than element i
    if keys[j] < pivot:
      # If yes, add 1 to i and swap elements i and j
      i+=1
      swap(keys, i, j)
      # Perform same swap on same elements for keys
      swap(values, i, j)
      # Output: next swap in list
      yield format_list(values)
      time.sleep(0.5)
  # Move element into final position
  swap (keys, i+1, high)
  swap(values, i+1, high)
  yield format_list(values)
  # Output: List after swaps
  time.sleep(0.5)
  # Output: final position of element
  return i + 1
def quicksort(keys, values, low, high):

  # Check if list has more than one element

  if low < high:

    # If yes, move pivot to returned value from partitioned list

    pi = yield from partition(keys, values, low, high)
    # Repeat on first half and second half of list separately
    yield from quicksort(keys, values, low, pi - 1)
    yield from quicksort(keys, values, pi + 1, high)
# Define dictionary of submissions
submissions = {}
# Define function submission organizer with inputs ID, name, and submissiontime
def submissionorganizer(studentid, studentname, submissiontime):
  # Try to convert submission time to date time
  try:
    submission_time = convert(submissiontime)
    # If it doesn't work, tell user to check formatting and try again
  except:
    raise gr.Error("Time formatted incorrectly, please try again")

  # Check if student id and student name are entered

  if not studentid or not studentname:
    # If not, display error and tell user to enter all inputs
    raise gr.Error("Please enter inputs for all boxes")
  # Check if student is already in submissions
  if (studentid, studentname) not in submissions:
    # If not, add them as key with value submission time
    submissions[studentid, studentname] = submission_time
    # If yes, check if new submission is later than old one
  elif submissions[studentid, studentname] < submission_time:
    # If yes, change time to new one
    submissions[studentid, studentname] = submission_time

  # Create list of submission times

  times = list(submissions.values())
  # Create list of student info

  info = list(submissions.keys())
  # Output: Sorted list of student info
  yield format_list(info)
  time.sleep(0.5)

  # Output: Lists after each swap during sorting

  yield from quicksort(times, info, 0, len(times)-1)
  yield format_list(info)


sorter = gr.Interface(fn=submissionorganizer, inputs = [gr.Textbox(label="Student ID"), gr.Textbox(label="Student Name"), gr.Textbox(label="Submission Time", info="Format ex. Dec 08 2026 10 09AM")],
                      outputs=[gr.Textbox(label="Sorted list")], api_name="sort",
                      title="Student Submission Sorter", submit_btn="Add Submission")

sorter.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
