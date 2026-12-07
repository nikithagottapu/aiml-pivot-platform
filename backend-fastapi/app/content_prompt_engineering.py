"""Content for the Prompt Engineering & LLM APIs track.

Sits between the Deep Learning and Generative AI tracks: it covers the
fundamentals of actually talking to a large language model, which the
Generative AI track (embeddings, RAG, LangChain, LangGraph) assumes as a
starting point. Hands-on in style like Python Frameworks and Generative AI,
but with no live Pyodide practice, since every topic here needs a real LLM
API call over the network with an API key, which a browser sandbox can't
provide.
"""

PROMPT_ENGINEERING_TOPICS_DATA = [
    {
        "order": 1,
        "title": "How LLMs Generate Text",
        "theory_text": (
            "A large language model generates text one token at a time, each "
            "time predicting the single most likely next token given everything "
            "that came before it, and repeating that process until the response "
            "is complete."
        ),
        "explanation_text": (
            "The transformer architecture covered in the Deep Learning track "
            "produces, for any given sequence of text, a probability distribution "
            "over every possible next token, essentially a ranked guess at what "
            "word or word-fragment is likely to come next. Generating a full "
            "response is just this single-token prediction repeated over and "
            "over: pick a next token, append it to the sequence, and predict the "
            "token after that, continuing until a stopping condition is reached, "
            "like a special end-of-response token or a configured length limit.\n\n"
            "This matters for prompting because of what it implies: a language "
            "model has no separate \"planning\" step where it decides the whole "
            "answer in advance, it only ever predicts the next most plausible "
            "token given what's been written so far, including its own output so "
            "far in that same response. A prompt is, in effect, the text that "
            "sets up what a plausible continuation should look like, which is why "
            "small changes in how a prompt is worded can noticeably change the "
            "response, it changes what the model considers the most statistically "
            "plausible continuation.\n\n"
            "This also explains why a model can sometimes confidently generate "
            "incorrect information: at each step, it is producing the most likely "
            "next token based on patterns learned during training, not consulting "
            "a database of verified facts, which is exactly the gap the RAG "
            "pipeline covered in the Generative AI track exists to close, by "
            "putting the actual facts directly into the prompt rather than "
            "relying on the model to recall them correctly.\n\n"
            "Every topic in this track is really about one thing: shaping the "
            "text that comes before the model's turn to generate, so that the "
            "most plausible continuation, token by token, is the kind of response "
            "actually wanted."
        ),
        "example_code": (
            "# Conceptually, generation works like this (simplified):\n"
            "sequence = \"The capital of France is\"\n"
            "while not finished:\n"
            "    next_token_probs = model.predict_next_token(sequence)\n"
            "    next_token = pick_most_likely(next_token_probs)\n"
            "    sequence += next_token\n"
            "    finished = next_token == END_OF_RESPONSE\n\n"
            "# In practice, this entire loop is hidden behind one API call:\n"
            "from openai import OpenAI\n\n"
            "client = OpenAI()\n"
            "response = client.chat.completions.create(\n"
            "    model=\"gpt-4o-mini\",\n"
            "    messages=[{\"role\": \"user\", \"content\": \"The capital of France is\"}],\n"
            ")\n"
            "print(response.choices[0].message.content)"
        ),
        "quiz": [
            {
                "question": "How does a language model generate a response?",
                "options": [
                    "It plans the entire response at once before writing anything",
                    "It predicts one token at a time, each time based on everything written so far, and repeats this until the response is complete",
                    "It looks up the exact answer in a fixed database",
                    "It generates random text with no relationship to the prompt",
                ],
                "correct_index": 1,
                "explanation": "A language model generates text one token at a time, predicting the most plausible next token based on the sequence so far, including its own previously generated tokens.",
            },
            {
                "question": "Why can a language model confidently generate incorrect information?",
                "options": [
                    "It deliberately tries to mislead the user",
                    "It predicts the most statistically plausible next token based on training patterns, not by checking a database of verified facts",
                    "It always refuses to answer when it doesn't know something",
                    "It copies answers directly from a search engine",
                ],
                "correct_index": 1,
                "explanation": "Since generation is based on predicting plausible next tokens rather than verifying facts, a model can produce confident, fluent, but incorrect text, which is part of why RAG grounds responses in retrieved real content.",
            },
        ],
    },
    {
        "order": 2,
        "title": "Anatomy of a Prompt: System, User, and Assistant Roles",
        "theory_text": (
            "A conversation with a language model's API is structured as a list "
            "of messages, each labeled with a role, system, user, or assistant, "
            "that tells the model who is speaking and how much weight to give "
            "that part of the conversation."
        ),
        "explanation_text": (
            "Rather than sending a single block of text, nearly every modern LLM "
            "API expects a list of messages, each one a dictionary with a "
            "\"role\" and \"content\". This structure exists because a "
            "conversation naturally has different kinds of speakers, and keeping "
            "them distinct lets the model behave appropriately differently for "
            "each one.\n\n"
            "The system role sets the overall behavior and context for the "
            "entire conversation, things like \"You are a helpful customer "
            "support agent for a software company\" or \"Only answer questions "
            "about cooking.\" It's typically the first message and isn't "
            "something the end user ever sees or writes themselves, it's set by "
            "whoever is building the application.\n\n"
            "The user role represents whoever is actually asking a question or "
            "giving an instruction in that turn, the equivalent of what a person "
            "types into a chat interface. The assistant role represents the "
            "model's own previous responses, and including earlier assistant "
            "messages in the list, alongside the user messages that followed "
            "them, is what gives the model memory of the conversation so far, "
            "since the API itself has no built-in memory between calls, every "
            "call is only aware of exactly the messages included in that "
            "request.\n\n"
            "This means maintaining a multi-turn conversation is the "
            "responsibility of the application calling the API: keeping a "
            "growing list of past user and assistant messages and sending the "
            "whole list back with each new request, so the model has the full "
            "context of everything said so far, not just the latest message."
        ),
        "example_code": (
            "from openai import OpenAI\n\n"
            "client = OpenAI()\n\n"
            "messages = [\n"
            "    {\"role\": \"system\", \"content\": \"You are a concise assistant that answers in one sentence.\"},\n"
            "    {\"role\": \"user\", \"content\": \"What is the capital of France?\"},\n"
            "]\n\n"
            "response = client.chat.completions.create(model=\"gpt-4o-mini\", messages=messages)\n"
            "reply = response.choices[0].message.content\n"
            "print(reply)\n\n"
            "# To continue the conversation, the model's own reply is appended as an\n"
            "# assistant message, and the full history is sent again next time:\n"
            "messages.append({\"role\": \"assistant\", \"content\": reply})\n"
            "messages.append({\"role\": \"user\", \"content\": \"What language is spoken there?\"})\n"
            "response = client.chat.completions.create(model=\"gpt-4o-mini\", messages=messages)"
        ),
        "quiz": [
            {
                "question": "What is the purpose of the system role in a list of messages?",
                "options": [
                    "It represents what the end user typed",
                    "It sets the overall behavior and context for the whole conversation, typically set by the application rather than the end user",
                    "It stores the model's previous replies only",
                    "It is required to be the last message in the list",
                ],
                "correct_index": 1,
                "explanation": "The system role establishes the model's overall behavior and context for the conversation, and is set by whoever builds the application rather than by the end user.",
            },
            {
                "question": "Why does an application need to resend the full list of previous messages on every API call to maintain a conversation?",
                "options": [
                    "The API automatically remembers all previous calls on its own",
                    "The API has no built-in memory between calls, so each request is only aware of exactly the messages included in it",
                    "Resending messages is not actually necessary for a multi-turn conversation",
                    "Only the system message needs to be resent, never the user or assistant messages",
                ],
                "correct_index": 1,
                "explanation": "Each API call is stateless and only aware of the messages sent in that specific request, so maintaining a multi-turn conversation requires the application to keep track of and resend the growing history of user and assistant messages.",
            },
        ],
    },
    {
        "order": 3,
        "title": "Sampling Parameters: Temperature, Top-p, and Max Tokens",
        "theory_text": (
            "Sampling parameters like temperature, top-p, and max tokens control "
            "how a language model chooses its next token and how long its "
            "response can be, letting the same prompt produce more focused or "
            "more varied output."
        ),
        "explanation_text": (
            "At each generation step, the model doesn't just pick a single "
            "\"correct\" next token, it produces a probability distribution over "
            "many possible next tokens, some far more likely than others. "
            "Temperature controls how that distribution is sampled from: a low "
            "temperature, close to 0, makes the model almost always pick the "
            "single most likely token, producing focused, consistent, somewhat "
            "predictable output, while a higher temperature flattens the "
            "distribution, making less likely tokens more likely to be chosen, "
            "producing more varied and creative, but also less predictable, "
            "output.\n\n"
            "Top-p, also called nucleus sampling, works alongside temperature by "
            "restricting the choice to only the smallest set of tokens whose "
            "combined probability reaches a threshold p, like 0.9, before "
            "sampling from that restricted set. Setting top-p to 0.9 means the "
            "model only ever considers the most likely tokens that together "
            "account for 90% of the probability mass, cutting off the long tail "
            "of highly improbable tokens entirely, rather than just making them "
            "less likely the way temperature does.\n\n"
            "Max tokens simply caps how many tokens the model's response is "
            "allowed to contain, which matters both for controlling cost, since "
            "providers typically charge per token, and for preventing a response "
            "from running on indefinitely or being cut off awkwardly mid-thought "
            "if the limit is set too low.\n\n"
            "Choosing these settings depends entirely on the task: a factual "
            "question-answering system or a code generator typically wants a low "
            "temperature for consistent, reliable output, while a creative "
            "writing assistant or a brainstorming tool benefits from a higher "
            "temperature that introduces more variety and unexpected phrasing."
        ),
        "example_code": (
            "from openai import OpenAI\n\n"
            "client = OpenAI()\n\n"
            "# Low temperature: consistent, focused output, good for factual tasks\n"
            "response = client.chat.completions.create(\n"
            "    model=\"gpt-4o-mini\",\n"
            "    messages=[{\"role\": \"user\", \"content\": \"What is 15 times 7?\"}],\n"
            "    temperature=0.0,\n"
            "    max_tokens=20,\n"
            ")\n\n"
            "# Higher temperature: more varied, creative output\n"
            "response = client.chat.completions.create(\n"
            "    model=\"gpt-4o-mini\",\n"
            "    messages=[{\"role\": \"user\", \"content\": \"Write a creative tagline for a coffee shop.\"}],\n"
            "    temperature=1.2,\n"
            "    top_p=0.9,\n"
            "    max_tokens=30,\n"
            ")"
        ),
        "quiz": [
            {
                "question": "What does a lower temperature value do to a model's output?",
                "options": [
                    "It makes the model refuse to answer",
                    "It makes the model more likely to pick the single most probable next token, producing more focused, consistent output",
                    "It increases the maximum response length",
                    "It has no effect on generation at all",
                ],
                "correct_index": 1,
                "explanation": "A lower temperature sharpens the probability distribution toward the most likely tokens, producing more focused and consistent, though less varied, output.",
            },
            {
                "question": "What does the max_tokens parameter control?",
                "options": [
                    "How creative or random the response sounds",
                    "The maximum number of tokens the model's response is allowed to contain",
                    "Which role, system, user, or assistant, is used",
                    "Whether the model can access the internet",
                ],
                "correct_index": 1,
                "explanation": "max_tokens caps how long a response can be, which affects both cost, since providers typically charge per token, and whether a response might get cut off before finishing.",
            },
        ],
    },
    {
        "order": 4,
        "title": "Zero-Shot and Few-Shot Prompting",
        "theory_text": (
            "Zero-shot prompting asks a model to perform a task directly with no "
            "examples, while few-shot prompting includes a small number of "
            "example input-output pairs directly in the prompt to show the model "
            "exactly the pattern it should follow."
        ),
        "explanation_text": (
            "A zero-shot prompt simply describes a task and asks for it to be "
            "done, relying entirely on the model's existing training to "
            "understand both the instruction and the expected format of the "
            "answer. This works well for tasks a model has seen countless "
            "similar examples of during training, like summarizing a paragraph "
            "or answering a general knowledge question, but it can struggle with "
            "tasks that have a specific or unusual expected format, since the "
            "model has to guess exactly what output shape is wanted.\n\n"
            "Few-shot prompting addresses this by including a handful of "
            "examples directly in the prompt before the actual question, each "
            "example showing an input and the exact kind of output expected for "
            "it. Seeing even two or three of these examples is often enough for "
            "the model to pick up on the precise pattern, like a specific output "
            "format, tone, or level of detail, and apply that same pattern to "
            "the new input, without that pattern ever needing to be explained in "
            "words.\n\n"
            "This matters most for tasks where the desired output format is "
            "particular or the task is unusual: classifying support tickets into "
            "a company's own specific categories, extracting data into a "
            "specific structure, or matching a very particular writing style are "
            "all cases where showing a few examples tends to produce much more "
            "reliable results than describing the task in words alone.\n\n"
            "There's a practical trade-off to be aware of: each example added to "
            "a few-shot prompt takes up tokens, increasing both the cost of the "
            "request and the length of the prompt the model has to process, so "
            "the number of examples included is usually kept to the smallest "
            "number that reliably produces the desired pattern."
        ),
        "example_code": (
            "from openai import OpenAI\n\n"
            "client = OpenAI()\n\n"
            "# Zero-shot: no examples given\n"
            "zero_shot_prompt = \"Classify the sentiment of this review as positive or negative: 'The battery life is disappointing.'\"\n\n"
            "# Few-shot: a handful of examples establish the exact pattern\n"
            "few_shot_prompt = \"\"\"Classify the sentiment as positive or negative.\n\n"
            "Review: \"This exceeded my expectations!\"\n"
            "Sentiment: positive\n\n"
            "Review: \"Broke after two days of use.\"\n"
            "Sentiment: negative\n\n"
            "Review: \"The battery life is disappointing.\"\n"
            "Sentiment:\"\"\"\n\n"
            "response = client.chat.completions.create(\n"
            "    model=\"gpt-4o-mini\",\n"
            "    messages=[{\"role\": \"user\", \"content\": few_shot_prompt}],\n"
            ")"
        ),
        "quiz": [
            {
                "question": "What is the main benefit of few-shot prompting over zero-shot prompting?",
                "options": [
                    "It makes the model respond faster",
                    "Showing a few examples helps the model pick up on a specific, unusual, or precise output pattern more reliably than describing it in words alone",
                    "It removes the need to write any instructions at all",
                    "It guarantees the model will never make a mistake",
                ],
                "correct_index": 1,
                "explanation": "Few-shot prompting shows the model a handful of input-output examples directly in the prompt, which tends to produce more reliable results for tasks with a specific or unusual expected format than a zero-shot instruction alone.",
            },
            {
                "question": "What is a practical trade-off to consider when adding examples to a few-shot prompt?",
                "options": [
                    "Examples have no cost or length impact at all",
                    "Each added example consumes tokens, increasing both the request's cost and length",
                    "Adding more examples always makes the model slower to train",
                    "Few-shot prompts cannot be used with the system role",
                ],
                "correct_index": 1,
                "explanation": "Every example included in a few-shot prompt adds tokens to the request, which increases cost and prompt length, so the number of examples is usually kept to the minimum needed to establish the pattern reliably.",
            },
        ],
    },
    {
        "order": 5,
        "title": "Chain-of-Thought Prompting",
        "theory_text": (
            "Chain-of-thought prompting asks a model to work through a problem "
            "step by step before giving a final answer, which tends to improve "
            "accuracy on tasks that require reasoning, like multi-step math or "
            "logic problems."
        ),
        "explanation_text": (
            "Recall that a model generates text one token at a time, with each "
            "new token conditioned on everything generated so far, including its "
            "own previous output in that same response. This has an important "
            "consequence: if a model is asked to jump straight to a final "
            "answer on a problem that actually requires several reasoning steps, "
            "it has no way to \"think\" before answering, it has to generate the "
            "answer token immediately, with no intermediate reasoning available "
            "to condition on.\n\n"
            "Chain-of-thought prompting works around this by explicitly asking "
            "the model to show its reasoning step by step before stating a final "
            "answer, often with a simple instruction like \"think through this "
            "step by step.\" Because each step the model writes becomes part of "
            "the context available for generating the next one, the model's own "
            "written-out reasoning effectively becomes scratch space it can "
            "condition its final answer on, rather than having to arrive at the "
            "answer in a single, unexplained leap.\n\n"
            "This tends to measurably improve accuracy specifically on tasks "
            "that require working through several steps, like a multi-step word "
            "problem, a logic puzzle, or a question that needs several pieces of "
            "information combined together. For simple, single-step questions, "
            "the benefit is much smaller, since there's no real intermediate "
            "reasoning for the model to benefit from writing out.\n\n"
            "A practical downside is cost and length: asking for reasoning to be "
            "shown means generating more tokens, and for an application that "
            "only wants the final answer displayed, that reasoning is often "
            "generated and then discarded or hidden from the end user, rather "
            "than being pointless, it's what made arriving at that final answer "
            "more reliable in the first place."
        ),
        "example_code": (
            "from openai import OpenAI\n\n"
            "client = OpenAI()\n\n"
            "# Without chain-of-thought: jumps straight to an answer\n"
            "direct_prompt = \"A store had 23 apples, sold 8, then received 15 more. How many apples now?\"\n\n"
            "# With chain-of-thought: explicitly asks for step-by-step reasoning\n"
            "cot_prompt = (\n"
            "    \"A store had 23 apples, sold 8, then received 15 more. \"\n"
            "    \"How many apples now? Think through this step by step, then give the final answer.\"\n"
            ")\n\n"
            "response = client.chat.completions.create(\n"
            "    model=\"gpt-4o-mini\",\n"
            "    messages=[{\"role\": \"user\", \"content\": cot_prompt}],\n"
            ")\n"
            "print(response.choices[0].message.content)\n"
            "# 23 - 8 = 15, then 15 + 15 = 30. Final answer: 30 apples."
        ),
        "quiz": [
            {
                "question": "Why does asking a model to show its reasoning step by step tend to improve accuracy on multi-step problems?",
                "options": [
                    "It makes the model access the internet for the answer",
                    "Each reasoning step the model writes becomes part of the context it conditions on for the next step, giving it effective scratch space instead of jumping straight to an unexplained final answer",
                    "It has no actual effect on accuracy, only on response length",
                    "It forces the model to use a lower temperature automatically",
                ],
                "correct_index": 1,
                "explanation": "Since the model generates one token at a time conditioned on everything written so far, writing out intermediate reasoning steps gives it context to build on, rather than having to produce a correct final answer in a single unexplained leap.",
            },
            {
                "question": "What is a practical downside of chain-of-thought prompting?",
                "options": [
                    "It always produces a less accurate final answer",
                    "It generates more tokens, since the model writes out reasoning in addition to the final answer, increasing cost and response length",
                    "It only works for simple, single-step questions",
                    "It cannot be combined with few-shot prompting",
                ],
                "correct_index": 1,
                "explanation": "Chain-of-thought prompting requires generating additional reasoning tokens before the final answer, which increases both the cost and length of the response.",
            },
        ],
    },
    {
        "order": 6,
        "title": "Prompt Templates and Reusability",
        "theory_text": (
            "A prompt template is a reusable prompt with placeholders for the "
            "parts that change, letting the same well-tested wording be filled "
            "in with new data every time rather than being rebuilt from scratch "
            "for each request."
        ),
        "explanation_text": (
            "In a real application, a prompt is rarely hand-typed once, it's "
            "usually constructed repeatedly, filled with different pieces of "
            "data each time, like a different customer's message, a different "
            "document's content, or a different user's question. Writing the "
            "surrounding instructions fresh every single time, instead of "
            "reusing a tested wording with just the changing parts filled in, "
            "makes it easy to introduce small inconsistencies that quietly "
            "affect output quality.\n\n"
            "A prompt template solves this by separating the fixed, carefully "
            "worded instructions from the variable data that changes per "
            "request, typically using placeholders, like {question} or "
            "{document}, that get substituted with real values right before the "
            "request is sent. This keeps the core wording, which may have taken "
            "real trial and error to get right, consistent across every call, "
            "while still handling completely different input data each time.\n\n"
            "Templates also make a prompt far easier to iterate on: improving "
            "the instructions means editing the template in one place, rather "
            "than hunting down every place in a codebase where a similar prompt "
            "might have been typed out separately and could now be subtly out "
            "of sync with the others.\n\n"
            "This pattern shows up constantly in real applications, a support "
            "ticket classifier, a document summarizer, or a RAG pipeline like "
            "the one covered in the Generative AI track all share the same "
            "shape: a reusable instruction template with the retrieved context "
            "or user input substituted in at request time, rather than an "
            "entirely new prompt written out by hand for every single call."
        ),
        "example_code": (
            "# A simple hand-written template using an f-string\n"
            "def build_support_prompt(customer_message: str, product_name: str) -> str:\n"
            "    return (\n"
            "        f\"You are a support agent for {product_name}. \"\n"
            "        f\"Respond helpfully and concisely to this customer message:\\n\\n{customer_message}\"\n"
            "    )\n\n"
            "prompt = build_support_prompt(\n"
            "    customer_message=\"My order hasn't arrived yet, what's going on?\",\n"
            "    product_name=\"QuickShip\",\n"
            ")\n\n"
            "from openai import OpenAI\n"
            "client = OpenAI()\n"
            "response = client.chat.completions.create(\n"
            "    model=\"gpt-4o-mini\",\n"
            "    messages=[{\"role\": \"user\", \"content\": prompt}],\n"
            ")"
        ),
        "quiz": [
            {
                "question": "What problem does a prompt template solve?",
                "options": [
                    "It makes the model generate text faster",
                    "It separates the fixed, carefully worded instructions from the variable data that changes per request, keeping wording consistent across many calls",
                    "It removes the need for the user or assistant roles",
                    "It automatically increases the model's temperature",
                ],
                "correct_index": 1,
                "explanation": "A prompt template keeps the tested, fixed instructions consistent while substituting in different data, like a user's question or retrieved context, on each call, rather than rewriting similar prompts by hand every time.",
            },
            {
                "question": "Why is editing a single template easier to maintain than hand-writing similar prompts separately throughout a codebase?",
                "options": [
                    "It isn't actually easier to maintain",
                    "Improving the wording means changing it in one place, rather than needing to update every separately hand-typed copy, which could otherwise fall out of sync",
                    "Templates cannot include any variable data",
                    "Templates only work with the system role, never the user role",
                ],
                "correct_index": 1,
                "explanation": "A single reusable template means an improvement to the wording only needs to be made in one place, avoiding the risk of several hand-typed, similar prompts quietly drifting out of sync with each other.",
            },
        ],
    },
    {
        "order": 7,
        "title": "Structured Output: Getting Reliable JSON from an LLM",
        "theory_text": (
            "Structured output asks a language model to return its response in "
            "a specific, machine-readable format, like JSON matching a defined "
            "schema, so the response can be reliably parsed and used directly in "
            "code rather than needing to be interpreted as free-form text."
        ),
        "explanation_text": (
            "A model's natural output is free-form text, which is fine for a "
            "chat interface but awkward for a program that needs to extract "
            "specific fields, like a price, a category, or a list of items, and "
            "use them directly in further code. Simply asking a model to "
            "\"respond in JSON\" in plain English sometimes works, but it isn't "
            "fully reliable, the model might add explanatory text before or "
            "after the JSON, use the wrong field names, or produce JSON that's "
            "subtly malformed.\n\n"
            "Modern LLM APIs address this with dedicated structured output "
            "features, typically by accepting a JSON schema, a description of "
            "exactly what fields are expected and what type each one should be, "
            "alongside the request. The API then constrains generation so the "
            "response is guaranteed to match that schema, rather than just "
            "hoping the model follows plain-English formatting instructions "
            "correctly.\n\n"
            "This is especially valuable for tasks like extracting structured "
            "information from an unstructured document, such as pulling a "
            "person's name, date, and amount out of an invoice, or classifying "
            "input into one of a fixed set of categories with a confidence "
            "score attached, both of which need output that can be reliably "
            "fed straight into the rest of an application's logic.\n\n"
            "A response returned this way can be parsed directly with a "
            "library like Python's built-in json module, or validated against a "
            "Pydantic model, covered in the Python Frameworks track, turning the "
            "model's text output into an ordinary, type-checked Python object "
            "with no manual text-parsing or regular expressions involved."
        ),
        "example_code": (
            "from openai import OpenAI\n"
            "import json\n\n"
            "client = OpenAI()\n\n"
            "schema = {\n"
            "    \"type\": \"object\",\n"
            "    \"properties\": {\n"
            "        \"category\": {\"type\": \"string\", \"enum\": [\"billing\", \"technical\", \"general\"]},\n"
            "        \"urgency\": {\"type\": \"string\", \"enum\": [\"low\", \"medium\", \"high\"]},\n"
            "    },\n"
            "    \"required\": [\"category\", \"urgency\"],\n"
            "}\n\n"
            "response = client.chat.completions.create(\n"
            "    model=\"gpt-4o-mini\",\n"
            "    messages=[{\"role\": \"user\", \"content\": \"My card was charged twice for the same order.\"}],\n"
            "    response_format={\"type\": \"json_schema\", \"json_schema\": {\"name\": \"ticket\", \"schema\": schema}},\n"
            ")\n\n"
            "result = json.loads(response.choices[0].message.content)\n"
            "print(result[\"category\"], result[\"urgency\"])"
        ),
        "quiz": [
            {
                "question": "What's a limitation of simply asking a model in plain English to \"respond in JSON\"?",
                "options": [
                    "It is completely impossible for a model to ever produce JSON",
                    "It isn't fully reliable, the model might add extra text, use the wrong field names, or produce subtly malformed JSON",
                    "It only works for numbers, never for text fields",
                    "It requires a separate model entirely",
                ],
                "correct_index": 1,
                "explanation": "Asking in plain English for JSON output can work but isn't fully reliable, since the model might add explanatory text, use unexpected field names, or produce malformed JSON, which is exactly what dedicated structured output features address.",
            },
            {
                "question": "What does providing a JSON schema to a structured output API accomplish?",
                "options": [
                    "It makes the model respond only in a single word",
                    "It constrains generation so the response is guaranteed to match the defined fields and types, rather than just hoping plain-English instructions are followed",
                    "It removes the need for the user role in the messages list",
                    "It prevents the response from ever being parsed by code",
                ],
                "correct_index": 1,
                "explanation": "A JSON schema describes the exact fields and types expected, and the API constrains generation to match it, producing reliably parseable output instead of depending on the model correctly interpreting a plain-English formatting request.",
            },
        ],
    },
    {
        "order": 8,
        "title": "Function Calling / Tool Use Basics",
        "theory_text": (
            "Function calling lets a language model indicate that a specific "
            "function should be called, with specific arguments, to answer a "
            "question, extending what it can do beyond generating text alone to "
            "triggering real actions or looking up live information."
        ),
        "explanation_text": (
            "A language model's knowledge is frozen at training time and it has "
            "no ability on its own to check today's weather, look up a live "
            "stock price, or send an email. Function calling bridges this gap: "
            "a request includes not just the conversation, but a list of "
            "available functions, called tools, each described by a name, a "
            "short description of what it does, and the parameters it expects.\n\n"
            "When the model determines that answering the user's question "
            "requires one of these tools, rather than generating a normal text "
            "reply it generates a structured request specifying which function "
            "to call and with what arguments, for example calling a "
            "`get_weather` function with the argument `city=\"Hyderabad\"`. "
            "Critically, the model itself never actually executes this "
            "function, it only decides that it should be called and with what "
            "arguments, leaving the application to actually run that function "
            "and get a real result.\n\n"
            "Once the application runs the requested function and gets back a "
            "real value, like the actual current temperature, that result is "
            "added back into the conversation as a new message, and the model is "
            "called again, now able to use that real, live information to write "
            "its final, natural-language answer to the original question.\n\n"
            "This pattern of deciding which tool to call, running it, feeding the "
            "result back, and letting the model incorporate it is exactly the "
            "foundational mechanism that LangGraph, covered in the Generative AI "
            "track, builds on to create more complex agents capable of calling "
            "several tools, looping, and making multi-step decisions, rather "
            "than a single function call handled directly."
        ),
        "example_code": (
            "from openai import OpenAI\n"
            "import json\n\n"
            "client = OpenAI()\n\n"
            "def get_weather(city: str) -> str:\n"
            "    return f\"It's 28C and sunny in {city}\"  # imagine a real weather API call here\n\n"
            "tools = [{\n"
            "    \"type\": \"function\",\n"
            "    \"function\": {\n"
            "        \"name\": \"get_weather\",\n"
            "        \"description\": \"Get the current weather for a city\",\n"
            "        \"parameters\": {\n"
            "            \"type\": \"object\",\n"
            "            \"properties\": {\"city\": {\"type\": \"string\"}},\n"
            "            \"required\": [\"city\"],\n"
            "        },\n"
            "    },\n"
            "}]\n\n"
            "messages = [{\"role\": \"user\", \"content\": \"What's the weather in Hyderabad?\"}]\n"
            "response = client.chat.completions.create(model=\"gpt-4o-mini\", messages=messages, tools=tools)\n\n"
            "tool_call = response.choices[0].message.tool_calls[0]\n"
            "args = json.loads(tool_call.function.arguments)\n"
            "result = get_weather(**args)  # the application runs the function, not the model\n\n"
            "messages.append(response.choices[0].message)\n"
            "messages.append({\"role\": \"tool\", \"tool_call_id\": tool_call.id, \"content\": result})\n"
            "final_response = client.chat.completions.create(model=\"gpt-4o-mini\", messages=messages)"
        ),
        "quiz": [
            {
                "question": "When a model decides to use function calling, who actually executes the function?",
                "options": [
                    "The model executes the function directly and internally",
                    "The application does: the model only decides which function to call and with what arguments, and the application runs it and returns the real result",
                    "A separate, unrelated model executes it",
                    "Function calling never actually runs real code",
                ],
                "correct_index": 1,
                "explanation": "The model only generates a structured request naming the function and arguments to use, it never executes the function itself, that responsibility belongs to the application, which then feeds the real result back to the model.",
            },
            {
                "question": "What problem does function calling solve for a language model?",
                "options": [
                    "It makes the model generate longer responses",
                    "It lets the model trigger real actions or retrieve live information it couldn't otherwise access, since its own knowledge is frozen at training time",
                    "It removes the need for a system message",
                    "It prevents the model from ever making mistakes",
                ],
                "correct_index": 1,
                "explanation": "Since a model's training data is fixed and it can't check live information or perform real actions on its own, function calling lets an application supply that capability by executing requested functions and returning real results.",
            },
        ],
    },
    {
        "order": 9,
        "title": "Guardrails: Keeping LLM Applications Safe and Reliable",
        "theory_text": (
            "Guardrails are checks placed around a language model, on its "
            "input, its output, or both, that catch problems like harmful "
            "content, leaked sensitive data, or prompt injection attempts "
            "before they reach an end user or cause unintended actions."
        ),
        "explanation_text": (
            "A language model will generally attempt to comply with whatever "
            "instructions appear in its input, and that input isn't always "
            "trustworthy: a user might ask for something harmful, a document "
            "being summarized might contain hidden text trying to redirect the "
            "model's behavior, a pattern called prompt injection, or the "
            "model's own generated output might accidentally include "
            "something it shouldn't, like a piece of personal data it was "
            "given earlier in the conversation. Guardrails exist to catch "
            "these situations systematically, rather than relying on the "
            "model to always behave perfectly on its own.\n\n"
            "Input guardrails check what's being sent to the model before it "
            "ever gets there: filtering or flagging clearly harmful requests, "
            "detecting attempts to override a system prompt's instructions, "
            "and validating that the input actually matches what an "
            "application expects, like making sure a field that should "
            "contain a product name doesn't instead contain an entirely "
            "different kind of instruction aimed at the model itself.\n\n"
            "Output guardrails check what the model generates before it's "
            "shown to a user or acted upon: running the response through a "
            "moderation check for harmful content, scanning for accidentally "
            "leaked sensitive information like an API key or a piece of "
            "personal data, or, for the function calling covered earlier in "
            "this track, confirming that a requested action is actually "
            "reasonable, for example refusing to let a model-requested "
            "function call delete a record without some additional "
            "confirmation step, rather than executing every requested "
            "function call automatically and unconditionally.\n\n"
            "Many LLM providers expose a dedicated moderation endpoint "
            "specifically for this purpose, a separate, fast model call that "
            "classifies a piece of text for categories like violence, "
            "self-harm, or hate speech, which is typically far cheaper and "
            "faster than asking the main model itself to judge its own input "
            "or output. In practice, guardrails are layered rather than "
            "relying on any single check: input validation, a moderation "
            "call, and careful handling of what a model is allowed to "
            "actually do with a tool call all work together, since no single "
            "layer catches everything on its own."
        ),
        "example_code": (
            "from openai import OpenAI\n\n"
            "client = OpenAI()\n\n"
            "def is_flagged(text: str) -> bool:\n"
            "    result = client.moderations.create(input=text)\n"
            "    return result.results[0].flagged\n\n"
            "user_input = \"...\"  # untrusted text from a user or a document\n\n"
            "# Input guardrail: check before the model ever sees it\n"
            "if is_flagged(user_input):\n"
            "    raise ValueError(\"Input flagged by moderation, request blocked.\")\n\n"
            "response = client.chat.completions.create(\n"
            "    model=\"gpt-4o-mini\",\n"
            "    messages=[{\"role\": \"user\", \"content\": user_input}],\n"
            ")\n"
            "output_text = response.choices[0].message.content\n\n"
            "# Output guardrail: check what the model generated before showing it\n"
            "if is_flagged(output_text):\n"
            "    output_text = \"I can't share that response.\"\n"
            "print(output_text)"
        ),
        "quiz": [
            {
                "question": "Why are guardrails placed around a language model rather than simply trusting it to always behave correctly?",
                "options": [
                    "Guardrails are unnecessary and add no real value",
                    "A model's input isn't always trustworthy, and its output could accidentally include harmful content or leaked sensitive data, so systematic checks catch what the model itself might not",
                    "Guardrails are required by every LLM API and cannot be skipped",
                    "Guardrails make the model generate responses faster",
                ],
                "correct_index": 1,
                "explanation": "Since untrusted input can attempt prompt injection and a model's output can accidentally include harmful or sensitive content, guardrails provide a systematic check rather than relying entirely on the model to always behave correctly on its own.",
            },
            {
                "question": "What is the difference between an input guardrail and an output guardrail?",
                "options": [
                    "There is no real difference between them",
                    "An input guardrail checks what's sent to the model before it responds, while an output guardrail checks what the model generates before it's shown to a user or acted upon",
                    "Output guardrails can only check for spelling errors",
                    "Input guardrails are only used for function calling, never for plain text",
                ],
                "correct_index": 1,
                "explanation": "Input guardrails screen what's sent to the model, such as filtering harmful requests or detecting prompt injection, while output guardrails check what the model generates afterward, such as scanning for leaked sensitive data before it reaches a user.",
            },
        ],
    },
    {
        "order": 10,
        "title": "Streaming Responses",
        "theory_text": (
            "Streaming returns a model's response incrementally, token by token, "
            "as it's generated, rather than waiting for the entire response to "
            "finish before sending anything back, which is what makes a chat "
            "interface feel like it's \"typing\" in real time."
        ),
        "explanation_text": (
            "Generating a long response can take several seconds, and in a "
            "non-streaming request, nothing is returned to the application until "
            "every single token has been generated, which means a user staring "
            "at a blank screen the whole time a longer answer is being written. "
            "Since generation already happens one token at a time, as covered "
            "earlier in this track, there's no technical reason those tokens "
            "can't be sent to the application as soon as each one is produced, "
            "rather than being held back until the very end.\n\n"
            "Streaming does exactly this: setting a stream parameter to true on "
            "the request changes the API to return a continuous sequence of "
            "small chunks, each containing the next piece of generated text, as "
            "soon as it becomes available, instead of a single response object "
            "returned all at once at the end.\n\n"
            "On the receiving end, the application reads these chunks as they "
            "arrive and can display each one immediately, which is exactly what "
            "produces the familiar typing effect in a chat interface: the user "
            "sees words appear progressively rather than waiting, often many "
            "seconds, for a complete block of text to show up all at once.\n\n"
            "Streaming does come with a trade-off: since the full response "
            "isn't available until every chunk has arrived, code that needs to "
            "parse the complete output, like extracting structured JSON or "
            "checking for a function call, generally has to wait for the stream "
            "to finish anyway, which is why streaming is used mainly for "
            "improving the perceived responsiveness of a user-facing chat "
            "interface, rather than for every kind of request."
        ),
        "example_code": (
            "from openai import OpenAI\n\n"
            "client = OpenAI()\n\n"
            "stream = client.chat.completions.create(\n"
            "    model=\"gpt-4o-mini\",\n"
            "    messages=[{\"role\": \"user\", \"content\": \"Write a short paragraph about the ocean.\"}],\n"
            "    stream=True,\n"
            ")\n\n"
            "for chunk in stream:\n"
            "    piece = chunk.choices[0].delta.content\n"
            "    if piece:\n"
            "        print(piece, end=\"\", flush=True)  # prints progressively, as it arrives"
        ),
        "quiz": [
            {
                "question": "What does enabling streaming change about how a model's response is delivered?",
                "options": [
                    "It makes the model generate the entire response faster overall",
                    "It returns small chunks of the response as soon as each is generated, instead of waiting for the entire response to finish before sending anything",
                    "It skips the system message entirely",
                    "It prevents the response from ever being parsed as JSON",
                ],
                "correct_index": 1,
                "explanation": "Streaming sends each generated chunk of text to the application as soon as it's produced, rather than holding the entire response until generation finishes, which is what creates the progressive typing effect in a chat interface.",
            },
            {
                "question": "Why might code that needs to parse structured JSON output still need to wait for a stream to finish?",
                "options": [
                    "Streaming cannot be used with structured output at all",
                    "The complete, valid JSON generally isn't available until every chunk has arrived, so parsing it usually requires waiting for the full response",
                    "JSON chunks are always sent in a random order",
                    "Streaming automatically disables all other API parameters",
                ],
                "correct_index": 1,
                "explanation": "Even with streaming, a complete and valid piece of structured output like JSON typically isn't usable until all of its chunks have arrived, so streaming mainly benefits a human reading progressively generated plain text.",
            },
        ],
    },
    {
        "order": 11,
        "title": "Common Prompting Pitfalls and Iteration",
        "theory_text": (
            "Prompt engineering is rarely a one-shot process: vague instructions, "
            "conflicting requirements, and untested edge cases commonly produce "
            "unreliable output, and a prompt generally needs to be tested against "
            "real, varied inputs and refined based on what actually goes wrong."
        ),
        "explanation_text": (
            "A vague instruction is one of the most common sources of "
            "unreliable output: asking a model to \"summarize this\" with no "
            "further guidance leaves it to guess the desired length, tone, and "
            "level of detail, and that guess can vary noticeably between calls. "
            "Being specific, stating a target length, the intended audience, or "
            "exactly what should and shouldn't be included, generally produces "
            "far more consistent results than a short, open-ended request.\n\n"
            "Conflicting instructions are another common issue: a prompt that "
            "asks for a response to be both \"extremely detailed\" and "
            "\"extremely brief,\" or that gives a system message one piece of "
            "guidance while the user message effectively asks for the opposite, "
            "forces the model to resolve a contradiction it was never actually "
            "given clear guidance on, usually producing inconsistent results "
            "depending on which instruction happens to get more weight in a "
            "given response.\n\n"
            "A prompt that works perfectly on a single test input can still fail "
            "in production, because real input is rarely as clean as a quick "
            "manual test: an empty input, an unusually long one, a question in a "
            "different language, or oddly formatted text are all edge cases "
            "worth deliberately testing a prompt against before relying on it, "
            "rather than assuming good behavior on one example generalizes to "
            "every real case.\n\n"
            "In practice, prompt engineering looks less like writing one perfect "
            "prompt up front and more like an iterative loop: write a prompt, "
            "test it against a varied set of realistic inputs, look closely at "
            "where it fails or behaves inconsistently, and adjust the wording, "
            "add a clarifying instruction, or add a few-shot example that "
            "specifically addresses the failure, repeating that cycle until the "
            "prompt behaves reliably across the range of inputs it will actually "
            "see."
        ),
        "example_code": (
            "# A vague prompt leaves too much room for inconsistent output:\n"
            "vague = \"Summarize this article.\"\n\n"
            "# A specific, iterated version addresses length, audience, and format,\n"
            "# refined after testing the vague version against real articles:\n"
            "improved = (\n"
            "    \"Summarize this article in exactly 3 bullet points, for a reader \"\n"
            "    \"with no background in the topic. Each bullet should be one sentence. \"\n"
            "    \"If the article is shorter than 100 words, return it unchanged instead.\\n\\n\"\n"
            "    \"Article:\\n{article_text}\"\n"
            ")\n\n"
            "# Testing against varied, realistic inputs is what surfaces\n"
            "# problems a single manual check would miss:\n"
            "test_inputs = [\"\", \"a 5000-word technical paper\", \"a two-sentence news blurb\"]"
        ),
        "quiz": [
            {
                "question": "Why does a vague instruction like \"summarize this\" tend to produce inconsistent output?",
                "options": [
                    "Vague instructions always cause the model to refuse the request",
                    "It leaves the model to guess the desired length, tone, and level of detail, and that guess can vary noticeably between calls",
                    "Vague instructions are processed differently by the API itself",
                    "Vague instructions only affect the system role, never the user role",
                ],
                "correct_index": 1,
                "explanation": "Without specific guidance on length, tone, or detail, the model has to guess what's wanted, and that guess isn't guaranteed to be consistent from one call to the next.",
            },
            {
                "question": "Why is testing a prompt against varied, realistic inputs important, rather than just one quick manual test?",
                "options": [
                    "A prompt that works on one clean example is guaranteed to work on all real input",
                    "Real input often includes edge cases, like empty text, unusual length, or different formatting, that a single test case wouldn't reveal problems with",
                    "Testing against multiple inputs is only needed for chain-of-thought prompts",
                    "The API behaves completely differently depending on how many times a prompt has been tested",
                ],
                "correct_index": 1,
                "explanation": "Realistic production input is rarely as clean as a single manual test, so edge cases like empty input or unusual formatting need to be deliberately tested to surface failures a quick single check would miss.",
            },
        ],
    },
]
