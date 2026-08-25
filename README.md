# Self-Evaluating RAG Lesson Agent

An agentic AI system that generates a beginner-friendly lesson on
"Introduction to RAG", evaluates the lesson using strict quality
checks, and regenerates it when the lesson fails evaluation.

## Project Goal

The goal of this project is to build an AI learning-content system
that does not blindly trust generated content.

The workflow is:

Topic
↓
Generator
↓
Lesson
↓
Evaluator
↓
PASS / FAIL
↓
Regenerate if needed
↓
Evaluate again
↓
Final Lesson

## Features

- Beginner-friendly lesson generation
- Structured AI evaluation
- Hard PASS/FAIL quality checks
- Automatic regeneration
- Maximum retry limit
- Persistent rejection memory using SQLite
- Previous feedback provided to future generation
- Rejection logging
- Final lesson output
- Deliberate-error demonstration
- Automated tests

## Evaluation Criteria

Each lesson is evaluated on six checks:

1. Accuracy
2. Beginner friendliness
3. Example quality
4. Jargon explanation
5. Key concept coverage
6. Teaching flow

All six checks must pass for the lesson to be accepted.

## Architecture

```text
                    TOPIC
                      |
                      v
                  GENERATOR
                      |
                      v
                    LESSON
                      |
                      v
                  EVALUATOR
                      |
                 PASS / FAIL
                  /       \
               PASS       FAIL
                |           |
                v           v
               END      SAVE FEEDBACK
                            |
                            v
                       REGENERATE
                            |
                            v
                         EVALUATE