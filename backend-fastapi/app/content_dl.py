"""Content for the Deep Learning (foundations) track.

Conceptual track, same style as content_ai.py / content_ml.py: no live-code
practice, inline SVG diagrams where they genuinely help, quiz questions only
test what that topic's own content covered. Each major idea (a layer type, a
training concept) gets its own topic/page rather than being bundled together.
"""

DL_TOPICS_DATA = [
    {
        "order": 1,
        "title": "What is Deep Learning?",
        "theory_text": (
            "Deep Learning is the subset of Machine Learning that uses neural "
            "networks with many layers to automatically learn increasingly complex "
            "patterns directly from raw data."
        ),
        "explanation_text": (
            "Traditional Machine Learning algorithms, like the ones covered in the "
            "Machine Learning track, usually depend on a person first deciding which "
            "features of the data actually matter. To classify images of cats and "
            "dogs with a traditional algorithm, someone would have to manually design "
            "features like edge patterns or color histograms for the algorithm to "
            "work from, a process called feature engineering.\n\n"
            "Deep Learning removes that manual step. A deep neural network is given "
            "the raw data directly, raw pixel values for an image, for instance, and "
            "it learns the useful features on its own as part of training, with "
            "earlier layers learning simple patterns like edges and later layers "
            "combining those into increasingly complex and abstract concepts.\n\n"
            "The word \"deep\" refers specifically to the number of layers stacked "
            "between the input and the output. A network with just one or two layers "
            "is considered shallow, while a modern deep network can have dozens or "
            "even hundreds of layers, each one building on the patterns the previous "
            "layer extracted.\n\n"
            "This ability to learn its own features directly from raw data, rather "
            "than relying on a person to hand-design them, is what has made Deep "
            "Learning so effective on complex, unstructured data like images, audio, "
            "and text, the exact kinds of data traditional Machine Learning "
            "algorithms have always struggled with."
        ),
        "quiz": [
            {
                "question": "What key manual step does Deep Learning remove, compared to traditional Machine Learning?",
                "options": [
                    "The need for any data at all",
                    "Feature engineering, manually designing which features of the data matter",
                    "The need for a computer",
                    "The need to ever evaluate the model",
                ],
                "correct_index": 1,
                "explanation": "Deep Learning learns useful features directly from raw data during training, removing the need for a person to manually design features beforehand, unlike many traditional ML algorithms.",
            },
            {
                "question": "What does the word \"deep\" refer to in Deep Learning?",
                "options": [
                    "How much data the model requires",
                    "The number of layers stacked between a network's input and output",
                    "How accurate the model is",
                    "The programming language used to build it",
                ],
                "correct_index": 1,
                "explanation": "\"Deep\" refers to having many layers stacked between the input and output, with each layer building on the patterns extracted by the one before it.",
            },
        ],
    },
    {
        "order": 2,
        "title": "Why Deep Learning Needs More Data and Compute",
        "theory_text": (
            "Deep neural networks typically have far more internal parameters than "
            "traditional Machine Learning models, which means they generally need "
            "much larger datasets and significantly more computational power to "
            "train effectively."
        ),
        "explanation_text": (
            "A deep network's parameters are the weights and biases it learns during "
            "training, and modern deep networks can have millions or even billions of "
            "them. All that capacity is what lets a deep network represent extremely "
            "complex patterns, but it comes with a cost: a model with that many "
            "parameters needs a correspondingly large amount of data to learn "
            "genuinely useful patterns from, rather than simply memorizing a smaller "
            "training set, which would be a severe case of the overfitting covered in "
            "the Machine Learning track.\n\n"
            "Training is also far more computationally demanding. Every training step "
            "involves passing data through every layer of the network and then "
            "calculating how to adjust every single parameter, a huge number of "
            "repeated mathematical calculations. Doing this on a regular computer "
            "processor would take an impractically long time for any network of "
            "meaningful size.\n\n"
            "This is why GPUs, and more specialized chips called TPUs, have become so "
            "central to Deep Learning. Both are built to perform huge numbers of "
            "simple mathematical operations in parallel, which fits naturally with "
            "how neural network training works, cutting training time down from what "
            "would be months on a regular processor to hours or days.\n\n"
            "Even with the right hardware, training a large, modern deep network can "
            "still take days or weeks and a meaningful amount of computing resources, "
            "which is part of why so much of today's Deep Learning progress has come "
            "from organizations with access to large-scale computing infrastructure."
        ),
        "quiz": [
            {
                "question": "Why do deep neural networks typically require much larger datasets than simpler models?",
                "options": [
                    "Because they have far more parameters, and without enough data they risk memorizing the training set instead of learning genuine patterns",
                    "Because larger datasets make models train faster",
                    "Deep networks actually require less data than traditional ML models",
                    "Data size has no relationship to the number of parameters",
                ],
                "correct_index": 0,
                "explanation": "A model's large number of parameters gives it the capacity to represent complex patterns, but also the capacity to overfit on too little data, which is why large datasets are generally needed.",
            },
            {
                "question": "Why are GPUs and TPUs so important for training deep neural networks?",
                "options": [
                    "They are required to store the data",
                    "They are built to perform huge numbers of simple mathematical operations in parallel, which matches how neural network training works",
                    "They make the network's predictions more accurate automatically",
                    "They eliminate the need for training data entirely",
                ],
                "correct_index": 1,
                "explanation": "GPUs and TPUs are designed for massive parallel computation, which dramatically speeds up the repeated calculations involved in training a deep network compared to a regular processor.",
            },
        ],
    },
    {
        "order": 3,
        "title": "Neurons and the Perceptron",
        "theory_text": (
            "The basic building block of a neural network is an artificial neuron, "
            "often called a perceptron, which takes in several inputs, combines them "
            "using learned weights, and passes the result through an activation "
            "function to produce an output."
        ),
        "explanation_text": (
            "A perceptron works in three steps. First, it takes in a set of inputs, "
            "each one multiplied by its own weight, a number that reflects how "
            "important that particular input is. Second, it adds up all of those "
            "weighted inputs together, along with one extra value called a bias, "
            "which shifts the result up or down independent of the inputs themselves. "
            "Third, that combined sum is passed through an activation function, which "
            "decides the neuron's final output, as shown in the diagram below.\n\n"
            "The weights and bias are exactly what gets adjusted during training. "
            "Initially, they're usually set to small random values, and the network "
            "has no useful behavior at all. As training proceeds, through the process "
            "covered later in this track, those weights and the bias are gradually "
            "nudged toward values that make the neuron's output, and ultimately the "
            "whole network's output, increasingly accurate.\n\n"
            "A single perceptron on its own can only learn fairly simple patterns, "
            "specifically ones where the categories involved can be separated by a "
            "straight line, similar to the limitation covered for linear and logistic "
            "regression in the Machine Learning track. The real power of Deep "
            "Learning comes from connecting many of these simple units together into "
            "layers, which the next topic covers."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 500 220\" xmlns=\"http://www.w3.org/2000/svg\" font-size=\"12\">"
            "<g fill=\"var(--text)\">"
            "<circle cx=\"50\" cy=\"50\" r=\"6\" fill=\"var(--accent)\"/><text x=\"25\" y=\"54\">x1</text>"
            "<circle cx=\"50\" cy=\"110\" r=\"6\" fill=\"var(--accent)\"/><text x=\"25\" y=\"114\">x2</text>"
            "<circle cx=\"50\" cy=\"170\" r=\"6\" fill=\"var(--accent)\"/><text x=\"25\" y=\"174\">x3</text>"
            "</g>"
            "<g stroke=\"var(--border-strong)\" stroke-width=\"1.5\">"
            "<line x1=\"56\" y1=\"50\" x2=\"210\" y2=\"110\"/>"
            "<line x1=\"56\" y1=\"110\" x2=\"210\" y2=\"110\"/>"
            "<line x1=\"56\" y1=\"170\" x2=\"210\" y2=\"110\"/>"
            "</g>"
            "<g fill=\"var(--text-dim)\" font-size=\"10.5\">"
            "<text x=\"110\" y=\"68\">w1</text><text x=\"110\" y=\"105\">w2</text><text x=\"110\" y=\"148\">w3</text>"
            "</g>"
            "<circle cx=\"230\" cy=\"110\" r=\"28\" fill=\"var(--accent-dim)\" stroke=\"var(--accent)\" stroke-width=\"2\"/>"
            "<text x=\"230\" y=\"107\" text-anchor=\"middle\" font-size=\"10.5\" fill=\"var(--accent)\">sum</text>"
            "<text x=\"230\" y=\"120\" text-anchor=\"middle\" font-size=\"9\" fill=\"var(--accent)\">+ bias</text>"
            "<line x1=\"258\" y1=\"110\" x2=\"330\" y2=\"110\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\"/>"
            "<rect x=\"330\" y=\"85\" width=\"90\" height=\"50\" rx=\"8\" fill=\"var(--surface-muted)\" stroke=\"var(--border-strong)\"/>"
            "<text x=\"375\" y=\"114\" text-anchor=\"middle\" font-size=\"10.5\">Activation</text>"
            "<line x1=\"420\" y1=\"110\" x2=\"470\" y2=\"110\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\"/>"
            "<text x=\"478\" y=\"114\" font-size=\"12\">output</text>"
            "</svg>"
        ),
        "quiz": [
            {
                "question": "What are the three steps a perceptron performs to produce an output?",
                "options": [
                    "Multiply inputs by weights and add a bias, sum the results, then pass the sum through an activation function",
                    "Store the inputs, delete them, then output zero",
                    "Only multiply the inputs together without any weights",
                    "Randomly pick one of the inputs as the output",
                ],
                "correct_index": 0,
                "explanation": "A perceptron multiplies each input by its weight, sums those weighted inputs together with a bias, and passes the result through an activation function to produce its final output.",
            },
            {
                "question": "What gets adjusted during a neural network's training process?",
                "options": [
                    "The number of inputs only",
                    "The weights and biases",
                    "The activation function's name",
                    "Nothing changes during training",
                ],
                "correct_index": 1,
                "explanation": "Training gradually adjusts a network's weights and biases, starting from small random values, so that its outputs become increasingly accurate.",
            },
        ],
    },
    {
        "order": 4,
        "title": "Neural Network Architecture",
        "theory_text": (
            "A neural network is organized into layers of neurons: an input layer "
            "that receives the data, one or more hidden layers that process it, and "
            "an output layer that produces the final prediction."
        ),
        "explanation_text": (
            "The input layer doesn't perform any computation itself, it simply holds "
            "the raw input values, one neuron for each feature in the data. For an "
            "image, this might be one input neuron per pixel; for a simpler dataset, "
            "one input neuron per column of data.\n\n"
            "Between the input and output sit the hidden layers, so called because "
            "their values aren't directly observed, they exist purely to transform "
            "the data step by step. In the most common architecture, called a fully "
            "connected or dense network, every neuron in one layer is connected to "
            "every neuron in the next layer, with its own weight on each of those "
            "connections, as the diagram below shows. The number of hidden layers, "
            "and the number of neurons within each one, are choices made by whoever "
            "designs the network, and this is exactly what \"deep\" refers to, more "
            "hidden layers stacked between input and output.\n\n"
            "The output layer produces the network's final prediction, and its shape "
            "depends on the task. A network predicting a single number has one output "
            "neuron. A network classifying images into 10 categories typically has 10 "
            "output neurons, one per category, each representing a score or "
            "probability for that category.\n\n"
            "Data flows through this structure from input to output in a process "
            "called forward propagation, covered in detail shortly, with each layer's "
            "output becoming the next layer's input."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 480 220\" xmlns=\"http://www.w3.org/2000/svg\" font-size=\"11\">"
            "<g stroke=\"var(--border)\" stroke-width=\"1\">"
            "<g id=\"edges\"></g>"
            "</g>"
            "<g stroke=\"var(--border)\" stroke-width=\"1\">"
            "<line x1=\"70\" y1=\"50\" x2=\"190\" y2=\"40\"/><line x1=\"70\" y1=\"50\" x2=\"190\" y2=\"100\"/>"
            "<line x1=\"70\" y1=\"50\" x2=\"190\" y2=\"160\"/>"
            "<line x1=\"70\" y1=\"110\" x2=\"190\" y2=\"40\"/><line x1=\"70\" y1=\"110\" x2=\"190\" y2=\"100\"/>"
            "<line x1=\"70\" y1=\"110\" x2=\"190\" y2=\"160\"/>"
            "<line x1=\"70\" y1=\"170\" x2=\"190\" y2=\"40\"/><line x1=\"70\" y1=\"170\" x2=\"190\" y2=\"100\"/>"
            "<line x1=\"70\" y1=\"170\" x2=\"190\" y2=\"160\"/>"
            "<line x1=\"190\" y1=\"40\" x2=\"310\" y2=\"70\"/><line x1=\"190\" y1=\"40\" x2=\"310\" y2=\"130\"/>"
            "<line x1=\"190\" y1=\"100\" x2=\"310\" y2=\"70\"/><line x1=\"190\" y1=\"100\" x2=\"310\" y2=\"130\"/>"
            "<line x1=\"190\" y1=\"160\" x2=\"310\" y2=\"70\"/><line x1=\"190\" y1=\"160\" x2=\"310\" y2=\"130\"/>"
            "<line x1=\"310\" y1=\"70\" x2=\"410\" y2=\"100\"/><line x1=\"310\" y1=\"130\" x2=\"410\" y2=\"100\"/>"
            "</g>"
            "<g fill=\"var(--accent)\">"
            "<circle cx=\"70\" cy=\"50\" r=\"9\"/><circle cx=\"70\" cy=\"110\" r=\"9\"/><circle cx=\"70\" cy=\"170\" r=\"9\"/>"
            "</g>"
            "<g fill=\"var(--text-dim)\">"
            "<circle cx=\"190\" cy=\"40\" r=\"9\"/><circle cx=\"190\" cy=\"100\" r=\"9\"/><circle cx=\"190\" cy=\"160\" r=\"9\"/>"
            "<circle cx=\"310\" cy=\"70\" r=\"9\"/><circle cx=\"310\" cy=\"130\" r=\"9\"/>"
            "</g>"
            "<circle cx=\"410\" cy=\"100\" r=\"9\" fill=\"var(--success)\"/>"
            "<g text-anchor=\"middle\" fill=\"var(--text)\" font-weight=\"700\">"
            "<text x=\"70\" y=\"205\">Input</text>"
            "<text x=\"250\" y=\"205\">Hidden Layers</text>"
            "<text x=\"410\" y=\"205\">Output</text>"
            "</g></svg>"
        ),
        "quiz": [
            {
                "question": "What is the role of a neural network's hidden layers?",
                "options": [
                    "They hold the raw, unprocessed input data",
                    "They sit between the input and output, transforming the data step by step",
                    "They are only used after the network finishes training",
                    "They determine the network's name",
                ],
                "correct_index": 1,
                "explanation": "Hidden layers process and transform the data between the input and output layers, with more hidden layers being exactly what \"deep\" in Deep Learning refers to.",
            },
            {
                "question": "In a fully connected (dense) network, how are neurons in adjacent layers connected?",
                "options": [
                    "Each neuron connects to only one neuron in the next layer",
                    "Every neuron in one layer connects to every neuron in the next layer, each with its own weight",
                    "Neurons in adjacent layers are not connected at all",
                    "Only the output layer has any connections",
                ],
                "correct_index": 1,
                "explanation": "In a fully connected network, every neuron in a layer connects to every neuron in the next layer, with an individual weight on each connection.",
            },
        ],
    },
    {
        "order": 5,
        "title": "Activation Functions",
        "theory_text": (
            "Activation functions introduce non-linearity into a neural network, "
            "which is what allows it to learn complex patterns rather than being "
            "limited to relationships a straight line could represent."
        ),
        "explanation_text": (
            "Without an activation function, stacking multiple layers wouldn't "
            "actually add any real power. Combining several purely linear operations "
            "in a row still produces something mathematically equivalent to a single "
            "linear operation, no matter how many layers you stack. Activation "
            "functions break this by introducing a non-linear step after each "
            "layer's weighted sum, which is what lets a deep network represent "
            "far more complex relationships than linear regression ever could.\n\n"
            "Sigmoid was one of the earliest popular activation functions, squashing "
            "any input into a value between 0 and 1, which made it a natural choice "
            "for output layers in binary classification, similar to how logistic "
            "regression works. It's less commonly used in hidden layers today "
            "because, for very large or very small inputs, its gradient becomes "
            "extremely small, a problem called the vanishing gradient, which slows "
            "down or stalls training in deep networks.\n\n"
            "ReLU, short for Rectified Linear Unit, has become the default choice for "
            "hidden layers in most modern networks. It's strikingly simple: it "
            "outputs the input directly if it's positive, and zero otherwise. This "
            "simplicity makes it fast to compute and largely avoids the vanishing "
            "gradient problem for positive inputs, though a neuron can occasionally "
            "get stuck always outputting zero, a problem known as a \"dying ReLU.\"\n\n"
            "Softmax is used specifically in the output layer for multi-class "
            "classification problems. It converts a layer's raw output values into a "
            "set of probabilities that all add up to 1, one probability per possible "
            "category, making it directly interpretable as the network's confidence "
            "across every possible class."
        ),
        "quiz": [
            {
                "question": "Why are activation functions necessary in a neural network?",
                "options": [
                    "They make the network train faster regardless of architecture",
                    "Without them, stacking multiple layers would still behave like a single linear operation, unable to learn complex patterns",
                    "They are only needed for the input layer",
                    "They replace the need for weights entirely",
                ],
                "correct_index": 1,
                "explanation": "Without a non-linear activation function after each layer, any number of stacked layers would collapse mathematically into an equivalent single linear operation, limiting what the network could learn.",
            },
            {
                "question": "What is softmax typically used for?",
                "options": [
                    "Converting a layer's raw output values into probabilities that sum to 1, for multi-class classification output layers",
                    "Speeding up GPU computation",
                    "Replacing the need for a loss function",
                    "Reducing the number of layers in a network",
                ],
                "correct_index": 0,
                "explanation": "Softmax is used in output layers for multi-class classification, converting raw values into a set of probabilities across all possible categories that add up to 1.",
            },
        ],
    },
    {
        "order": 6,
        "title": "Forward Propagation",
        "theory_text": (
            "Forward propagation is the process of passing input data through a "
            "network's layers, one after another, to produce a final prediction at "
            "the output layer."
        ),
        "explanation_text": (
            "Once a network's architecture and weights exist, whether randomly "
            "initialized before training or already trained, forward propagation is "
            "how it actually produces a prediction from an input. The input values "
            "enter at the input layer, and for every neuron in the next layer, its "
            "weighted sum is calculated from the previous layer's outputs, passed "
            "through its activation function, and the result becomes that neuron's "
            "output.\n\n"
            "This repeats layer by layer, each layer's outputs feeding directly into "
            "the next layer's calculations, until the process reaches the output "
            "layer and produces the network's final prediction, whether that's a "
            "single predicted number, or a set of probabilities across several "
            "categories.\n\n"
            "It's called \"forward\" propagation specifically to distinguish it from "
            "backpropagation, covered shortly, which moves in the opposite direction "
            "during training to figure out how the weights should change. Forward "
            "propagation alone is also exactly what happens every time an already "
            "trained network is used to make a prediction on new data, it's the same "
            "calculation whether the network is being trained or simply being used.\n\n"
            "Importantly, forward propagation by itself doesn't involve any learning. "
            "It's a fixed calculation based on whatever weights the network currently "
            "has; it's only when forward propagation's output is compared against the "
            "correct answer, using a loss function, that the network has any "
            "information to learn from."
        ),
        "quiz": [
            {
                "question": "What does forward propagation actually do?",
                "options": [
                    "It adjusts the network's weights based on errors",
                    "It passes input data through the network's layers, one after another, to produce a final prediction",
                    "It deletes unnecessary neurons from the network",
                    "It only runs once, during the network's very first training step",
                ],
                "correct_index": 1,
                "explanation": "Forward propagation calculates each layer's output from the previous layer's output, moving from input to output, to produce the network's final prediction.",
            },
            {
                "question": "Does forward propagation by itself involve any learning?",
                "options": [
                    "Yes, the weights change every time forward propagation runs",
                    "No, it's a fixed calculation based on the network's current weights, and learning only happens once its output is compared against the correct answer",
                    "Forward propagation only happens after training is complete",
                    "Forward propagation and backpropagation are the same process",
                ],
                "correct_index": 1,
                "explanation": "Forward propagation simply computes an output from the current weights; it doesn't change anything on its own. Learning requires comparing that output to the correct answer and propagating the error backward.",
            },
        ],
    },
    {
        "order": 7,
        "title": "Loss Functions",
        "theory_text": (
            "A loss function measures how far a network's prediction is from the "
            "correct answer, producing a single number that training tries to make "
            "as small as possible."
        ),
        "explanation_text": (
            "After forward propagation produces a prediction, the network needs some "
            "way to know how good or bad that prediction actually was. That's the job "
            "of the loss function: it compares the prediction against the true, "
            "known answer from the training data and outputs a single number, the "
            "loss, where a higher number means a worse prediction and a lower number "
            "means a better one.\n\n"
            "For regression problems, predicting a continuous number, Mean Squared "
            "Error is a commonly used loss function, which squares the difference "
            "between the predicted and actual values before averaging across all "
            "examples, the same idea introduced for evaluating regression models in "
            "the Machine Learning track, just used here to directly guide training "
            "rather than only to evaluate afterward.\n\n"
            "For classification problems, Cross-Entropy Loss is the standard choice. "
            "It compares the probabilities a network output, often from a softmax "
            "output layer, against the true category, penalizing the network more "
            "heavily the more confidently wrong it was. A model that was 99 percent "
            "confident in the wrong answer gets penalized far more than one that was "
            "only 55 percent confident in the wrong answer.\n\n"
            "The entire purpose of training a neural network boils down to finding "
            "the weights and biases that make this loss as small as possible across "
            "the training data. The next topic in this track, backpropagation and "
            "gradient descent, covers exactly how a network figures out which "
            "direction to adjust its weights in to actually reduce the loss."
        ),
        "quiz": [
            {
                "question": "What does a loss function measure?",
                "options": [
                    "How many layers a network has",
                    "How far a network's prediction is from the correct answer, as a single number",
                    "How fast the network makes predictions",
                    "The total size of the training dataset",
                ],
                "correct_index": 1,
                "explanation": "A loss function compares a prediction against the true answer and produces a single number representing how wrong that prediction was, which training then tries to minimize.",
            },
            {
                "question": "Why does Cross-Entropy Loss penalize a confidently wrong prediction more heavily than an unsure wrong prediction?",
                "options": [
                    "It doesn't, all wrong predictions are penalized equally",
                    "Because it specifically accounts for how confident the wrong prediction was, penalizing high-confidence mistakes more",
                    "Because it only works with regression problems",
                    "Because it ignores probabilities entirely",
                ],
                "correct_index": 1,
                "explanation": "Cross-Entropy Loss scales the penalty based on how confident the predicted probability was, so a confidently wrong answer (like 99 percent certain) is penalized far more than a less confident wrong answer.",
            },
        ],
    },
    {
        "order": 8,
        "title": "Backpropagation and Gradient Descent",
        "theory_text": (
            "Backpropagation calculates how much each weight in the network "
            "contributed to the overall error, and gradient descent uses that "
            "information to adjust every weight in the direction that reduces the "
            "loss."
        ),
        "explanation_text": (
            "Once the loss function reports how wrong a prediction was, the network "
            "needs to figure out exactly how to adjust each of its potentially "
            "millions of weights to make that loss smaller next time. Backpropagation "
            "solves this by working backward from the output layer toward the input "
            "layer, calculating, for each weight, how much a small change to that "
            "specific weight would affect the overall loss, a quantity called a "
            "gradient.\n\n"
            "This backward pass is where the name comes from: the error signal "
            "effectively flows in reverse through the network, from the output back "
            "toward earlier layers, which is also why it's described as the "
            "counterpart to the forward pass covered earlier in this track.\n\n"
            "Once every weight's gradient has been calculated, gradient descent takes "
            "over, using those gradients to actually update the weights, nudging "
            "each one a small step in whichever direction reduces the loss. You can "
            "picture this as standing somewhere on a hilly landscape, where height "
            "represents loss, and repeatedly taking small steps downhill toward a "
            "valley, which represents lower loss, without being able to see the "
            "whole landscape at once.\n\n"
            "How large each of those steps is gets controlled by a setting called the "
            "learning rate, covered along with the rest of the training process in "
            "the next topic. Backpropagation and gradient descent together, repeated "
            "over and over across the training data, are the core mechanism behind "
            "how every neural network actually learns."
        ),
        "quiz": [
            {
                "question": "What does backpropagation calculate for each weight in the network?",
                "options": [
                    "The weight's original random starting value",
                    "A gradient: how much a small change to that weight would affect the overall loss",
                    "The total number of layers in the network",
                    "The exact final value the weight will ever have",
                ],
                "correct_index": 1,
                "explanation": "Backpropagation works backward through the network, calculating a gradient for each weight that shows how much changing that weight would affect the overall loss.",
            },
            {
                "question": "What does gradient descent do with the gradients that backpropagation calculates?",
                "options": [
                    "It deletes the weights with the smallest gradients",
                    "It uses them to nudge each weight a small step in whichever direction reduces the loss",
                    "It ignores them and picks new random weights instead",
                    "It only uses them to calculate the final test accuracy",
                ],
                "correct_index": 1,
                "explanation": "Gradient descent uses each weight's gradient to update that weight in the direction that reduces the loss, gradually moving the network toward better performance.",
            },
        ],
    },
    {
        "order": 9,
        "title": "Training a Neural Network",
        "theory_text": (
            "Training a neural network means repeating forward propagation, loss "
            "calculation, and backpropagation over the training data many times, "
            "organized into epochs and batches, with the learning rate controlling "
            "how large each weight update is."
        ),
        "explanation_text": (
            "An epoch refers to one complete pass through the entire training "
            "dataset. Training a network typically takes many epochs, sometimes "
            "dozens or hundreds, with the weights getting a little better after each "
            "one, since a single pass through the data usually isn't enough for the "
            "weights to settle into genuinely good values.\n\n"
            "Rather than updating the weights after looking at the entire dataset at "
            "once, or after every single individual example, most training uses "
            "mini-batches: small groups of examples, commonly somewhere between 32 "
            "and 256 at a time. The network calculates its predictions and loss "
            "across one mini-batch, updates its weights based on that, then moves on "
            "to the next mini-batch, repeating until it's worked through the entire "
            "dataset, completing one epoch.\n\n"
            "The learning rate controls how large each of those weight updates is. "
            "Picture it as the size of the steps taken downhill in the gradient "
            "descent process from the previous topic. Too high a learning rate and "
            "the steps are so large that training can overshoot the best values "
            "entirely, bouncing around without settling down. Too low a learning "
            "rate and training can take an impractically long time, or get stuck "
            "making barely any progress at all.\n\n"
            "Choosing a good learning rate, along with the batch size and number of "
            "epochs, is part of what makes training a neural network as much a "
            "practical skill as a theoretical one. These settings are examples of "
            "what are usually called hyperparameters, the configuration choices made "
            "before training starts, as distinct from the weights the network learns "
            "during training itself."
        ),
        "quiz": [
            {
                "question": "What is one epoch?",
                "options": [
                    "One single training example",
                    "One complete pass through the entire training dataset",
                    "A type of activation function",
                    "The final accuracy of a trained model",
                ],
                "correct_index": 1,
                "explanation": "An epoch refers to a single complete pass through all of the training data, and training a network usually requires many epochs for the weights to settle into good values.",
            },
            {
                "question": "What problem can occur if the learning rate is set too high?",
                "options": [
                    "Training becomes perfectly accurate immediately",
                    "The weight update steps become so large that training can overshoot good values and bounce around without settling down",
                    "The network stops requiring any training data",
                    "Nothing changes regardless of the learning rate",
                ],
                "correct_index": 1,
                "explanation": "A learning rate that's too high causes overly large weight updates, which can cause training to overshoot good solutions repeatedly instead of converging smoothly.",
            },
        ],
    },
    {
        "order": 10,
        "title": "Convolutional Neural Networks (CNNs)",
        "theory_text": (
            "Convolutional Neural Networks are a specialized architecture designed "
            "for grid-like data such as images, using convolutional layers that "
            "slide small filters across the input to detect local patterns."
        ),
        "explanation_text": (
            "A fully connected network, where every neuron connects to every neuron "
            "in the next layer, would need an enormous number of weights to process "
            "an image directly, since even a modest image has thousands of pixels. "
            "CNNs address this with a different kind of layer, the convolutional "
            "layer, which uses small filters, often just a few pixels wide, that "
            "slide across the entire image, checking for a specific pattern, like an "
            "edge or a texture, at every position.\n\n"
            "Because the same small filter is reused across the whole image rather "
            "than having separate weights for every pixel, convolutional layers "
            "need far fewer parameters than a fully connected layer would for the "
            "same input, and they also naturally detect a pattern no matter where it "
            "appears in the image, a property called translation invariance.\n\n"
            "Convolutional layers are typically paired with pooling layers, which "
            "shrink the data by summarizing small regions, commonly by just keeping "
            "the maximum value in each region, called max pooling. This reduces the "
            "amount of data flowing through the network and helps make the detected "
            "patterns more robust to small shifts in position.\n\n"
            "As shown in the pipeline below, a typical CNN stacks several rounds of "
            "convolution and pooling, with earlier layers detecting simple patterns "
            "like edges and later layers combining those into increasingly complex "
            "shapes, before flattening the result into a standard fully connected "
            "layer that produces the final prediction. This architecture is what "
            "made modern, highly accurate image recognition practical."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 680 150\" xmlns=\"http://www.w3.org/2000/svg\" font-size=\"11\">"
            "<g fill=\"var(--surface-muted)\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\">"
            "<rect x=\"10\" y=\"40\" width=\"90\" height=\"70\" rx=\"6\"/>"
            "<rect x=\"130\" y=\"45\" width=\"80\" height=\"60\" rx=\"6\"/>"
            "<rect x=\"240\" y=\"52\" width=\"60\" height=\"46\" rx=\"6\"/>"
            "<rect x=\"330\" y=\"55\" width=\"60\" height=\"40\" rx=\"6\"/>"
            "<rect x=\"420\" y=\"58\" width=\"45\" height=\"34\" rx=\"6\"/>"
            "<rect x=\"500\" y=\"50\" width=\"70\" height=\"50\" rx=\"6\"/>"
            "<rect x=\"600\" y=\"58\" width=\"70\" height=\"34\" rx=\"6\" fill=\"var(--success-dim)\"/>"
            "</g>"
            "<g text-anchor=\"middle\" fill=\"var(--text)\">"
            "<text x=\"55\" y=\"128\">Input Image</text>"
            "<text x=\"170\" y=\"128\">Conv</text>"
            "<text x=\"270\" y=\"128\">Pool</text>"
            "<text x=\"360\" y=\"128\">Conv</text>"
            "<text x=\"442\" y=\"128\">Pool</text>"
            "<text x=\"535\" y=\"128\">Flatten + Dense</text>"
            "<text x=\"635\" y=\"128\">Output</text>"
            "</g></svg>"
        ),
        "quiz": [
            {
                "question": "What is the key idea behind a convolutional layer?",
                "options": [
                    "Every pixel gets its own unique, separate weight with no sharing",
                    "Small filters slide across the entire image, reusing the same weights to detect a pattern anywhere it appears",
                    "It removes the need for any training data",
                    "It only works on text data, never images",
                ],
                "correct_index": 1,
                "explanation": "Convolutional layers slide a small, shared filter across the whole image, which both reduces the number of parameters needed and lets the layer detect a pattern regardless of where it appears.",
            },
            {
                "question": "What does a pooling layer, like max pooling, typically do?",
                "options": [
                    "It adds more parameters to the network",
                    "It shrinks the data by summarizing small regions, commonly by keeping just the maximum value in each region",
                    "It converts images into text",
                    "It replaces the need for an output layer",
                ],
                "correct_index": 1,
                "explanation": "Pooling layers reduce the amount of data flowing through the network by summarizing small regions, with max pooling specifically keeping only the largest value from each region.",
            },
        ],
    },
    {
        "order": 11,
        "title": "Recurrent Neural Networks (RNNs) and LSTMs",
        "theory_text": (
            "Recurrent Neural Networks are designed for sequential data, maintaining "
            "a hidden state that carries information from earlier in the sequence "
            "forward, with LSTMs being a widely used variant built to handle longer "
            "sequences more effectively."
        ),
        "explanation_text": (
            "Many kinds of data, like sentences, audio, or stock prices over time, "
            "come as a sequence where order matters and earlier elements can "
            "influence how later ones should be understood. A standard feedforward "
            "network, including the CNNs covered previously, has no built-in way to "
            "carry information from one part of a sequence to the next.\n\n"
            "RNNs solve this by maintaining a hidden state, a kind of running memory "
            "that gets updated at every step of the sequence. At each step, the "
            "network combines the current input with its hidden state from the "
            "previous step to produce both an output and an updated hidden state, "
            "which then carries forward into the next step, as shown in the "
            "unrolled diagram below, where the same network repeats itself across "
            "each position in the sequence.\n\n"
            "In practice, plain RNNs struggle to retain information over long "
            "sequences, since the influence of an early input tends to fade out the "
            "further the sequence continues, a version of the vanishing gradient "
            "problem mentioned earlier in this track, specific to sequences. "
            "Long Short-Term Memory networks, or LSTMs, were designed specifically "
            "to address this, using an internal structure of gates that control what "
            "information gets kept, updated, or discarded from the hidden state at "
            "each step, allowing the network to hold onto relevant information over "
            "much longer sequences.\n\n"
            "RNNs and LSTMs were, for a long time, the standard approach for tasks "
            "like language translation and speech recognition, before being largely "
            "overtaken for many of these tasks by the transformer architecture "
            "covered in the next topic."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 600 160\" xmlns=\"http://www.w3.org/2000/svg\" font-size=\"11\">"
            "<g fill=\"var(--surface-muted)\" stroke=\"var(--border-strong)\" stroke-width=\"1.5\">"
            "<rect x=\"60\" y=\"50\" width=\"80\" height=\"50\" rx=\"8\"/>"
            "<rect x=\"230\" y=\"50\" width=\"80\" height=\"50\" rx=\"8\"/>"
            "<rect x=\"400\" y=\"50\" width=\"80\" height=\"50\" rx=\"8\"/>"
            "</g>"
            "<g stroke=\"var(--accent)\" stroke-width=\"2\" fill=\"none\" marker-end=\"url(#rnnarrow)\">"
            "<line x1=\"140\" y1=\"75\" x2=\"228\" y2=\"75\"/>"
            "<line x1=\"310\" y1=\"75\" x2=\"398\" y2=\"75\"/>"
            "</g>"
            "<g stroke=\"var(--text-dim)\" stroke-width=\"1.5\" fill=\"none\">"
            "<line x1=\"60\" y1=\"50\" x2=\"30\" y2=\"20\"/>"
            "<line x1=\"30\" y1=\"20\" x2=\"100\" y2=\"20\"/>"
            "<line x1=\"100\" y1=\"20\" x2=\"100\" y2=\"48\"/>"
            "</g>"
            "<g text-anchor=\"middle\" fill=\"var(--text)\">"
            "<text x=\"100\" y=\"80\">Step 1</text>"
            "<text x=\"270\" y=\"80\">Step 2</text>"
            "<text x=\"440\" y=\"80\">Step 3</text>"
            "<text x=\"100\" y=\"130\">word 1</text>"
            "<text x=\"270\" y=\"130\">word 2</text>"
            "<text x=\"440\" y=\"130\">word 3</text>"
            "</g>"
            "<text x=\"65\" y=\"15\" font-size=\"9.5\" fill=\"var(--text-dim)\">hidden state carries forward</text>"
            "<defs><marker id=\"rnnarrow\" markerWidth=\"8\" markerHeight=\"8\" refX=\"6\" refY=\"4\" orient=\"auto\">"
            "<path d=\"M0,0 L8,4 L0,8 Z\" fill=\"var(--accent)\"/></marker></defs>"
            "</svg>"
        ),
        "quiz": [
            {
                "question": "What does an RNN's hidden state do?",
                "options": [
                    "It stores the network's final answer before training begins",
                    "It carries information from earlier steps in the sequence forward to influence later steps",
                    "It replaces the need for an input layer",
                    "It only exists after training finishes",
                ],
                "correct_index": 1,
                "explanation": "An RNN's hidden state acts as a running memory, updated at each step of the sequence and carried forward, allowing earlier elements in a sequence to influence how later ones are processed.",
            },
            {
                "question": "What problem were LSTMs specifically designed to address?",
                "options": [
                    "Plain RNNs being too fast",
                    "Plain RNNs struggling to retain information over long sequences, due to a sequence-specific version of the vanishing gradient problem",
                    "RNNs requiring too much labeled data",
                    "RNNs being unable to process any sequences at all",
                ],
                "correct_index": 1,
                "explanation": "LSTMs use gates to control what information is kept or discarded in the hidden state, specifically to help the network retain relevant information over much longer sequences than plain RNNs could manage.",
            },
        ],
    },
    {
        "order": 12,
        "title": "Transformers and Attention",
        "theory_text": (
            "Transformers process sequences using an attention mechanism that lets "
            "the model weigh the relevance of every other element in a sequence when "
            "processing each one, without needing to move through the sequence step "
            "by step."
        ),
        "explanation_text": (
            "RNNs process a sequence strictly one step at a time, which makes them "
            "inherently slow to train on long sequences, since step 10 can't be "
            "processed until step 9 is done. Transformers take a fundamentally "
            "different approach built around a mechanism called attention, which "
            "lets the model directly consider every element in the sequence at the "
            "same time, rather than passing information along step by step.\n\n"
            "The core idea, called self-attention, is that when processing any "
            "single word in a sentence, the model calculates how relevant every "
            "other word is to understanding that word, and weighs its influence "
            "accordingly. In the sentence \"the trophy didn't fit in the suitcase "
            "because it was too big,\" attention lets the model learn that \"it\" "
            "relates strongly to \"trophy\" rather than \"suitcase,\" by directly "
            "weighing the relevance of every word against every other word, as "
            "sketched in the diagram below.\n\n"
            "Because attention considers the whole sequence at once rather than "
            "moving through it step by step, transformers can be trained in a highly "
            "parallelized way, taking much better advantage of modern GPU hardware "
            "than RNNs could, which is a major reason they could be trained on such "
            "enormous amounts of text data.\n\n"
            "This architecture, introduced in 2017, is the foundation behind the "
            "large language models driving today's generative AI, the same shift "
            "referenced in the AI track's history of the field. Its ability to "
            "handle long sequences effectively, combined with how well it scales "
            "with more data and larger models, is a major reason it has largely "
            "replaced RNNs and LSTMs for most modern language tasks."
        ),
        "diagram_svg": (
            "<svg viewBox=\"0 0 500 160\" xmlns=\"http://www.w3.org/2000/svg\" font-size=\"12\">"
            "<g text-anchor=\"middle\" fill=\"var(--text)\">"
            "<text x=\"70\" y=\"30\">The</text>"
            "<text x=\"160\" y=\"30\">trophy</text>"
            "<text x=\"250\" y=\"30\">didn't</text>"
            "<text x=\"330\" y=\"30\">fit</text>"
            "<text x=\"410\" y=\"30\">...it</text>"
            "</g>"
            "<g stroke=\"var(--accent)\" fill=\"none\">"
            "<path d=\"M 410 40 C 350 90, 220 90, 165 40\" stroke-width=\"3\"/>"
            "<path d=\"M 410 40 C 390 70, 350 75, 335 42\" stroke-width=\"1\" opacity=\"0.4\"/>"
            "<path d=\"M 410 40 C 370 75, 290 80, 255 42\" stroke-width=\"1\" opacity=\"0.4\"/>"
            "<path d=\"M 410 40 C 350 90, 120 95, 75 42\" stroke-width=\"1\" opacity=\"0.4\"/>"
            "</g>"
            "<text x=\"250\" y=\"120\" text-anchor=\"middle\" fill=\"var(--accent)\" font-weight=\"700\">"
            "\"it\" attends most strongly to \"trophy\"</text>"
            "<text x=\"250\" y=\"142\" text-anchor=\"middle\" fill=\"var(--text-dim)\" font-size=\"10.5\">"
            "(thin lines: weaker attention to other words)</text>"
            "</svg>"
        ),
        "quiz": [
            {
                "question": "What is the main limitation of RNNs that transformers address with attention?",
                "options": [
                    "RNNs process a sequence strictly step by step, which is inherently slow to train and limits parallelization",
                    "RNNs cannot process any sequential data at all",
                    "RNNs require no training data",
                    "RNNs only work with image data",
                ],
                "correct_index": 0,
                "explanation": "Attention lets a transformer consider an entire sequence at once rather than moving through it step by step like an RNN, enabling much more parallelized, GPU-friendly training.",
            },
            {
                "question": "What does self-attention let a transformer do when processing a given word?",
                "options": [
                    "Ignore every other word in the sequence",
                    "Weigh how relevant every other word in the sequence is to understanding that word",
                    "Only look at the single word immediately before it",
                    "Convert the word into an image",
                ],
                "correct_index": 1,
                "explanation": "Self-attention calculates how relevant every other element in the sequence is to the word currently being processed, weighing their influence accordingly rather than relying only on nearby words.",
            },
        ],
    },
    {
        "order": 13,
        "title": "Regularization in Deep Learning",
        "theory_text": (
            "Regularization techniques like dropout and batch normalization help "
            "prevent deep networks from overfitting and make the training process "
            "more stable."
        ),
        "explanation_text": (
            "Deep networks, with their large number of parameters, are especially "
            "prone to the overfitting covered in the Machine Learning track, "
            "memorizing quirks of the training data rather than learning patterns "
            "that generalize. Several techniques specific to Deep Learning have been "
            "developed to help manage this.\n\n"
            "Dropout is one of the most widely used. During training, it randomly "
            "\"turns off\" a fraction of the neurons in a layer, often somewhere "
            "between 20 and 50 percent, for each training step, forcing the network "
            "to avoid relying too heavily on any single neuron, since that neuron "
            "might not be there on the next step. This has the effect of making the "
            "network's learned patterns more robust and less tied to specific, "
            "possibly noisy, combinations of neurons. Dropout is only applied during "
            "training; once training is finished, all neurons are used normally when "
            "making predictions.\n\n"
            "Batch normalization addresses a different issue: as weights update "
            "during training, the distribution of values flowing into each layer "
            "can shift around in ways that make training less stable and slower to "
            "converge. Batch normalization recalculates and rescales each layer's "
            "inputs within every mini-batch so they stay within a more consistent "
            "range throughout training, which tends to both speed up training and "
            "make it less sensitive to the exact choice of learning rate.\n\n"
            "Alongside these, early stopping, ending training once performance on a "
            "validation set stops improving even as training performance keeps "
            "rising, remains just as relevant in Deep Learning as it is for the "
            "simpler models covered earlier in this track. In practice, these "
            "techniques are often combined, rather than relying on just one alone, "
            "to get a network that trains efficiently and generalizes well."
        ),
        "quiz": [
            {
                "question": "What does dropout do during training?",
                "options": [
                    "It permanently deletes a fraction of the network's neurons forever",
                    "It randomly \"turns off\" a fraction of neurons in a layer for each training step, encouraging the network not to rely too heavily on any one of them",
                    "It increases the learning rate automatically",
                    "It removes the need for a loss function",
                ],
                "correct_index": 1,
                "explanation": "Dropout randomly disables a portion of a layer's neurons during each training step only, which prevents the network from becoming overly dependent on specific neurons and helps it generalize better.",
            },
            {
                "question": "What problem does batch normalization help address?",
                "options": [
                    "It has no real effect on training",
                    "Shifting distributions of values flowing into layers during training, which can make training unstable and slow",
                    "It replaces the need for an activation function",
                    "It eliminates the need for any training data",
                ],
                "correct_index": 1,
                "explanation": "Batch normalization rescales each layer's inputs within every mini-batch to keep them in a more consistent range, which helps stabilize and speed up training as weights are updated.",
            },
        ],
    },
    {
        "order": 14,
        "title": "Popular Deep Learning Frameworks",
        "theory_text": (
            "Deep Learning frameworks like TensorFlow, PyTorch, and Keras provide "
            "ready-made tools for building, training, and deploying neural networks "
            "without implementing the underlying mathematics from scratch."
        ),
        "explanation_text": (
            "Every concept covered in this track, layers, activation functions, "
            "forward propagation, backpropagation, could technically be implemented "
            "by hand, but doing so for every project would be slow and error-prone. "
            "Frameworks handle all of this underlying machinery, letting someone "
            "define a network's architecture at a high level and leave the detailed "
            "math, including the gradient calculations behind backpropagation, to "
            "the framework itself.\n\n"
            "PyTorch, developed by Meta, has become especially popular in research "
            "and for building many newer models, largely because of how it lets a "
            "network's structure be defined and modified flexibly while the code is "
            "actually running, which makes experimenting with new ideas more "
            "intuitive, and because its style closely follows standard Python "
            "conventions, making it approachable for people already comfortable "
            "with Python.\n\n"
            "TensorFlow, developed by Google, was for a long time the dominant "
            "framework, and remains very widely used, particularly for deploying "
            "models into production systems at scale, with strong tooling for "
            "running trained models efficiently on servers and even on mobile "
            "devices.\n\n"
            "Keras began as a separate, simplified interface designed to make "
            "building networks more approachable, and is now closely integrated "
            "with TensorFlow, often recommended as the easiest entry point for "
            "someone building their first few neural networks, before moving to a "
            "lower-level framework if more flexibility or control is needed. In "
            "practice, no single framework is strictly \"best\": the right choice "
            "usually comes down to the specific project, the surrounding team's "
            "existing tooling, and personal familiarity."
        ),
        "quiz": [
            {
                "question": "What is the main purpose of a Deep Learning framework like PyTorch or TensorFlow?",
                "options": [
                    "To replace the need for any data",
                    "To provide ready-made tools for building, training, and deploying neural networks, handling the underlying math automatically",
                    "To design a network's architecture without any human input at all",
                    "To guarantee a model will never overfit",
                ],
                "correct_index": 1,
                "explanation": "Frameworks handle the detailed underlying mathematics, including gradient calculations for backpropagation, letting someone define and train a network at a higher level instead of implementing everything from scratch.",
            },
            {
                "question": "What has PyTorch become especially popular for, according to this topic?",
                "options": [
                    "Research and building many newer models, due to its flexible, Python-friendly style",
                    "Being the only framework capable of running on a GPU",
                    "Eliminating the need for a loss function",
                    "Only running on mobile devices",
                ],
                "correct_index": 0,
                "explanation": "PyTorch's flexible, intuitive, and Python-friendly style has made it especially popular in research settings and for building many newer models.",
            },
        ],
    },
]
