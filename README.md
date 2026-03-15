# Quiz Game

This project is the final assignment for the G1 course. (Group work)

A simple desktop quiz game built with Python and Tkinter.

Players choose a category, answer short quiz questions, and try to get the highest score before time runs out. The game includes sound effects and image feedback for correct and incorrect answers.

## Features

- 3 categories: Letter, Animal, Other
- Multiple questions per category
- Score tracking
- 10-second timer for each question
- Up to 3 attempts per question
- Correct/incorrect visual feedback with images
- Victory/failure sound effects

## Project Files

- `quiz.py` - Main game script
- `victory_sound.wav` - Sound played for correct answers
- `failure_sound.wav` - Sound played for wrong answers
- `yesyesyes.jpg` - Image shown for correct answers
- `nonono.jpg` - Image shown for wrong answers

## How to Play

1. Launch the game.
2. Choose one category.
3. Type your answer and click **Submit Answer**.
4. Answer each question before the timer reaches 0.
5. Each question allows up to 3 attempts.
6. The game ends when all questions in the selected category are finished.

## Notes

- Answers are checked case-insensitively.
- Make sure all image and sound files stay in the same folder as `quiz.py`.
- If audio does not play, check your system audio settings and that `pygame` is installed correctly.

