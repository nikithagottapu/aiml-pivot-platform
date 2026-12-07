"""Content for the AI (foundations) track.

Conceptual track: no live-code practice (these topics aren't coding exercises),
but inline SVG diagrams are included where they genuinely aid understanding.
Same content rules as the Python track: no "Theory:"/"Explanation:" labels in
the text itself, flowing prose, no em dashes, quiz questions only test what
that topic's own content covered.
"""
import json


AI_TOPICS_DATA = [
    {
        "order": 1,
        "title": "What is Artificial Intelligence?",
        "theory_text": (
            "Artificial Intelligence is the broad field of building systems that can "
            "perform tasks which normally require human intelligence, such as "
            "recognizing patterns, making decisions, or understanding language."
        ),
        "explanation_text": (
            "A traditional computer program follows a fixed set of instructions that a "
            "person wrote out in advance: given this exact input, do this exact thing. "
            "AI flips that relationship. Instead of a person spelling out every rule by "
            "hand, an AI system is built to handle situations its creators didn't "
            "explicitly program for, often by learning patterns from data or by "
            "reasoning through rules in a more flexible way.\n\n"
            "It helps to think of AI less as one specific technology and more as a goal: "
            "getting a machine to do something that would be considered intelligent if a "
            "person did it. That goal has been pursued through very different "
            "techniques over the decades, from hand-written logical rules in the earliest "
            "systems, to the statistical, data-driven methods that dominate today.\n\n"
            "This is also why AI shows up in so many different forms. A chess program "
            "that plans moves ahead, a spam filter that flags suspicious emails, a voice "
            "assistant that understands spoken questions, and a chatbot that writes "
            "essays are all considered AI, even though the underlying techniques behind "
            "each one can be completely different. What ties them together is the "
            "behavior they produce, not a single shared method underneath."
        ),
        "quiz": [
            {
                "question": "What best distinguishes an AI system from a traditional program?",
                "options": [
                    "AI systems never use any code",
                    "AI systems can handle situations not explicitly spelled out in advance by a programmer",
                    "AI systems are always faster than traditional programs",
                    "AI systems only work with images",
                ],
                "correct_index": 1,
                "explanation": "A traditional program follows fixed, pre-written rules. AI systems are built to handle situations beyond exactly what a programmer explicitly anticipated, often by learning from data.",
            },
            {
                "question": "Why is AI better understood as a goal rather than one specific technique?",
                "options": [
                    "Because AI has only ever been built one way",
                    "Because very different techniques, from hand-written rules to data-driven learning, have all been used to pursue the same goal of intelligent behavior",
                    "Because AI doesn't actually have a clear definition",
                    "Because AI only refers to robots",
                ],
                "correct_index": 1,
                "explanation": "AI describes the aim of producing intelligent behavior. Many different underlying methods, old and new, have been used in pursuit of that same aim.",
            },
        ],
    },
    {
        "order": 2,
        "title": "A Brief History of AI",
        "theory_text": (
            "AI has moved through distinct eras, from early rule-based systems, through "
            "periods of reduced funding and interest known as AI winters, to today's "
            "data-driven machine learning and large language models."
        ),
        "explanation_text": (
            "AI as a field formally began in the 1950s, built initially around the idea "
            "of symbolic AI: encoding human knowledge directly as logical rules a "
            "computer could follow, like \"if the patient has a fever and a cough, "
            "consider the flu.\" These systems could be impressive in narrow situations, "
            "but they struggled badly outside the exact rules they'd been given, since "
            "every bit of knowledge had to be manually written in by a person.\n\n"
            "Progress didn't happen smoothly. Twice, in the 1970s and again in the late "
            "1980s, funding and enthusiasm for AI collapsed after the technology failed "
            "to live up to overhyped expectations, periods now referred to as AI "
            "winters. Each winter was followed by a resurgence once new ideas or more "
            "computing power made further progress possible again.\n\n"
            "The shift toward today's dominant approach, machine learning, happened "
            "gradually from the 1990s onward, as researchers moved away from hand-coded "
            "rules and toward systems that learn patterns directly from data. This "
            "approach took off dramatically after 2012, when deep learning models "
            "started dramatically outperforming older techniques on tasks like image "
            "recognition, helped along by much larger datasets and far more powerful "
            "computer hardware than had been available before.\n\n"
            "Most recently, starting around 2017 with the introduction of the "
            "transformer architecture, and accelerating sharply after 2022, large "
            "language models have driven the current wave of generative AI, the "
            "systems behind tools that can write, converse, and generate images on "
            "demand, as shown in the timeline below."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 700 160\" xmlns=\"http://www.w3.org/2000/svg\" "
            "font-family=\"inherit\">"
            "<line x1=\"40\" y1=\"80\" x2=\"660\" y2=\"80\" stroke=\"var(--border-strong)\" stroke-width=\"3\"/>"
            "<g font-size=\"12\" fill=\"var(--text)\">"
            "<circle cx=\"70\" cy=\"80\" r=\"8\" fill=\"var(--accent)\"/>"
            "<text x=\"70\" y=\"110\" text-anchor=\"middle\">1950s</text>"
            "<text x=\"70\" y=\"128\" text-anchor=\"middle\" fill=\"var(--text-dim)\" font-size=\"11\">Symbolic AI</text>"
            "<circle cx=\"230\" cy=\"80\" r=\"8\" fill=\"var(--accent)\"/>"
            "<text x=\"230\" y=\"110\" text-anchor=\"middle\">1970s-80s</text>"
            "<text x=\"230\" y=\"128\" text-anchor=\"middle\" fill=\"var(--text-dim)\" font-size=\"11\">AI Winters</text>"
            "<circle cx=\"390\" cy=\"80\" r=\"8\" fill=\"var(--accent)\"/>"
            "<text x=\"390\" y=\"110\" text-anchor=\"middle\">1990s-2012</text>"
            "<text x=\"390\" y=\"128\" text-anchor=\"middle\" fill=\"var(--text-dim)\" font-size=\"11\">Machine Learning</text>"
            "<circle cx=\"520\" cy=\"80\" r=\"8\" fill=\"var(--accent)\"/>"
            "<text x=\"520\" y=\"110\" text-anchor=\"middle\">2012+</text>"
            "<text x=\"520\" y=\"128\" text-anchor=\"middle\" fill=\"var(--text-dim)\" font-size=\"11\">Deep Learning</text>"
            "<circle cx=\"640\" cy=\"80\" r=\"8\" fill=\"var(--accent)\"/>"
            "<text x=\"630\" y=\"110\" text-anchor=\"middle\">2017+</text>"
            "<text x=\"630\" y=\"128\" text-anchor=\"middle\" fill=\"var(--text-dim)\" font-size=\"11\">LLMs / GenAI</text>"
            "</g></svg>"
        ),
        "quiz": [
            {
                "question": "What characterized the earliest symbolic AI systems?",
                "options": [
                    "They learned entirely from large datasets",
                    "They relied on human-written logical rules, and struggled outside those exact rules",
                    "They used transformers",
                    "They were based on biological neurons",
                ],
                "correct_index": 1,
                "explanation": "Symbolic AI encoded human knowledge directly as rules. It worked within those rules but struggled to generalize beyond what had been explicitly written in.",
            },
            {
                "question": "What was an \"AI winter\"?",
                "options": [
                    "A season when AI research labs closed for holidays",
                    "A period of reduced funding and interest after AI failed to meet overhyped expectations",
                    "A technique for cooling down computer hardware",
                    "The original name for machine learning",
                ],
                "correct_index": 1,
                "explanation": "AI winters were periods, notably in the 1970s and late 1980s, when funding and enthusiasm collapsed after the technology underdelivered relative to the hype around it.",
            },
        ],
    },
    {
        "order": 3,
        "title": "AI vs ML vs DL",
        "theory_text": (
            "Artificial Intelligence is the broadest goal, Machine Learning is one "
            "approach to achieving it, and Deep Learning is a specific technique "
            "within Machine Learning based on layered neural networks."
        ),
        "explanation_text": (
            "These three terms get used interchangeably in casual conversation, but "
            "they actually describe nested categories, not three separate things. AI is "
            "the overall field: any system that behaves intelligently counts, regardless "
            "of how it was built. Machine Learning is a subset of AI, specifically the "
            "approach where a system improves at a task by learning patterns from data, "
            "rather than being explicitly programmed with rules for every situation. "
            "Deep Learning is, in turn, a subset of Machine Learning, using neural "
            "networks with many layers to learn increasingly complex patterns, which is "
            "what the diagram below is illustrating.\n\n"
            "To make this concrete: a rule-based chess program that follows hand-coded "
            "strategies is AI, but not Machine Learning, since nothing in it is learned "
            "from data. A spam filter that learns from thousands of labeled emails which "
            "words tend to indicate spam is Machine Learning. And a system that "
            "recognizes faces in photos using a many-layered neural network trained on "
            "millions of images is Deep Learning specifically, which is also, by "
            "definition, both Machine Learning and AI.\n\n"
            "Understanding this nesting matters because it explains why you'll hear all "
            "three terms applied to the same system without contradiction. A large "
            "language model is accurately described as AI, as Machine Learning, and as "
            "Deep Learning, all at once, each term just describing it at a different "
            "level of specificity."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 400 300\" xmlns=\"http://www.w3.org/2000/svg\">"
            "<circle cx=\"200\" cy=\"160\" r=\"130\" fill=\"var(--accent-dim)\" stroke=\"var(--accent)\" stroke-width=\"2\"/>"
            "<text x=\"200\" y=\"45\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"700\" fill=\"var(--accent)\">AI</text>"
            "<circle cx=\"200\" cy=\"180\" r=\"90\" fill=\"var(--surface)\" stroke=\"var(--accent)\" stroke-width=\"2\"/>"
            "<text x=\"200\" y=\"105\" text-anchor=\"middle\" font-size=\"14\" font-weight=\"700\" fill=\"var(--accent)\">ML</text>"
            "<circle cx=\"200\" cy=\"200\" r=\"50\" fill=\"var(--accent)\" opacity=\"0.9\"/>"
            "<text x=\"200\" y=\"205\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"700\" fill=\"white\">DL</text>"
            "</svg>"
        ),
        "quiz": [
            {
                "question": "Which statement correctly describes the relationship between AI, ML, and DL?",
                "options": [
                    "They are three unrelated, separate fields",
                    "ML and DL are both subsets of AI, with DL also being a subset of ML",
                    "AI is a subset of ML",
                    "DL is a subset of AI but has nothing to do with ML",
                ],
                "correct_index": 1,
                "explanation": "AI is the broadest category. ML is one approach within AI. DL is a specific technique within ML, using many-layered neural networks, making it a subset of both ML and AI.",
            },
            {
                "question": "A hand-coded chess program with no learning from data would be classified as:",
                "options": [
                    "AI, but not Machine Learning",
                    "Machine Learning, but not AI",
                    "Deep Learning specifically",
                    "None of these, since it has no data at all",
                ],
                "correct_index": 0,
                "explanation": "Since it follows explicitly hand-coded rules rather than learning patterns from data, it counts as AI but doesn't meet the definition of Machine Learning.",
            },
        ],
    },
    {
        "order": 4,
        "title": "Types of AI by Capability",
        "theory_text": (
            "AI systems are often classified by capability into three tiers: Narrow AI, "
            "General AI, and Super AI, based on how broadly they can apply intelligence "
            "across different tasks."
        ),
        "explanation_text": (
            "Narrow AI, also called Weak AI, refers to systems designed to perform one "
            "specific task, or a narrow family of related tasks, and nothing beyond "
            "that. A system that plays chess exceptionally well has no idea how to hold "
            "a conversation, and a language model that writes fluent text can't drive a "
            "car. Every AI system that exists today, including the most advanced "
            "language models, falls into this category, as the diagram below shows. "
            "They can be extraordinarily capable within their domain, but that "
            "capability doesn't transfer to unrelated tasks the way human intelligence "
            "does.\n\n"
            "General AI, sometimes called Artificial General Intelligence or AGI, refers "
            "to a hypothetical system with the flexible, broad intelligence of a human "
            "being: able to learn, reason, and apply knowledge across any domain, not "
            "just the one it was built for. No such system currently exists, and there's "
            "genuine disagreement among researchers about how close we actually are to "
            "building one, or even what it would truly mean to have built one.\n\n"
            "Super AI refers to a still more hypothetical system that would exceed human "
            "intelligence across essentially every domain at once. This remains firmly "
            "in the realm of speculation and long-term thinking about the field's "
            "future, rather than anything close to current engineering reality. When "
            "people discuss AI risk or AI safety in the news, they're often referring to "
            "concerns around AGI or Super AI specifically, not the narrow systems "
            "already in everyday use."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 400 220\" xmlns=\"http://www.w3.org/2000/svg\">"
            "<polygon points=\"200,20 260,80 140,80\" fill=\"var(--surface-muted)\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\"/>"
            "<text x=\"200\" y=\"55\" text-anchor=\"middle\" font-size=\"11\" fill=\"var(--text-dim)\">Super AI</text>"
            "<polygon points=\"140,80 260,80 300,150 100,150\" fill=\"var(--surface-muted)\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\"/>"
            "<text x=\"200\" y=\"120\" text-anchor=\"middle\" font-size=\"12\" fill=\"var(--text-dim)\">General AI (AGI)</text>"
            "<polygon points=\"100,150 300,150 340,210 60,210\" fill=\"var(--accent)\" opacity=\"0.85\"/>"
            "<text x=\"200\" y=\"187\" text-anchor=\"middle\" font-size=\"13\" font-weight=\"700\" fill=\"white\">Narrow AI (today)</text>"
            "</svg>"
        ),
        "quiz": [
            {
                "question": "Which category does every AI system in existence today fall into?",
                "options": ["General AI", "Super AI", "Narrow AI", "None of these categories apply yet"],
                "correct_index": 2,
                "explanation": "Even the most advanced language models today are Narrow AI: extremely capable at specific tasks, but without the flexible, general intelligence that would qualify as AGI.",
            },
            {
                "question": "What would distinguish Artificial General Intelligence (AGI) from the AI systems in use today?",
                "options": [
                    "AGI would run faster on the same hardware",
                    "AGI would be able to learn, reason, and apply knowledge flexibly across any domain, not just a narrow task",
                    "AGI is just a marketing term with no real technical meaning",
                    "AGI already exists in current language models",
                ],
                "correct_index": 1,
                "explanation": "AGI describes a hypothetical system with human-like, general intelligence applicable across domains, unlike today's Narrow AI systems which only perform within the specific task they were built for.",
            },
        ],
    },
    {
        "order": 5,
        "title": "Approaches to AI: Symbolic vs Statistical",
        "theory_text": (
            "AI has historically been pursued through two broad approaches: symbolic AI, "
            "which encodes knowledge as explicit rules, and statistical or learning-based "
            "AI, which learns patterns directly from data."
        ),
        "explanation_text": (
            "Symbolic AI, also called rule-based or \"good old-fashioned AI,\" works by "
            "having human experts write out explicit logical rules and facts for the "
            "system to follow. An early medical diagnosis system, for instance, might "
            "contain thousands of hand-written rules like \"if the patient has symptom "
            "A and symptom B, consider diagnosis C.\" This approach makes a system's "
            "reasoning transparent and easy to inspect, since you can trace exactly "
            "which rule led to which conclusion, but it scales poorly: every new "
            "scenario requires a person to manually anticipate it and write a new rule.\n\n"
            "Statistical or learning-based AI takes the opposite approach. Instead of "
            "being told the rules directly, the system is shown large amounts of "
            "example data and learns the underlying patterns on its own. A spam filter "
            "isn't given a rule like \"flag emails containing the word free\"; instead, "
            "it's shown thousands of emails already labeled as spam or not spam, and it "
            "works out for itself which patterns tend to distinguish the two.\n\n"
            "Modern AI, including virtually everything described as Machine Learning "
            "and Deep Learning, falls into the statistical camp. This shift happened "
            "largely because learning-based systems turned out to generalize far better "
            "to situations nobody explicitly anticipated, as long as enough quality data "
            "was available, something symbolic systems structurally couldn't do no "
            "matter how many rules were added."
        ),
        "quiz": [
            {
                "question": "What is a key limitation of symbolic, rule-based AI?",
                "options": [
                    "It requires too much training data",
                    "Every new scenario requires a person to manually write a new rule, which scales poorly",
                    "It can never be inspected or understood",
                    "It only works for image recognition",
                ],
                "correct_index": 1,
                "explanation": "Since symbolic AI depends entirely on explicitly written rules, handling a new situation requires a person to anticipate it and add a new rule, which doesn't scale to the real world's complexity.",
            },
            {
                "question": "How does a statistical, learning-based spam filter typically work?",
                "options": [
                    "It follows a fixed list of banned words written by a programmer",
                    "It learns patterns from a large set of emails already labeled as spam or not spam",
                    "It asks the user to approve every email individually",
                    "It has no way to improve over time",
                ],
                "correct_index": 1,
                "explanation": "Statistical AI learns from labeled examples rather than explicit rules, working out on its own which patterns in the data tend to indicate spam.",
            },
        ],
    },
    {
        "order": 6,
        "title": "Real-World Applications of AI",
        "theory_text": (
            "AI is already embedded across many industries, from healthcare and "
            "finance to transportation, language, and recommendation systems people "
            "use every day."
        ),
        "explanation_text": (
            "In healthcare, AI systems assist in reading medical scans to help detect "
            "conditions like tumors earlier and more consistently than manual review "
            "alone, and in predicting which patients are at higher risk of complications "
            "based on their history. In finance, AI models flag potentially fraudulent "
            "transactions in real time and assess credit risk for loan applications far "
            "faster than a manual review process could.\n\n"
            "Computer vision, the field of AI focused on interpreting images and video, "
            "powers everything from the face-unlock feature on a phone to the object "
            "detection systems that let a self-driving car recognize pedestrians, other "
            "vehicles, and traffic signs in real time. Natural language processing, the "
            "field focused on understanding and generating human language, is behind "
            "voice assistants, real-time translation tools, and the large language "
            "models capable of writing and conversing fluently.\n\n"
            "Recommendation systems are another application most people interact with "
            "daily without necessarily thinking about it: the systems behind a "
            "streaming service suggesting what to watch next, or an online store "
            "showing products you're likely to want, are built on AI models trained to "
            "predict preferences from past behavior. Across all of these examples, "
            "the common thread is the same: a system trained on relevant data is making "
            "predictions or decisions that would otherwise require a person's judgment, "
            "often at a speed and scale no team of people could realistically match."
        ),
        "quiz": [
            {
                "question": "What is computer vision primarily concerned with?",
                "options": [
                    "Understanding and generating human language",
                    "Interpreting images and video",
                    "Predicting financial fraud",
                    "Writing computer code",
                ],
                "correct_index": 1,
                "explanation": "Computer vision is the branch of AI focused on interpreting visual information, powering applications like face recognition and self-driving car perception.",
            },
            {
                "question": "What do recommendation systems typically rely on to make suggestions?",
                "options": [
                    "A fixed list curated entirely by hand",
                    "Models trained to predict preferences based on past behavior",
                    "Random selection",
                    "Only the most recently released items",
                ],
                "correct_index": 1,
                "explanation": "Recommendation systems are built on AI models that learn patterns from users' past behavior to predict what they're likely to want next.",
            },
        ],
    },
    {
        "order": 7,
        "title": "The AI Development Lifecycle",
        "theory_text": (
            "Building a real AI system follows a repeating lifecycle: framing the "
            "problem, gathering data, building and evaluating a model, deploying it, "
            "and then monitoring it in the real world."
        ),
        "explanation_text": (
            "Before any data or models come into the picture, a project starts with "
            "problem framing: clearly defining what task the system should actually "
            "accomplish, and importantly, how success will be measured. Skipping this "
            "step is one of the most common reasons AI projects fail, since it's easy to "
            "end up with a technically impressive model that doesn't actually solve the "
            "problem anyone needed solved.\n\n"
            "Next comes data collection and preparation, gathering the data the system "
            "will learn from, and cleaning it up, since real-world data is almost always "
            "messy, incomplete, or inconsistent in ways that need fixing first. Once "
            "the data is ready, model building is where the actual learning happens, "
            "training a system on that data and evaluating how well it performs, often "
            "going through several rounds of adjustment before the results are good "
            "enough.\n\n"
            "Once a model performs well enough, it moves to deployment, integrating it "
            "into a real product or system where it can actually be used. But the "
            "lifecycle doesn't end there. Monitoring is an ongoing step after "
            "deployment, watching how the model performs on real, live data, since "
            "performance can quietly degrade over time as the real world shifts away "
            "from the patterns the model originally learned, a problem often called "
            "model drift. As the diagram below shows, what's learned during monitoring "
            "often feeds directly back into reframing the problem or collecting new "
            "data, making this a cycle rather than a one-way path."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 700 140\" xmlns=\"http://www.w3.org/2000/svg\" font-size=\"12\">"
            "<g fill=\"var(--surface-muted)\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\">"
            "<rect x=\"10\" y=\"40\" width=\"120\" height=\"50\" rx=\"8\"/>"
            "<rect x=\"160\" y=\"40\" width=\"120\" height=\"50\" rx=\"8\"/>"
            "<rect x=\"310\" y=\"40\" width=\"120\" height=\"50\" rx=\"8\"/>"
            "<rect x=\"460\" y=\"40\" width=\"110\" height=\"50\" rx=\"8\"/>"
            "<rect x=\"600\" y=\"40\" width=\"90\" height=\"50\" rx=\"8\"/>"
            "</g>"
            "<g fill=\"var(--text)\" text-anchor=\"middle\">"
            "<text x=\"70\" y=\"70\">Problem</text>"
            "<text x=\"220\" y=\"70\">Data</text>"
            "<text x=\"370\" y=\"70\">Model</text>"
            "<text x=\"515\" y=\"70\">Deploy</text>"
            "<text x=\"645\" y=\"70\">Monitor</text>"
            "</g>"
            "<g stroke=\"var(--accent)\" stroke-width=\"2\" fill=\"none\" marker-end=\"url(#arrow)\">"
            "<line x1=\"130\" y1=\"65\" x2=\"158\" y2=\"65\"/>"
            "<line x1=\"280\" y1=\"65\" x2=\"308\" y2=\"65\"/>"
            "<line x1=\"430\" y1=\"65\" x2=\"458\" y2=\"65\"/>"
            "<line x1=\"570\" y1=\"65\" x2=\"598\" y2=\"65\"/>"
            "</g>"
            "<path d=\"M 645 92 C 645 125, 70 125, 70 92\" stroke=\"var(--text-dim)\" "
            "stroke-width=\"1.5\" fill=\"none\" stroke-dasharray=\"4 3\" marker-end=\"url(#arrow2)\"/>"
            "<defs>"
            "<marker id=\"arrow\" markerWidth=\"8\" markerHeight=\"8\" refX=\"6\" refY=\"4\" orient=\"auto\">"
            "<path d=\"M0,0 L8,4 L0,8 Z\" fill=\"var(--accent)\"/></marker>"
            "<marker id=\"arrow2\" markerWidth=\"8\" markerHeight=\"8\" refX=\"6\" refY=\"4\" orient=\"auto\">"
            "<path d=\"M0,0 L8,4 L0,8 Z\" fill=\"var(--text-dim)\"/></marker>"
            "</defs></svg>"
        ),
        "quiz": [
            {
                "question": "Why is problem framing considered such an important first step?",
                "options": [
                    "It's a formality that doesn't really affect the outcome",
                    "Skipping it often leads to a technically impressive model that doesn't actually solve the real problem",
                    "It's where the model is actually trained",
                    "It only matters for very large companies",
                ],
                "correct_index": 1,
                "explanation": "Without clearly defining the problem and how success is measured upfront, a project can end up with a model that performs well by some technical measure but doesn't address what was actually needed.",
            },
            {
                "question": "What is \"model drift\"?",
                "options": [
                    "A bug that crashes the model immediately after deployment",
                    "A model's performance quietly degrading over time as real-world data shifts away from what it originally learned",
                    "The process of training a model for the first time",
                    "A technique for speeding up model training",
                ],
                "correct_index": 1,
                "explanation": "Model drift refers to performance degrading after deployment because the real world changes over time, moving away from the patterns the model originally learned during training, which is why ongoing monitoring matters.",
            },
        ],
    },
    {
        "order": 8,
        "title": "Ethics, Bias & Limitations of AI",
        "theory_text": (
            "AI systems can inherit and amplify biases from their training data, make "
            "decisions that are hard to explain, and in generative systems, confidently "
            "produce incorrect information."
        ),
        "explanation_text": (
            "An AI system learns from the data it's trained on, which means it can also "
            "learn and reproduce whatever biases exist in that data. A hiring model "
            "trained on a company's past hiring decisions, for example, can end up "
            "favoring the same kinds of candidates that were favored historically, even "
            "if that historical pattern reflected unfair bias rather than genuine merit. "
            "The model isn't intentionally biased in any human sense, it's simply "
            "reflecting patterns it found in its training data, which is exactly what "
            "makes this problem subtle and easy to miss.\n\n"
            "Explainability is another major limitation, especially for deep learning "
            "models. Unlike a symbolic, rule-based system where you can trace exactly "
            "which rule led to which conclusion, a complex neural network can arrive at "
            "a decision through a process that's extremely difficult for even its own "
            "creators to fully explain. This matters a great deal in situations like "
            "medical diagnosis or loan approval, where being able to explain a decision "
            "isn't just a nice-to-have, it's often a legal or ethical requirement.\n\n"
            "Generative AI systems, like large language models, introduce a further "
            "issue known as hallucination: confidently producing information that "
            "sounds plausible and is stated with total fluency, but is factually wrong. "
            "This happens because these models are fundamentally predicting likely "
            "sequences of words based on patterns, not verifying facts against a "
            "reliable source of truth, which is why their output always benefits from "
            "being checked, especially for anything consequential."
        ),
        "quiz": [
            {
                "question": "How can an AI system end up biased, even without anyone intending it to be?",
                "options": [
                    "AI systems choose their own values independently",
                    "By learning and reproducing patterns of bias that already existed in its training data",
                    "Bias only happens due to a coding mistake",
                    "It's impossible for an AI system to be biased",
                ],
                "correct_index": 1,
                "explanation": "A model learns whatever patterns exist in its training data, including unfair historical biases, and can reproduce them in its predictions without anyone explicitly programming that bias in.",
            },
            {
                "question": "What does \"hallucination\" mean in the context of a large language model?",
                "options": [
                    "The model refuses to answer a question",
                    "The model confidently produces fluent but factually incorrect information",
                    "The model crashes unexpectedly",
                    "The model only happens when the internet connection fails",
                ],
                "correct_index": 1,
                "explanation": "Hallucination refers to a generative model producing incorrect information stated with the same fluency and confidence as correct information, since it's predicting plausible text rather than verifying facts.",
            },
        ],
    },
    {
        "order": 9,
        "title": "Career Paths in AI",
        "theory_text": (
            "AI-related roles like AI Engineer, Machine Learning Engineer, GenAI "
            "Developer, and Data Scientist overlap significantly but tend to differ in "
            "their day-to-day focus."
        ),
        "explanation_text": (
            "A Data Scientist typically spends their time exploring data, finding "
            "patterns, and building models to answer specific business questions, with "
            "a strong emphasis on statistics and analysis. The outcome of their work is "
            "often an insight or a model prototype, which may or may not end up running "
            "in a live product.\n\n"
            "A Machine Learning Engineer picks up from there, focused on taking models "
            "and turning them into reliable, production-ready systems: writing solid "
            "code, building data pipelines, and making sure a model keeps performing "
            "well once it's actually serving real users at scale. This role leans more "
            "toward software engineering than the Data Scientist role does, while still "
            "requiring a solid understanding of how the underlying models work.\n\n"
            "An AI Engineer is a somewhat broader title that can overlap with both of "
            "the roles above, often focused on integrating AI capabilities, whether "
            "that's a traditional ML model or a large language model, into real "
            "applications and systems. A GenAI Developer narrows that further, "
            "specializing specifically in building with large language models and "
            "generative AI: designing prompts, building retrieval-augmented generation "
            "pipelines, and building agents, which is exactly the kind of work that "
            "sits at the intersection of the ML and DL fundamentals covered in these "
            "tracks and the practical API and framework skills covered elsewhere on "
            "this site.\n\n"
            "In practice, these titles vary quite a bit between companies, and the same "
            "job title can mean different things at different organizations. What "
            "matters more than memorizing exact definitions is understanding the "
            "underlying skill spread: research and analysis on one end, production "
            "software engineering on the other, and most real AI roles sitting "
            "somewhere in between, drawing on both."
        ),
        "quiz": [
            {
                "question": "What tends to distinguish a Machine Learning Engineer from a Data Scientist?",
                "options": [
                    "ML Engineers never touch data, only Data Scientists do",
                    "ML Engineers focus more on turning models into reliable, production-ready systems, leaning more toward software engineering",
                    "There is no real difference between the two roles",
                    "Data Scientists always outrank ML Engineers",
                ],
                "correct_index": 1,
                "explanation": "While both roles work with models, ML Engineers tend to focus more on production reliability, pipelines, and software engineering, while Data Scientists focus more on exploration, analysis, and insight.",
            },
            {
                "question": "What does a GenAI Developer typically specialize in?",
                "options": [
                    "Hardware manufacturing",
                    "Building with large language models and generative AI, like prompts, RAG pipelines, and agents",
                    "Only traditional statistical models",
                    "Database administration exclusively",
                ],
                "correct_index": 1,
                "explanation": "A GenAI Developer focuses specifically on generative AI and large language model work, a narrower specialization within the broader AI Engineer space.",
            },
        ],
    },
]
