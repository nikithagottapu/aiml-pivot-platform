"""Content for the Machine Learning (foundations) track.

Conceptual track, same style as content_ai.py: no live-code practice, inline
SVG diagrams where they genuinely help, quiz questions only test what that
topic's own content covered. Per explicit request, each algorithm gets its
own topic/page (its own heading) with real depth, rather than being grouped
into one long "algorithms" topic.
"""

ML_TOPICS_DATA = [
    {
        "order": 1,
        "title": "What is Machine Learning?",
        "theory_text": (
            "Machine Learning is the branch of AI where a system improves at a task by "
            "learning patterns from data, rather than being explicitly programmed with "
            "rules for every situation."
        ),
        "explanation_text": (
            "Imagine trying to write a program that decides whether an email is spam. "
            "With traditional programming, you'd sit down and write rules by hand: flag "
            "anything containing the word \"free,\" flag anything with too many "
            "exclamation marks, and so on. This works for a while, but spam keeps "
            "evolving, and you'll always be a step behind, patching in new rules as "
            "spammers find ways around the old ones.\n\n"
            "Machine Learning flips this approach. Instead of writing the rules "
            "yourself, you show the system thousands of emails that are already labeled "
            "as spam or not spam, and let it work out the patterns on its own. The "
            "output of this process isn't a program in the traditional sense, it's a "
            "model: a mathematical structure that has learned, from the examples it "
            "was shown, what tends to distinguish the two categories.\n\n"
            "This matters because it lets a system handle situations nobody explicitly "
            "anticipated. A spam filter built this way doesn't need a person to notice "
            "every new trick spammers invent; as long as it keeps seeing new labeled "
            "examples, it can adapt. That's the core idea behind every Machine Learning "
            "system you'll encounter: learn the pattern from data, rather than being "
            "told the pattern directly."
        ),
        "quiz": [
            {
                "question": "What fundamentally distinguishes Machine Learning from traditional, rule-based programming?",
                "options": [
                    "ML programs run faster",
                    "In ML, the system learns patterns from data instead of following rules a person wrote by hand",
                    "ML only works with images",
                    "ML programs don't require any data at all",
                ],
                "correct_index": 1,
                "explanation": "Traditional programming relies on explicitly written rules. Machine Learning instead learns patterns directly from labeled examples, producing a model rather than a hand-coded rule set.",
            },
            {
                "question": "What is the output of a Machine Learning training process typically called?",
                "options": ["A rule book", "A model", "A spam list", "A compiler"],
                "correct_index": 1,
                "explanation": "The result of training is called a model: a mathematical structure that has learned patterns from the data it was shown.",
            },
        ],
    },
    {
        "order": 2,
        "title": "Why Machine Learning Took Off",
        "theory_text": (
            "Machine Learning moved from a niche academic pursuit to the dominant AI "
            "approach because of three things converging at once: far more available "
            "data, much cheaper computing power, and genuine algorithmic improvements."
        ),
        "explanation_text": (
            "Machine Learning is not a new idea; many of its core techniques were "
            "developed decades ago. What changed, starting mainly in the 1990s and "
            "accelerating sharply after 2012, wasn't a single breakthrough but three "
            "trends reinforcing each other at the same time.\n\n"
            "First, the amount of digital data exploded. The internet, smartphones, and "
            "digitized records created enormous datasets of exactly the kind Machine "
            "Learning needs to find reliable patterns; a model trained on a few hundred "
            "examples behaves very differently from one trained on millions.\n\n"
            "Second, computing power became dramatically cheaper and more specialized. "
            "Graphics Processing Units, or GPUs, originally built to render video game "
            "graphics, turned out to be extremely well suited to the kind of repetitive "
            "mathematical calculations Machine Learning training requires, and made "
            "training far larger models practical in a reasonable amount of time.\n\n"
            "Third, researchers made genuine improvements to the algorithms and "
            "techniques themselves, finding better ways to train complex models "
            "reliably without them getting stuck or failing to improve. None of these "
            "three factors alone would have been enough to drive the progress we've "
            "seen; it was the combination of all three happening together that made "
            "modern Machine Learning possible."
        ),
        "quiz": [
            {
                "question": "What were the three main trends that drove Machine Learning's rise, according to this topic?",
                "options": [
                    "More data, cheaper and specialized computing power, and algorithmic improvements",
                    "A single breakthrough discovery in the 1990s",
                    "The invention of the internet alone",
                    "Government regulation requiring its use",
                ],
                "correct_index": 0,
                "explanation": "The rise of Machine Learning came from three converging factors: much larger available datasets, cheaper and more specialized computing power like GPUs, and genuine algorithmic improvements.",
            },
            {
                "question": "Why did GPUs turn out to be important for Machine Learning, despite being originally built for video games?",
                "options": [
                    "They are required to display a model's results on screen",
                    "They were well suited to the repetitive mathematical calculations Machine Learning training requires",
                    "They made internet connections faster",
                    "They replaced the need for data entirely",
                ],
                "correct_index": 1,
                "explanation": "GPUs are built to handle large amounts of repetitive mathematical computation efficiently, which happens to be exactly what training Machine Learning models requires, making large-scale training practical.",
            },
        ],
    },
    {
        "order": 3,
        "title": "Types of Machine Learning",
        "theory_text": (
            "Machine Learning is generally divided into three categories based on how "
            "the system learns: supervised learning, unsupervised learning, and "
            "reinforcement learning."
        ),
        "explanation_text": (
            "Supervised learning is the most common category, where the system learns "
            "from data that already comes with the correct answer attached, called a "
            "label. A model learning to recognize handwritten digits is shown thousands "
            "of images, each one labeled with the digit it represents, and it learns to "
            "map new, unseen images to the correct digit. The word \"supervised\" refers "
            "to this guidance: the correct answers supervise the learning process.\n\n"
            "Unsupervised learning works with data that has no labels at all. Instead "
            "of learning to predict a known answer, the system looks for structure or "
            "patterns hidden within the data itself. A common example is customer "
            "segmentation, where a system groups customers into clusters based on "
            "shared purchasing behavior, without ever being told in advance what those "
            "groups should be.\n\n"
            "Reinforcement learning takes a different approach entirely, based on trial "
            "and error. An agent takes actions within an environment and receives "
            "rewards or penalties based on the outcome, gradually learning which "
            "actions lead to better results over time. This is the approach behind "
            "systems that learn to play games at a superhuman level, or control a "
            "robot, by improving through repeated attempts rather than from a "
            "pre-labeled dataset, as illustrated in the diagram below.\n\n"
            "Most of what you'll encounter day to day, including the algorithms "
            "covered later in this track, falls under supervised or unsupervised "
            "learning, since reinforcement learning's trial-and-error setup requires "
            "an interactive environment that most practical business problems simply "
            "don't have."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 700 230\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"inherit\">"
            "<g font-size=\"13\" font-weight=\"700\" fill=\"var(--accent)\" text-anchor=\"middle\">"
            "<text x=\"115\" y=\"28\">Supervised</text>"
            "<text x=\"350\" y=\"28\">Unsupervised</text>"
            "<text x=\"585\" y=\"28\">Reinforcement</text>"
            "</g>"
            "<g stroke=\"var(--border-strong)\" stroke-width=\"1.5\" fill=\"var(--surface-muted)\">"
            "<rect x=\"20\" y=\"45\" width=\"190\" height=\"165\" rx=\"10\"/>"
            "<rect x=\"255\" y=\"45\" width=\"190\" height=\"165\" rx=\"10\"/>"
            "<rect x=\"490\" y=\"45\" width=\"190\" height=\"165\" rx=\"10\"/>"
            "</g>"
            "<g font-size=\"11.5\" fill=\"var(--text-dim)\" text-anchor=\"middle\">"
            "<text x=\"115\" y=\"75\">Labeled data</text>"
            "<circle cx=\"70\" cy=\"100\" r=\"5\" fill=\"var(--accent)\"/>"
            "<text x=\"70\" y=\"118\" font-size=\"10\">cat</text>"
            "<circle cx=\"115\" cy=\"100\" r=\"5\" fill=\"var(--success)\"/>"
            "<text x=\"115\" y=\"118\" font-size=\"10\">dog</text>"
            "<circle cx=\"160\" cy=\"100\" r=\"5\" fill=\"var(--accent)\"/>"
            "<text x=\"160\" y=\"118\" font-size=\"10\">cat</text>"
            "<text x=\"115\" y=\"155\">Learns to predict</text>"
            "<text x=\"115\" y=\"172\">known labels</text>"
            "<text x=\"350\" y=\"75\">Unlabeled data</text>"
            "<circle cx=\"310\" cy=\"110\" r=\"5\" fill=\"var(--text-dim)\"/>"
            "<circle cx=\"330\" cy=\"125\" r=\"5\" fill=\"var(--text-dim)\"/>"
            "<circle cx=\"390\" cy=\"105\" r=\"5\" fill=\"var(--text-dim)\"/>"
            "<circle cx=\"405\" cy=\"120\" r=\"5\" fill=\"var(--text-dim)\"/>"
            "<ellipse cx=\"320\" cy=\"117\" rx=\"25\" ry=\"18\" fill=\"none\" stroke=\"var(--accent)\" stroke-dasharray=\"3 2\"/>"
            "<ellipse cx=\"398\" cy=\"112\" rx=\"22\" ry=\"18\" fill=\"none\" stroke=\"var(--accent)\" stroke-dasharray=\"3 2\"/>"
            "<text x=\"350\" y=\"160\">Finds hidden</text>"
            "<text x=\"350\" y=\"177\">structure / groups</text>"
            "<text x=\"585\" y=\"80\">Agent &#8596; Environment</text>"
            "<circle cx=\"550\" cy=\"115\" r=\"18\" fill=\"var(--accent-dim)\" stroke=\"var(--accent)\"/>"
            "<text x=\"550\" y=\"119\" font-size=\"10\" fill=\"var(--accent)\">Agent</text>"
            "<rect x=\"600\" y=\"98\" width=\"60\" height=\"34\" rx=\"6\" fill=\"var(--surface)\" stroke=\"var(--border-strong)\"/>"
            "<text x=\"630\" y=\"119\" font-size=\"9.5\">Environment</text>"
            "<text x=\"585\" y=\"165\">Learns from</text>"
            "<text x=\"585\" y=\"182\">reward / penalty</text>"
            "</g></svg>"
        ),
        "quiz": [
            {
                "question": "What makes supervised learning \"supervised\"?",
                "options": [
                    "A human manually approves every prediction",
                    "The training data comes with correct answers (labels) that guide the learning process",
                    "It requires constant internet access",
                    "It only works with image data",
                ],
                "correct_index": 1,
                "explanation": "Supervised learning uses labeled data, where the correct answer is already attached to each example, and those labels supervise, or guide, the learning process.",
            },
            {
                "question": "How does reinforcement learning differ from supervised and unsupervised learning?",
                "options": [
                    "It doesn't involve any learning at all",
                    "It learns through trial and error, receiving rewards or penalties for actions taken in an environment",
                    "It only works with labeled data",
                    "It requires no computing power",
                ],
                "correct_index": 1,
                "explanation": "Reinforcement learning is based on an agent taking actions in an environment and learning from the resulting rewards or penalties, unlike supervised learning (labeled data) or unsupervised learning (finding structure in unlabeled data).",
            },
        ],
    },
    {
        "order": 4,
        "title": "The Machine Learning Workflow",
        "theory_text": (
            "Building a Machine Learning model typically follows a repeatable workflow: "
            "collecting and preparing data, choosing and training a model, evaluating "
            "it, and tuning it before it's ready to use."
        ),
        "explanation_text": (
            "The workflow starts with data collection and preparation, gathering "
            "relevant data and cleaning it up, since raw, real-world data is almost "
            "always incomplete or inconsistent in ways that need to be fixed before a "
            "model can learn from it well. This step also usually involves splitting "
            "the data into separate portions, which the next topic in this track "
            "covers in detail.\n\n"
            "Next comes model selection, choosing which type of algorithm is a "
            "reasonable fit for the problem at hand, whether that's predicting a "
            "number, sorting things into categories, or finding groupings. Training "
            "follows: feeding the prepared data into the chosen algorithm so it can "
            "learn the underlying patterns, adjusting its internal parameters as it "
            "goes.\n\n"
            "Once a model is trained, it needs to be evaluated: checking how well it "
            "actually performs, typically on data it hasn't seen during training, to "
            "get an honest sense of how it'll behave in the real world. Based on that "
            "evaluation, the model usually goes through a tuning step, adjusting "
            "settings to improve performance, before the cycle repeats.\n\n"
            "As the diagram below shows, this isn't a strictly one-way path. It's "
            "common to go back several steps if evaluation reveals a problem, perhaps "
            "the data needs more cleaning, or a different algorithm would fit better, "
            "making the overall process iterative rather than a single straight line "
            "from start to finish."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 680 150\" xmlns=\"http://www.w3.org/2000/svg\" font-size=\"12\">"
            "<g fill=\"var(--surface-muted)\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\">"
            "<rect x=\"10\" y=\"45\" width=\"130\" height=\"50\" rx=\"8\"/>"
            "<rect x=\"180\" y=\"45\" width=\"130\" height=\"50\" rx=\"8\"/>"
            "<rect x=\"350\" y=\"45\" width=\"130\" height=\"50\" rx=\"8\"/>"
            "<rect x=\"520\" y=\"45\" width=\"150\" height=\"50\" rx=\"8\"/>"
            "</g>"
            "<g fill=\"var(--text)\" text-anchor=\"middle\">"
            "<text x=\"75\" y=\"75\">Prepare Data</text>"
            "<text x=\"245\" y=\"75\">Train Model</text>"
            "<text x=\"415\" y=\"75\">Evaluate</text>"
            "<text x=\"595\" y=\"75\">Tune &amp; Repeat</text>"
            "</g>"
            "<g stroke=\"var(--accent)\" stroke-width=\"2\" fill=\"none\" marker-end=\"url(#arrowml)\">"
            "<line x1=\"140\" y1=\"70\" x2=\"178\" y2=\"70\"/>"
            "<line x1=\"310\" y1=\"70\" x2=\"348\" y2=\"70\"/>"
            "<line x1=\"480\" y1=\"70\" x2=\"518\" y2=\"70\"/>"
            "</g>"
            "<path d=\"M 595 97 C 595 135, 75 135, 75 97\" stroke=\"var(--text-dim)\" "
            "stroke-width=\"1.5\" fill=\"none\" stroke-dasharray=\"4 3\" marker-end=\"url(#arrowml2)\"/>"
            "<defs>"
            "<marker id=\"arrowml\" markerWidth=\"8\" markerHeight=\"8\" refX=\"6\" refY=\"4\" orient=\"auto\">"
            "<path d=\"M0,0 L8,4 L0,8 Z\" fill=\"var(--accent)\"/></marker>"
            "<marker id=\"arrowml2\" markerWidth=\"8\" markerHeight=\"8\" refX=\"6\" refY=\"4\" orient=\"auto\">"
            "<path d=\"M0,0 L8,4 L0,8 Z\" fill=\"var(--text-dim)\"/></marker>"
            "</defs></svg>"
        ),
        "quiz": [
            {
                "question": "Why is the Machine Learning workflow usually iterative rather than a single straight line?",
                "options": [
                    "Because evaluation can reveal problems that send the process back to an earlier step, like data preparation or model choice",
                    "Because every model must be trained exactly three times",
                    "Because it is purely a legal requirement",
                    "It is not iterative, it only ever runs once",
                ],
                "correct_index": 0,
                "explanation": "If evaluation shows poor performance, it's common to revisit earlier steps like data preparation or model selection, which is why the workflow loops rather than running straight through once.",
            },
            {
                "question": "What typically happens during the evaluation step of the ML workflow?",
                "options": [
                    "The model is deleted",
                    "The model's performance is checked, typically on data it hasn't seen during training",
                    "New data is collected for the first time",
                    "The algorithm type is chosen for the first time",
                ],
                "correct_index": 1,
                "explanation": "Evaluation checks how well the trained model performs, usually on unseen data, to get an honest sense of how it will behave in the real world.",
            },
        ],
    },
    {
        "order": 5,
        "title": "Training, Validation, and Test Data",
        "theory_text": (
            "A dataset is typically split into three parts before training: a training "
            "set the model learns from, a validation set used to tune it, and a test "
            "set used only once, at the end, to measure its real performance."
        ),
        "explanation_text": (
            "The training set is the largest portion of the data, and it's what the "
            "model actually learns from, adjusting its internal parameters to fit the "
            "patterns found within it. If this were the only data used, there'd be no "
            "honest way to know whether the model has genuinely learned a useful "
            "pattern or has simply memorized the specific examples it was shown.\n\n"
            "That's where the validation set comes in. It's a separate portion of data, "
            "held back from training, used to check the model's performance while "
            "still experimenting: comparing different algorithms, or adjusting "
            "settings, to see what actually improves results. Because the validation "
            "set gets used repeatedly during this tuning process, there's a subtle "
            "risk that the model ends up indirectly tailored to it too, just from all "
            "the decisions made based on how well it does there.\n\n"
            "That's why a third portion, the test set, is kept completely separate and "
            "untouched until the very end. It's used exactly once, after all tuning "
            "decisions are finalized, to get a final, honest measurement of how the "
            "model is likely to perform on data it's never influenced in any way. "
            "Using the test set more than once, or letting its results influence "
            "further tuning, defeats its entire purpose, since it stops being a fair "
            "measure of real-world performance.\n\n"
            "A typical split might allocate around 70 percent of the data to training, "
            "15 percent to validation, and 15 percent to testing, though the right "
            "proportions depend on how much data is available overall."
        ),
        "quiz": [
            {
                "question": "Why isn't it enough to train a model and then evaluate it on the same training data?",
                "options": [
                    "It's completely fine to do this",
                    "There would be no honest way to tell if the model learned a useful pattern or just memorized the training examples",
                    "Training data is always too small to evaluate on",
                    "Models cannot process their own training data again",
                ],
                "correct_index": 1,
                "explanation": "Evaluating on the same data used for training can't reveal whether a model generalizes to new data or has simply memorized what it already saw, so a separate set is needed for an honest check.",
            },
            {
                "question": "Why should the test set be used only once, at the very end?",
                "options": [
                    "Because using it repeatedly, or letting it influence tuning, would make it no longer a fair, independent measure of real-world performance",
                    "Test sets expire after one use for technical reasons",
                    "It's actually fine to use the test set throughout the tuning process",
                    "The test set is only needed for unsupervised learning",
                ],
                "correct_index": 0,
                "explanation": "The test set's value comes from being untouched by any tuning decisions; using it repeatedly or letting results guide further changes would compromise its role as an honest, final measurement.",
            },
        ],
    },
    {
        "order": 6,
        "title": "Regression vs Classification",
        "theory_text": (
            "Supervised learning problems split into two broad types based on what's "
            "being predicted: regression, which predicts a continuous number, and "
            "classification, which predicts a category from a fixed set of options."
        ),
        "explanation_text": (
            "Regression problems are about predicting a continuous number: a house "
            "price, a temperature, how many units will sell next month. There's no "
            "fixed set of possible answers, the prediction can fall anywhere on a "
            "continuous scale, and \"how close\" the prediction is to the true value "
            "matters, not just whether it's an exact match.\n\n"
            "Classification problems are about predicting which category something "
            "belongs to, out of a fixed, known set of options. Whether an email is "
            "spam or not spam is a classification problem with two possible "
            "categories, called binary classification. Deciding which of several "
            "species a flower belongs to, with more than two possible categories, is "
            "called multi-class classification. Unlike regression, there's no notion "
            "of a prediction being \"close\" to the right category, it's either correct "
            "or it isn't.\n\n"
            "This distinction matters because it decides which family of algorithms "
            "and which evaluation metrics are appropriate for a given problem. The "
            "next several topics walk through some of the most widely used algorithms "
            "for each type, starting with two of the simplest and most interpretable: "
            "linear regression for predicting numbers, and logistic regression for "
            "classifying into categories."
        ),
        "quiz": [
            {
                "question": "What is the key difference between a regression problem and a classification problem?",
                "options": [
                    "Regression predicts a continuous number, while classification predicts a category from a fixed set of options",
                    "Classification is always more accurate than regression",
                    "Regression only works with images",
                    "There is no real difference between them",
                ],
                "correct_index": 0,
                "explanation": "Regression problems predict continuous numeric values, like a price, while classification problems predict which category, out of a fixed set, an example belongs to.",
            },
            {
                "question": "What is \"binary classification\"?",
                "options": [
                    "Predicting a continuous number",
                    "A classification problem with exactly two possible categories",
                    "A classification problem with more than two possible categories",
                    "A regression problem involving only whole numbers",
                ],
                "correct_index": 1,
                "explanation": "Binary classification refers to classification problems with exactly two possible categories, like spam versus not spam, as opposed to multi-class classification, which has more than two.",
            },
        ],
    },
    {
        "order": 7,
        "title": "Linear Regression",
        "theory_text": (
            "Linear regression is one of the oldest and most interpretable algorithms "
            "for regression, working by finding the straight line, or flat plane in "
            "higher dimensions, that best fits the relationship between the inputs and "
            "the number being predicted."
        ),
        "explanation_text": (
            "At its simplest, with a single input variable, linear regression finds the "
            "straight line that best fits a scatter of points, the line that minimizes "
            "the overall distance between itself and every data point. Picture plotting "
            "house size against house price for a set of homes: linear regression finds "
            "the line through that scatter that best captures the general trend, "
            "letting you predict a price for a new house based on its size alone.\n\n"
            "With more than one input variable, say house size, number of bedrooms, "
            "and age of the house, the same idea extends to finding a flat plane (or, "
            "with even more inputs, a higher-dimensional equivalent) that best fits "
            "the relationship between all of those inputs together and the price. The "
            "underlying technique for finding this best fit is usually called least "
            "squares, which works by minimizing the sum of the squared differences "
            "between the predicted and actual values across all the training data.\n\n"
            "The biggest strength of linear regression is interpretability. Once "
            "trained, each input variable gets a weight, a number that tells you "
            "directly how much that input affects the prediction, holding everything "
            "else constant. This makes it easy to explain a prediction to a "
            "non-technical audience, which is part of why it remains popular in fields "
            "like economics and insurance where explainability matters as much as raw "
            "accuracy.\n\n"
            "Its main limitation is also tied to that same simplicity: linear "
            "regression assumes the relationship between the inputs and the output is "
            "genuinely a straight line (or flat plane). When the real relationship in "
            "the data curves or bends, linear regression systematically underfits it, "
            "a limitation covered in more detail later in this track."
        ),
        "quiz": [
            {
                "question": "What does linear regression actually find when fitting to data?",
                "options": [
                    "A set of if-then questions",
                    "The straight line (or flat plane, with more inputs) that best fits the relationship between the inputs and the predicted value",
                    "The most frequent category in the data",
                    "A grouping of similar data points",
                ],
                "correct_index": 1,
                "explanation": "Linear regression works by finding the best-fitting straight line or plane, typically using a technique called least squares, that minimizes the overall distance between the line and the actual data points.",
            },
            {
                "question": "What is the main strength of linear regression highlighted in this topic?",
                "options": [
                    "It can perfectly model any kind of relationship, no matter how complex",
                    "Interpretability: each input gets a weight that directly shows how much it affects the prediction",
                    "It requires no data at all to function",
                    "It never makes incorrect predictions",
                ],
                "correct_index": 1,
                "explanation": "Linear regression's weights are directly interpretable, showing exactly how much each input affects the prediction, which is why it remains popular where explainability matters.",
            },
        ],
    },
    {
        "order": 8,
        "title": "Logistic Regression",
        "theory_text": (
            "Logistic regression, despite the name, is used for classification rather "
            "than regression. It works similarly to linear regression but outputs a "
            "probability between 0 and 1, which is then used to decide which category "
            "an example belongs to."
        ),
        "explanation_text": (
            "Logistic regression starts from the same basic idea as linear regression, "
            "combining the input variables with learned weights, but instead of "
            "outputting that combination directly as a raw number, it passes the "
            "result through a mathematical function that squashes it into a value "
            "between 0 and 1. That output is interpreted as a probability: for spam "
            "detection, a value of 0.9 would mean the model is 90 percent confident "
            "the email is spam.\n\n"
            "A decision threshold, commonly 0.5, then converts that probability into "
            "an actual category: anything above the threshold gets classified as one "
            "category, anything below as the other. This threshold doesn't have to "
            "stay fixed at 0.5. For a problem like detecting a serious illness, it "
            "might be set lower, so the model flags more borderline cases as positive "
            "rather than risk missing a real case.\n\n"
            "Logistic regression remains extremely popular for binary classification "
            "problems because it shares linear regression's interpretability, you can "
            "still see how much each input pushes the prediction toward one category "
            "or the other, while also being fast to train and quick to make "
            "predictions with, even on fairly large datasets.\n\n"
            "Its limitation mirrors linear regression's as well: it works best when "
            "the categories can be reasonably separated by a straight-line-like "
            "boundary. When the true boundary between categories is more complex and "
            "curved, other algorithms, like decision trees or support vector "
            "machines, tend to perform better."
        ),
        "quiz": [
            {
                "question": "What does logistic regression actually output before a category is assigned?",
                "options": [
                    "A raw, unbounded number",
                    "A probability between 0 and 1",
                    "A cluster assignment",
                    "A decision tree",
                ],
                "correct_index": 1,
                "explanation": "Logistic regression outputs a probability between 0 and 1, which is then compared against a decision threshold, commonly 0.5, to assign a final category.",
            },
            {
                "question": "Why might the decision threshold for classifying a serious illness be set below the default 0.5?",
                "options": [
                    "To make the model train faster",
                    "To flag more borderline cases as positive, reducing the risk of missing a real case",
                    "Thresholds cannot be changed from 0.5",
                    "To reduce the amount of data needed",
                ],
                "correct_index": 1,
                "explanation": "Lowering the threshold makes the model more willing to classify borderline cases as positive, which is useful when missing an actual positive case (like a real illness) is especially costly.",
            },
        ],
    },
    {
        "order": 9,
        "title": "Decision Trees",
        "theory_text": (
            "A decision tree learns a series of if-then questions about the data, "
            "branching down step by step to a final prediction, which makes its "
            "reasoning easy for a person to trace and explain."
        ),
        "explanation_text": (
            "A decision tree starts at a single root question about the data, such as "
            "\"is the customer's age over 40?\" Based on the answer, the data splits "
            "into two branches, each of which can ask a further question, like "
            "\"has this customer made a purchase in the last 30 days?\" This branching "
            "continues until the tree reaches a leaf, a final node that makes the "
            "actual prediction, as shown in the simplified diagram below.\n\n"
            "During training, the algorithm chooses which question to ask at each "
            "branch by testing which possible question would do the best job of "
            "separating the data into cleanly distinct groups at that point, repeating "
            "this process down the tree. The technical details of how \"best\" is "
            "measured vary between implementations, but the underlying goal is always "
            "the same: pick splits that make each resulting group as internally "
            "consistent as possible.\n\n"
            "The biggest advantage of decision trees is interpretability of a very "
            "concrete kind: you can trace the exact sequence of questions that led to "
            "any specific prediction, which is valuable in settings like loan "
            "approval, where being able to explain a decision isn't optional. Decision "
            "trees also handle a mix of numeric and categorical inputs naturally, "
            "without needing much special preprocessing.\n\n"
            "Their main weakness is a strong tendency to overfit. Left unchecked, a "
            "tree can keep splitting until it's essentially memorized the training "
            "data, creating extremely specific branches that don't generalize to new "
            "examples. In practice, trees are usually limited in depth, or "
            "\"pruned\" back after being built, specifically to control this tendency, "
            "a balance explored further in the topic on overfitting later in this "
            "track."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 560 220\" xmlns=\"http://www.w3.org/2000/svg\" font-size=\"11.5\" font-family=\"inherit\">"
            "<g stroke=\"var(--border-strong)\" stroke-width=\"1.5\" fill=\"none\">"
            "<line x1=\"280\" y1=\"40\" x2=\"150\" y2=\"100\"/>"
            "<line x1=\"280\" y1=\"40\" x2=\"410\" y2=\"100\"/>"
            "<line x1=\"150\" y1=\"120\" x2=\"80\" y2=\"175\"/>"
            "<line x1=\"150\" y1=\"120\" x2=\"220\" y2=\"175\"/>"
            "</g>"
            "<g fill=\"var(--surface-muted)\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\">"
            "<rect x=\"205\" y=\"15\" width=\"150\" height=\"42\" rx=\"8\"/>"
            "<rect x=\"80\" y=\"78\" width=\"140\" height=\"42\" rx=\"8\"/>"
            "<rect x=\"50\" y=\"175\" width=\"90\" height=\"38\" rx=\"8\" fill=\"var(--accent)\" opacity=\"0.9\"/>"
            "<rect x=\"185\" y=\"175\" width=\"110\" height=\"38\" rx=\"8\" fill=\"var(--success-dim)\"/>"
            "<rect x=\"350\" y=\"78\" width=\"130\" height=\"42\" rx=\"8\" fill=\"var(--success-dim)\"/>"
            "</g>"
            "<g text-anchor=\"middle\" fill=\"var(--text)\">"
            "<text x=\"280\" y=\"40\">Age over 40?</text>"
            "<text x=\"150\" y=\"103\">Purchased in 30</text>"
            "<text x=\"150\" y=\"115\">days?</text>"
            "<text x=\"95\" y=\"198\" fill=\"white\">High risk</text>"
            "<text x=\"240\" y=\"198\">Low risk</text>"
            "<text x=\"415\" y=\"103\">Low risk</text>"
            "</g>"
            "<g text-anchor=\"middle\" font-size=\"10\" fill=\"var(--text-dim)\">"
            "<text x=\"195\" y=\"65\">yes</text><text x=\"365\" y=\"65\">no</text>"
            "<text x=\"95\" y=\"145\">yes</text><text x=\"205\" y=\"145\">no</text>"
            "</g></svg>"
        ),
        "quiz": [
            {
                "question": "What is a key advantage of decision trees over many other algorithms?",
                "options": [
                    "They never require any training data",
                    "You can trace the exact sequence of questions that led to any specific prediction",
                    "They are always the fastest algorithm available",
                    "They are immune to overfitting",
                ],
                "correct_index": 1,
                "explanation": "Decision trees produce a traceable series of if-then questions leading to a prediction, making them one of the more interpretable algorithms for explaining individual decisions.",
            },
            {
                "question": "What is the main weakness of decision trees discussed in this topic?",
                "options": [
                    "They cannot handle categorical inputs",
                    "A strong tendency to overfit if left unchecked, by splitting until the tree memorizes the training data",
                    "They require labeled data with probabilities attached",
                    "They can only make one prediction total",
                ],
                "correct_index": 1,
                "explanation": "Without limits on depth or pruning, decision trees can keep splitting until they essentially memorize the training data, creating overly specific branches that don't generalize well.",
            },
        ],
    },
    {
        "order": 10,
        "title": "Ensemble Methods: Random Forest and Gradient Boosting",
        "theory_text": (
            "An ensemble combines many individual models, often decision "
            "trees, into one, usually producing a more accurate and more "
            "reliable model than any single one of them on its own."
        ),
        "explanation_text": (
            "A single decision tree, as covered in the previous topic, tends "
            "to overfit easily and can be quite sensitive to small changes in "
            "the training data, a different random sample of the same data "
            "could produce a noticeably different tree. Ensemble methods "
            "address this not by building one perfect tree, but by building "
            "many imperfect ones and combining their predictions, since the "
            "individual trees' mistakes tend not to all line up in the same "
            "way.\n\n"
            "Random Forest is a bagging-based ensemble: it trains many "
            "decision trees, each on a different random sample of the "
            "training data, and each considering only a random subset of "
            "features at every split, which keeps the individual trees from "
            "all ending up too similar to each other. For a classification "
            "problem, the final prediction is simply whichever category the "
            "majority of trees voted for, and for regression, it's the "
            "average of all the trees' predictions. This averaging is what "
            "reduces overfitting, since any single tree's specific mistakes "
            "get smoothed out by the rest of the forest.\n\n"
            "Gradient Boosting takes a different approach: rather than "
            "training many trees independently and averaging them, it builds "
            "trees one at a time, in sequence, with each new tree trained "
            "specifically to correct the errors the previous trees made so "
            "far, rather than trying to solve the whole problem on its own. "
            "This sequential, error-correcting process tends to produce very "
            "high accuracy, often state-of-the-art on tabular data "
            "specifically, though it is more prone to overfitting than Random "
            "Forest if too many trees are added, and the trees must be built "
            "in order rather than in parallel, making it typically slower to "
            "train. XGBoost and LightGBM are two of the most widely used "
            "libraries implementing gradient boosting efficiently at scale.\n\n"
            "In practice, ensemble tree methods like these are often the "
            "first thing tried on a new tabular dataset, a spreadsheet-like "
            "dataset of rows and columns rather than images or text, since "
            "they tend to perform remarkably well with comparatively little "
            "tuning, which is exactly why they show up so often in real "
            "machine learning jobs and competitions involving this kind of "
            "data."
        ),
        "example_code": (
            "from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier\n"
            "from sklearn.model_selection import train_test_split\n\n"
            "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)\n\n"
            "# Bagging: many trees trained independently, predictions averaged/voted\n"
            "forest = RandomForestClassifier(n_estimators=100)\n"
            "forest.fit(X_train, y_train)\n"
            "print(forest.score(X_test, y_test))\n\n"
            "# Boosting: trees trained sequentially, each correcting the last\n"
            "boosted = GradientBoostingClassifier(n_estimators=100, learning_rate=0.1)\n"
            "boosted.fit(X_train, y_train)\n"
            "print(boosted.score(X_test, y_test))"
        ),
        "quiz": [
            {
                "question": "How does Random Forest reduce the overfitting a single decision tree is prone to?",
                "options": [
                    "By training only one very deep tree",
                    "By training many trees on different random samples and feature subsets, then averaging or voting across their predictions",
                    "By removing decision trees entirely and using a different algorithm",
                    "By using exactly the same tree trained twice",
                ],
                "correct_index": 1,
                "explanation": "Random Forest trains many trees, each on a different random sample of data and features, so that any individual tree's specific mistakes get smoothed out when their predictions are averaged or voted on together.",
            },
            {
                "question": "What is the key difference between how Random Forest and Gradient Boosting build their trees?",
                "options": [
                    "There is no real difference between them",
                    "Random Forest trains trees independently in parallel, while Gradient Boosting trains trees sequentially, each one correcting the errors of the previous trees",
                    "Gradient Boosting only ever uses a single tree",
                    "Random Forest trains trees sequentially, while Gradient Boosting trains them independently",
                ],
                "correct_index": 1,
                "explanation": "Random Forest's trees are trained independently and combined by averaging or voting, while Gradient Boosting builds trees one at a time in sequence, with each new tree specifically targeting the previous trees' errors.",
            },
        ],
    },
    {
        "order": 11,
        "title": "K-Nearest Neighbors (k-NN)",
        "theory_text": (
            "K-nearest neighbors classifies a new example by looking at the k most "
            "similar examples already seen in the training data, and going with "
            "whichever category is most common among them."
        ),
        "explanation_text": (
            "The intuition behind k-NN is about as simple as supervised learning gets: "
            "things that are similar tend to belong to the same category. To classify "
            "a new, unseen example, the algorithm measures its distance to every "
            "example in the training data, finds the k closest ones (where k is a "
            "number you choose, like 5), and assigns whichever category is most common "
            "among those neighbors.\n\n"
            "Unlike linear regression, logistic regression, or decision trees, k-NN "
            "has no real training phase in the traditional sense. There's no model "
            "being built or weights being learned ahead of time; all of the actual "
            "work happens at prediction time, when a new example needs to be "
            "classified and its distance to the existing data has to be calculated.\n\n"
            "Choosing the value of k matters quite a bit. A very small k, like 1, makes "
            "the model sensitive to noise, since a single unusual neighboring point can "
            "swing the prediction. A very large k smooths things out but can start "
            "ignoring genuinely meaningful local patterns in the data. Picking a good "
            "value of k is typically done using the validation set, trying different "
            "values and seeing which performs best.\n\n"
            "Because every prediction requires comparing against the entire training "
            "set, k-NN can become slow on very large datasets, and it's also sensitive "
            "to the scale of the input features. A feature measured in the thousands, "
            "like income, can end up dominating the distance calculation over a "
            "feature measured in single digits, like number of children, unless the "
            "data is rescaled first so that every feature contributes fairly."
        ),
        "quiz": [
            {
                "question": "What does k-nearest neighbors (k-NN) use to classify a new example?",
                "options": [
                    "A straight line fit to all the data in advance",
                    "The most common category among the k most similar examples already seen in the training data",
                    "A fixed set of if-then questions learned ahead of time",
                    "A random guess",
                ],
                "correct_index": 1,
                "explanation": "k-NN classifies a new example by looking at the k most similar existing examples and assigning whichever category is most common among them, without a traditional training phase.",
            },
            {
                "question": "Why does the scale of input features matter for k-NN?",
                "options": [
                    "It doesn't matter at all",
                    "A feature with much larger numeric values can dominate the distance calculation unless the data is rescaled",
                    "k-NN only works with features measured in the same units by definition",
                    "Scale only matters for linear regression, never for k-NN",
                ],
                "correct_index": 1,
                "explanation": "Since k-NN relies on distance calculations, a feature with a much larger numeric range can disproportionately dominate those distances unless the features are rescaled to comparable ranges first.",
            },
        ],
    },
    {
        "order": 12,
        "title": "Support Vector Machines (SVM)",
        "theory_text": (
            "Support vector machines classify data by finding the boundary that "
            "separates different categories with the widest possible margin between "
            "them, and can handle non-linear boundaries using a technique called the "
            "kernel trick."
        ),
        "explanation_text": (
            "Picture a scatter of two categories of points that can be separated by a "
            "straight line. There are actually many possible lines that would "
            "separate them correctly. A support vector machine specifically looks for "
            "the one that maximizes the margin, the distance between the boundary and "
            "the closest points from each category, called the support vectors, since "
            "they're the points that effectively define where the boundary gets "
            "drawn.\n\n"
            "Maximizing that margin, rather than settling for any line that happens to "
            "work, tends to produce a boundary that generalizes better to new data, "
            "since it isn't balanced precariously close to either category.\n\n"
            "Real data is rarely so neatly separable with a straight line, though. "
            "SVMs handle this using what's called the kernel trick: a mathematical "
            "technique that transforms the data into a higher-dimensional space where "
            "a straight-line boundary does become possible, even though the original "
            "boundary, mapped back into the original space, can end up curved or quite "
            "complex. This lets SVMs model relationships well beyond what a straight "
            "line could capture, without having to explicitly construct that "
            "higher-dimensional space by hand.\n\n"
            "SVMs tend to perform especially well on problems with a reasonably clear "
            "separation between categories and a moderate number of features relative "
            "to the amount of data available. Their main downsides are that they "
            "become computationally expensive to train as the dataset grows large, "
            "and that the resulting boundary, especially with the kernel trick "
            "involved, is considerably harder to interpret than something like a "
            "decision tree or logistic regression."
        ),
        "quiz": [
            {
                "question": "What is a support vector machine specifically trying to maximize when finding a boundary between categories?",
                "options": [
                    "The number of support vectors",
                    "The margin, the distance between the boundary and the closest points from each category",
                    "The total size of the training dataset",
                    "The number of input features",
                ],
                "correct_index": 1,
                "explanation": "SVMs look for the boundary that maximizes the margin between itself and the nearest points of each category, which tends to generalize better than a boundary squeezed close to either side.",
            },
            {
                "question": "What does the \"kernel trick\" allow a support vector machine to do?",
                "options": [
                    "Train without any data",
                    "Model non-linear boundaries by transforming data into a higher-dimensional space where a straight-line boundary becomes possible",
                    "Automatically label unlabeled data",
                    "Skip the need for a margin entirely",
                ],
                "correct_index": 1,
                "explanation": "The kernel trick transforms data into a higher-dimensional space so that a linear boundary there corresponds to a more complex, non-linear boundary back in the original space.",
            },
        ],
    },
    {
        "order": 13,
        "title": "K-Means Clustering",
        "theory_text": (
            "K-means is the most widely used clustering algorithm. You choose in "
            "advance how many groups, k, to find, and it repeatedly assigns points to "
            "their nearest cluster center and recalculates those centers until the "
            "groupings stabilize."
        ),
        "explanation_text": (
            "K-means starts by placing k cluster centers, sometimes called "
            "centroids, usually at random positions among the data. Every data point "
            "is then assigned to whichever centroid is closest to it, forming an "
            "initial, rough set of clusters. Each centroid is then recalculated as the "
            "average position of all the points currently assigned to it, which "
            "usually moves it somewhat.\n\n"
            "This two-step process, assign points to the nearest centroid, then "
            "recompute each centroid's position, repeats over and over. Each round "
            "tends to improve the groupings a little, and the algorithm stops once the "
            "assignments stop changing, meaning the clusters have stabilized, as "
            "illustrated in the diagram below.\n\n"
            "The main decision you have to make up front is choosing k, the number of "
            "clusters, since k-means itself has no built-in way to figure that out. A "
            "common approach, called the elbow method, involves running k-means with "
            "several different values of k and looking for the point where adding more "
            "clusters stops meaningfully improving how tightly grouped the clusters "
            "are.\n\n"
            "K-means is fast and scales well to large datasets, which is part of why "
            "it remains so popular for tasks like customer segmentation. Its main "
            "limitations are that it assumes clusters are roughly round and similarly "
            "sized, which doesn't hold for every real dataset, and that its results "
            "can vary depending on where the centroids happened to start out, which is "
            "why it's common practice to run it multiple times with different "
            "starting positions and keep the best result."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 500 220\" xmlns=\"http://www.w3.org/2000/svg\" font-size=\"11\">"
            "<rect x=\"10\" y=\"10\" width=\"480\" height=\"200\" rx=\"10\" fill=\"var(--surface-muted)\" stroke=\"var(--border)\"/>"
            "<g fill=\"var(--accent)\">"
            "<circle cx=\"100\" cy=\"60\" r=\"5\"/><circle cx=\"130\" cy=\"80\" r=\"5\"/>"
            "<circle cx=\"80\" cy=\"95\" r=\"5\"/><circle cx=\"115\" cy=\"50\" r=\"5\"/>"
            "<circle cx=\"150\" cy=\"65\" r=\"5\"/>"
            "</g>"
            "<g fill=\"var(--success)\">"
            "<circle cx=\"330\" cy=\"150\" r=\"5\"/><circle cx=\"360\" cy=\"170\" r=\"5\"/>"
            "<circle cx=\"310\" cy=\"175\" r=\"5\"/><circle cx=\"350\" cy=\"140\" r=\"5\"/>"
            "<circle cx=\"380\" cy=\"160\" r=\"5\"/>"
            "</g>"
            "<g stroke=\"var(--text)\" stroke-width=\"2.5\">"
            "<line x1=\"108\" y1=\"62\" x2=\"122\" y2=\"76\"/><line x1=\"122\" y1=\"62\" x2=\"108\" y2=\"76\"/>"
            "<line x1=\"348\" y1=\"155\" x2=\"362\" y2=\"169\"/><line x1=\"362\" y1=\"155\" x2=\"348\" y2=\"169\"/>"
            "</g>"
            "<g fill=\"var(--text-dim)\" text-anchor=\"middle\">"
            "<text x=\"115\" y=\"25\">Cluster 1</text>"
            "<text x=\"355\" y=\"130\">Cluster 2</text>"
            "<text x=\"250\" y=\"205\">&#10005; marks each cluster's centroid</text>"
            "</g></svg>"
        ),
        "quiz": [
            {
                "question": "What must you choose before running k-means clustering?",
                "options": [
                    "The exact labels for every data point",
                    "The number of clusters, k, that the algorithm should find",
                    "Nothing at all needs to be specified",
                    "The final position of every cluster center",
                ],
                "correct_index": 1,
                "explanation": "K-means requires you to choose the number of clusters, k, ahead of time, then it iteratively assigns points to the nearest cluster center and recalculates centers until the groupings stabilize.",
            },
            {
                "question": "Why is k-means commonly run multiple times with different starting centroid positions?",
                "options": [
                    "Because its results can vary depending on where the centroids started, so running it multiple times helps find the best result",
                    "Because the algorithm requires labeled data to work correctly",
                    "Because k-means cannot handle more than 5 data points",
                    "It is never run more than once in practice",
                ],
                "correct_index": 0,
                "explanation": "Since k-means' final clusters can depend on the random starting positions of the centroids, running it several times and keeping the best result helps avoid a poor outcome from an unlucky start.",
            },
        ],
    },
    {
        "order": 14,
        "title": "Hierarchical Clustering",
        "theory_text": (
            "Hierarchical clustering builds a tree of nested clusters, rather than a "
            "fixed number of flat groups, by progressively merging the closest pairs "
            "of data points or clusters together."
        ),
        "explanation_text": (
            "The most common form of hierarchical clustering, called agglomerative "
            "clustering, starts by treating every single data point as its own "
            "individual cluster. It then repeatedly finds the two closest clusters and "
            "merges them into one, shrinking the total number of clusters by one each "
            "time, and keeps repeating this merging process until everything has been "
            "combined into a single, all-encompassing cluster.\n\n"
            "The result of this process is usually visualized as a dendrogram, a "
            "tree-like diagram that shows the full history of every merge, from "
            "individual points at the bottom up to one combined cluster at the top. "
            "What makes this approach distinct from k-means is that you don't have to "
            "decide on a number of clusters before running it. Instead, you look at "
            "the dendrogram afterward and decide where to \"cut\" it, choosing a level "
            "that produces whatever number of groups makes sense for the problem.\n\n"
            "This flexibility is hierarchical clustering's main advantage: the same "
            "run of the algorithm can be cut at different levels to explore both "
            "broad, coarse groupings and finer, more detailed ones, without rerunning "
            "anything. It also doesn't assume clusters are round or evenly sized the "
            "way k-means does.\n\n"
            "The tradeoff is computational cost. Because it has to repeatedly compute "
            "distances between clusters as they merge, hierarchical clustering tends "
            "to be considerably slower than k-means on large datasets, which is why "
            "k-means is usually preferred when the dataset is large and speed "
            "matters, while hierarchical clustering is favored when the dataset is "
            "smaller and that cluster hierarchy itself is genuinely useful to see."
        ),
        "quiz": [
            {
                "question": "What is a key advantage of hierarchical clustering over k-means?",
                "options": [
                    "It is always faster than k-means on any dataset",
                    "It doesn't require choosing the number of clusters in advance, since you can cut the resulting dendrogram at whatever level you want",
                    "It requires labeled data to function",
                    "It can only ever produce exactly two clusters",
                ],
                "correct_index": 1,
                "explanation": "Hierarchical clustering builds a full hierarchy of nested clusters (a dendrogram), which can be cut at any level afterward to get the desired number of groups, unlike k-means, which needs k chosen upfront.",
            },
            {
                "question": "What is the main tradeoff of hierarchical clustering compared to k-means?",
                "options": [
                    "It tends to be considerably slower on large datasets due to repeatedly computing distances between merging clusters",
                    "It cannot be visualized in any way",
                    "It requires far less data than k-means",
                    "It can never be used for customer segmentation",
                ],
                "correct_index": 0,
                "explanation": "Hierarchical clustering's repeated merging process is computationally more expensive than k-means, making it slower on large datasets, which is why k-means is often preferred at scale.",
            },
        ],
    },
    {
        "order": 15,
        "title": "Principal Component Analysis (PCA)",
        "theory_text": (
            "Principal Component Analysis, or PCA, reduces a dataset's number of "
            "features while preserving as much of the meaningful variation in the "
            "data as possible, making it easier to visualize or process."
        ),
        "explanation_text": (
            "Real-world datasets often have dozens or even hundreds of features, "
            "which creates two practical problems: it's impossible to directly "
            "visualize data with more than three dimensions, and many algorithms "
            "slow down or perform worse as the number of features grows. PCA "
            "addresses both by finding a smaller set of new, combined features, "
            "called principal components, that capture most of the important "
            "patterns in the original data.\n\n"
            "Each principal component is a specific combination of the original "
            "features, chosen so that the first component captures as much of the "
            "data's overall variation as possible, the second component captures as "
            "much of the remaining variation as possible while being unrelated to the "
            "first, and so on. The diagram below illustrates the core idea in two "
            "dimensions: PCA finds the direction along which the data varies the "
            "most, and that direction becomes the first principal component.\n\n"
            "In practice, this means a dataset with a hundred original features might "
            "be reduced down to just the first 10 or 20 principal components while "
            "still retaining the large majority of the meaningful information, "
            "discarding mostly noise and redundancy. Those reduced features can then "
            "be fed into another algorithm, training it faster and sometimes even "
            "improving its performance by removing redundant or noisy information.\n\n"
            "PCA is also commonly used purely for visualization, reducing "
            "high-dimensional data down to two or three principal components so it "
            "can be plotted and inspected visually, which is often how patterns or "
            "unexpected groupings in complex data get noticed in the first place. The "
            "tradeoff is that principal components are combinations of the original "
            "features rather than the original features themselves, which makes them "
            "less directly interpretable than the data you started with."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 400 220\" xmlns=\"http://www.w3.org/2000/svg\" font-size=\"11\">"
            "<rect x=\"10\" y=\"10\" width=\"380\" height=\"180\" rx=\"10\" fill=\"var(--surface-muted)\" stroke=\"var(--border)\"/>"
            "<line x1=\"50\" y1=\"170\" x2=\"350\" y2=\"40\" stroke=\"var(--accent)\" stroke-width=\"2.5\"/>"
            "<g fill=\"var(--text-dim)\">"
            "<circle cx=\"90\" cy=\"140\" r=\"4\"/><circle cx=\"130\" cy=\"125\" r=\"4\"/>"
            "<circle cx=\"160\" cy=\"150\" r=\"4\"/><circle cx=\"200\" cy=\"100\" r=\"4\"/>"
            "<circle cx=\"230\" cy=\"90\" r=\"4\"/><circle cx=\"260\" cy=\"110\" r=\"4\"/>"
            "<circle cx=\"290\" cy=\"70\" r=\"4\"/><circle cx=\"310\" cy=\"60\" r=\"4\"/>"
            "</g>"
            "<g stroke=\"var(--border-strong)\" stroke-width=\"1\" stroke-dasharray=\"2 2\">"
            "<line x1=\"90\" y1=\"140\" x2=\"96\" y2=\"144\"/>"
            "<line x1=\"200\" y1=\"100\" x2=\"196\" y2=\"104\"/>"
            "<line x1=\"310\" y1=\"60\" x2=\"304\" y2=\"64\"/>"
            "</g>"
            "<text x=\"200\" y=\"205\" text-anchor=\"middle\" fill=\"var(--accent)\" font-weight=\"700\">First principal component (direction of most variation)</text>"
            "</svg>"
        ),
        "quiz": [
            {
                "question": "What problem does Principal Component Analysis (PCA) address?",
                "options": [
                    "It classifies emails as spam or not spam",
                    "It reduces a dataset's number of features while preserving most of the important variation, making data easier to visualize or process",
                    "It predicts a continuous numeric value",
                    "It requires labeled data to function",
                ],
                "correct_index": 1,
                "explanation": "PCA performs dimensionality reduction, finding a smaller set of combined features that retain most of the meaningful variation in the original, higher-dimensional data.",
            },
            {
                "question": "What is the main tradeoff of using PCA's principal components instead of the original features?",
                "options": [
                    "There is no tradeoff at all",
                    "Principal components are combinations of the original features, making them less directly interpretable",
                    "PCA always makes a dataset larger, not smaller",
                    "PCA can only be used for classification problems",
                ],
                "correct_index": 1,
                "explanation": "Since each principal component is a combination of the original features rather than a feature on its own, the reduced data becomes harder to interpret directly even as it becomes easier to process or visualize.",
            },
        ],
    },
    {
        "order": 16,
        "title": "Overfitting and Underfitting",
        "theory_text": (
            "Overfitting happens when a model learns the training data's noise and "
            "quirks too closely and fails to generalize, while underfitting happens "
            "when a model is too simple to capture the real pattern in the data at all."
        ),
        "explanation_text": (
            "A well-trained model needs to strike a balance. An overfit model performs "
            "excellently on the training data, sometimes nearly perfectly, but performs "
            "noticeably worse on new, unseen data. This happens when a model is "
            "complex enough to memorize specific quirks and noise in the training set, "
            "quirks that don't actually represent any genuine, repeatable pattern, "
            "rather than learning the broader trend that would actually generalize. "
            "Decision trees, left unchecked, are a classic example of a model prone to "
            "this.\n\n"
            "An underfit model has the opposite problem: it performs poorly even on "
            "the training data itself, because it's too simple to capture the real "
            "relationship in the data at all. Trying to fit a straight line, like "
            "linear regression would, to data that actually curves sharply is a "
            "classic example, the line is simply too limited a shape to represent "
            "what's actually going on.\n\n"
            "The diagram below illustrates this with the classic three-panel "
            "comparison: on the left, an underfit model whose prediction misses the "
            "pattern entirely; in the middle, a well-fit model that captures the "
            "genuine underlying trend; and on the right, an overfit model that bends "
            "itself around every single data point, including the noise.\n\n"
            "Striking the right balance is often called managing the "
            "bias-variance tradeoff: a model that's too simple has high bias, meaning "
            "it makes strong, often wrong, assumptions about the data's shape, while a "
            "model that's too complex has high variance, meaning its predictions "
            "would change drastically if trained on a slightly different sample of "
            "data. Techniques like gathering more training data, simplifying an overly "
            "complex model, or stopping training earlier are common ways to pull an "
            "overfit model back toward a better balance."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 700 220\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"inherit\">"
            "<g font-size=\"12\" font-weight=\"700\" text-anchor=\"middle\" fill=\"var(--text)\">"
            "<text x=\"115\" y=\"20\">Underfit</text>"
            "<text x=\"350\" y=\"20\">Good Fit</text>"
            "<text x=\"585\" y=\"20\">Overfit</text>"
            "</g>"
            "<g stroke=\"var(--border-strong)\" stroke-width=\"1.5\" fill=\"var(--surface-muted)\">"
            "<rect x=\"20\" y=\"35\" width=\"190\" height=\"165\" rx=\"10\"/>"
            "<rect x=\"255\" y=\"35\" width=\"190\" height=\"165\" rx=\"10\"/>"
            "<rect x=\"490\" y=\"35\" width=\"190\" height=\"165\" rx=\"10\"/>"
            "</g>"
            "<g fill=\"var(--accent)\">"
            "<circle cx=\"50\" cy=\"170\" r=\"3.5\"/><circle cx=\"75\" cy=\"130\" r=\"3.5\"/>"
            "<circle cx=\"100\" cy=\"160\" r=\"3.5\"/><circle cx=\"125\" cy=\"90\" r=\"3.5\"/>"
            "<circle cx=\"150\" cy=\"120\" r=\"3.5\"/><circle cx=\"175\" cy=\"70\" r=\"3.5\"/>"
            "<circle cx=\"285\" cy=\"170\" r=\"3.5\"/><circle cx=\"310\" cy=\"130\" r=\"3.5\"/>"
            "<circle cx=\"335\" cy=\"160\" r=\"3.5\"/><circle cx=\"360\" cy=\"90\" r=\"3.5\"/>"
            "<circle cx=\"385\" cy=\"120\" r=\"3.5\"/><circle cx=\"410\" cy=\"70\" r=\"3.5\"/>"
            "<circle cx=\"520\" cy=\"170\" r=\"3.5\"/><circle cx=\"545\" cy=\"130\" r=\"3.5\"/>"
            "<circle cx=\"570\" cy=\"160\" r=\"3.5\"/><circle cx=\"595\" cy=\"90\" r=\"3.5\"/>"
            "<circle cx=\"620\" cy=\"120\" r=\"3.5\"/><circle cx=\"645\" cy=\"70\" r=\"3.5\"/>"
            "</g>"
            "<path d=\"M 45 140 L 180 110\" stroke=\"var(--danger)\" stroke-width=\"2.5\" fill=\"none\"/>"
            "<path d=\"M 280 150 C 320 90, 370 150, 415 85\" stroke=\"var(--success)\" stroke-width=\"2.5\" fill=\"none\"/>"
            "<path d=\"M 515 172 C 530 128, 545 172, 568 88 C 575 65, 590 155, 600 92 C 610 65, 630 125, 650 72\" "
            "stroke=\"var(--danger)\" stroke-width=\"2\" fill=\"none\"/>"
            "</svg>"
        ),
        "quiz": [
            {
                "question": "What is the hallmark sign of an overfit model?",
                "options": [
                    "It performs poorly on both training and new data",
                    "It performs excellently on training data but noticeably worse on new, unseen data",
                    "It can only make one type of prediction",
                    "It takes no time at all to train",
                ],
                "correct_index": 1,
                "explanation": "Overfitting means the model has learned the training data's quirks and noise too closely, giving strong training performance that doesn't carry over to new, unseen data.",
            },
            {
                "question": "What does \"high bias\" refer to in the bias-variance tradeoff?",
                "options": [
                    "A model making strong, often wrong, assumptions about the data's shape because it's too simple, leading to underfitting",
                    "A model being politically biased",
                    "A model that perfectly memorizes the training data",
                    "A dataset containing unfair labels",
                ],
                "correct_index": 0,
                "explanation": "High bias describes a model that is too simple to capture the real pattern in the data, making strong assumptions that lead to underfitting.",
            },
        ],
    },
    {
        "order": 17,
        "title": "Evaluating a Model's Performance",
        "theory_text": (
            "Different metrics are used to judge how well a model is performing, and "
            "the right one depends on the problem: accuracy, precision, and recall are "
            "common for classification, while error-based metrics are used for "
            "regression."
        ),
        "explanation_text": (
            "Accuracy, the simplest classification metric, is just the percentage of "
            "predictions the model got right. It's intuitive, but it can be "
            "misleading when categories are imbalanced. Consider a model that detects "
            "a rare disease affecting 1 percent of patients, a model that always "
            "predicts \"no disease\" would be 99 percent accurate while being "
            "completely useless, since it would miss every single actual case.\n\n"
            "This is why precision and recall are often used alongside, or instead of, "
            "accuracy. Precision answers the question: of everything the model flagged "
            "as positive, how many actually were? Recall answers a different question: "
            "of everything that was actually positive, how many did the model "
            "correctly catch? In the disease detection example, a model needs high "
            "recall to avoid missing real cases, even if that means accepting lower "
            "precision, more false alarms, along the way. The right balance between "
            "the two depends entirely on which type of mistake is more costly for the "
            "specific problem at hand. The F1 score combines precision and recall "
            "into a single number, specifically their harmonic mean, which is useful "
            "when a single summary metric is needed and neither precision nor recall "
            "alone should be allowed to dominate the picture.\n\n"
            "For regression problems, where the prediction is a number rather than a "
            "category, different metrics are used, typically based on how far off the "
            "predictions were from the actual values. Mean Absolute Error averages the "
            "size of the prediction errors, treating every mistake proportionally, "
            "while Mean Squared Error squares the errors before averaging them, which "
            "punishes larger mistakes more heavily than smaller ones.\n\n"
            "A single train/validation/test split, covered earlier in this track, "
            "gives one estimate of how well a model performs, but that estimate "
            "depends partly on which specific rows happened to land in the validation "
            "set, a different random split could give a noticeably different score. "
            "K-fold cross-validation addresses this by splitting the training data "
            "into k equal parts, called folds, then training and evaluating the model "
            "k separate times, each time using a different fold as the validation set "
            "and the remaining folds for training. Averaging the resulting k scores "
            "gives a far more reliable estimate of how the model actually performs "
            "than any single split alone, since it isn't dependent on one particular, "
            "potentially lucky or unlucky, way of dividing the data.\n\n"
            "No single metric tells the whole story on its own, which is why in "
            "practice a model is usually judged against several of these measures "
            "together, chosen based on which kinds of mistakes matter most for the "
            "specific problem being solved."
        ),
        "quiz": [
            {
                "question": "Why can accuracy alone be a misleading metric for a classification problem?",
                "options": [
                    "Accuracy is never a valid metric to use",
                    "With imbalanced categories, a model that ignores the rare category entirely can still score a high accuracy while being practically useless",
                    "Accuracy can only be calculated for regression problems",
                    "Accuracy always equals 100 percent regardless of performance",
                ],
                "correct_index": 1,
                "explanation": "When one category is rare, a model can achieve high accuracy just by always predicting the common category, while completely failing at the task that actually mattered, like catching rare disease cases.",
            },
            {
                "question": "What does \"recall\" measure?",
                "options": [
                    "Of everything that was actually positive, how many did the model correctly catch",
                    "Of everything the model flagged as positive, how many actually were positive",
                    "The total number of predictions a model makes per second",
                    "The size of the training dataset",
                ],
                "correct_index": 0,
                "explanation": "Recall measures how many of the actual positive cases the model successfully identified, which matters most when missing a real case is especially costly.",
            },
            {
                "question": "What problem does k-fold cross-validation address compared to a single train/validation/test split?",
                "options": [
                    "It eliminates the need to ever evaluate a model at all",
                    "A single split's score depends partly on which specific rows happened to land in the validation set; averaging scores across k different splits gives a more reliable estimate",
                    "It only works for regression problems, never classification",
                    "It replaces the need for a test set entirely",
                ],
                "correct_index": 1,
                "explanation": "K-fold cross-validation trains and evaluates the model k times, each with a different fold held out as validation, and averaging those k scores reduces the dependence on any one particular, potentially unrepresentative, split of the data.",
            },
        ],
    },
]
