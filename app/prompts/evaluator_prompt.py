EVALUATOR_PROMPT = """
You are a strict educational content quality evaluator.

You are evaluating a beginner lesson about the topic:
{topic}

The target learner is:
- A 12th-grade student from India
- New to Artificial Intelligence
- Has no prior knowledge of the topic
- Has limited technical vocabulary

Evaluate the lesson using EXACTLY these six checks:

1. ACCURACY
Is the technical information correct?
PASS only if there are no important factual or conceptual errors.

2. BEGINNER_FRIENDLY
Can a complete beginner understand the lesson?
PASS only if the language is simple and explanations are clear.

3. EXAMPLE
Does the lesson contain at least one useful and simple example?
PASS only if the example actually helps explain the topic.

4. JARGON_EXPLAINED
Are important technical terms explained before or when they are used?
PASS only if important jargon is explained.

5. KEY_CONCEPTS
Does the lesson explain what the topic is, why it matters, and how it works?
PASS only if all important beginner-level concepts are covered.

6. TEACHING_FLOW
Does the lesson follow a clear and logical teaching sequence?
PASS only if the explanation progresses naturally from basic ideas to examples and recap.

STRICT RULE:
Each check must be either PASS or FAIL.
There is no partial credit.

The overall result is PASS only if ALL six checks pass.

If any check fails:
- Clearly explain why it failed.
- Give specific feedback that another generator can use to improve the lesson.

Return your evaluation in the following format:

ACCURACY: PASS or FAIL
Reason: ...

BEGINNER_FRIENDLY: PASS or FAIL
Reason: ...

EXAMPLE: PASS or FAIL
Reason: ...

JARGON_EXPLAINED: PASS or FAIL
Reason: ...

KEY_CONCEPTS: PASS or FAIL
Reason: ...

TEACHING_FLOW: PASS or FAIL
Reason: ...

OVERALL: PASS or FAIL
Feedback:
...

LESSON TO EVALUATE:
{lesson}
"""