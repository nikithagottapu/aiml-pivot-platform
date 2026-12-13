"""Content for the Python Frameworks track.

Unlike the conceptual AI/ML/DL tracks, this track is hands-on: it teaches the
actual libraries and frameworks an AI/ML engineer uses day to day. NumPy and
Pandas topics include real, browser-executable practice (Pyodide can load
these packages on import). The rest (Matplotlib/Seaborn, scikit-learn,
PyTorch, Hugging Face Transformers, Requests, Pydantic, FastAPI, Streamlit,
Docker, Pytest, MLflow, Airflow, multithreading/multiprocessing, async/await,
Celery, the capstone) need a server, network access, a running process,
multiple CPU cores, a GPU, or a dataset a browser sandbox can't provide, so
those get a theory + worked example instead of a live code editor.
GenAI-specific topics (LangChain,
embeddings/vector databases, RAG, LangGraph) live in their own Generative AI
track, in content_genai.py.
"""

FRAMEWORKS_TOPICS_DATA = [
    {
        "order": 1,
        "title": "NumPy Basics",
        "theory_text": (
            "NumPy is the foundational library for numerical computing in Python, "
            "built around the array, a fast, fixed-type container for numbers that "
            "supports operations across an entire collection of values at once."
        ),
        "explanation_text": (
            "A plain Python list is flexible but slow for numerical work, since it "
            "can hold any mix of types and Python has to check each element "
            "individually during operations. A NumPy array, by contrast, holds a "
            "single, fixed type of number and stores its data in a compact block of "
            "memory, which lets NumPy perform operations on the whole array at once "
            "using highly optimized, pre-compiled code under the hood, instead of "
            "looping through elements one at a time in Python itself.\n\n"
            "This is called vectorization: instead of writing a loop to add 1 to "
            "every element of a list, you can write arr + 1 directly on a NumPy "
            "array, and the addition happens across every element simultaneously, "
            "both faster to run and shorter to write. The same applies to "
            "multiplication, comparisons, and most other operations.\n\n"
            "NumPy arrays can have multiple dimensions, not just a single flat row "
            "of numbers. A one-dimensional array behaves like a list of numbers, a "
            "two-dimensional array behaves like a grid or table of numbers, commonly "
            "used to represent things like a grayscale image or a simple dataset, "
            "and higher-dimensional arrays extend the same idea further, which is "
            "exactly the kind of structure a color image (with separate red, green, "
            "and blue grids) or a batch of training data for a neural network "
            "actually needs.\n\n"
            "Virtually every other library covered in this track, Pandas, "
            "scikit-learn, and the deep learning frameworks mentioned in the Deep "
            "Learning track, is built either directly on top of NumPy arrays or on "
            "an array concept heavily inspired by them, which is why it's the right "
            "place to start."
        ),
        "example_code": (
            "import numpy as np\n\n"
            "arr = np.array([1, 2, 3, 4, 5])\n"
            "print(arr + 10)\n"
            "print(arr * 2)\n"
            "print(arr.mean())\n\n"
            "grid = np.array([[1, 2, 3], [4, 5, 6]])\n"
            "print(grid.shape)"
        ),
        "practice": {
            "instructions": "Create a NumPy array of the numbers 1 through 6. Print the array multiplied by 3, and print its sum using .sum().",
            "starter_code": "import numpy as np\n\narr = np.array([1, 2, 3, 4, 5, 6])\n# print arr multiplied by 3\n\n# print the sum of arr\n",
            "solution_code": "import numpy as np\n\narr = np.array([1, 2, 3, 4, 5, 6])\nprint(arr * 3)\nprint(arr.sum())\n",
        },
        "quiz": [
            {
                "question": "Why are NumPy arrays generally faster than plain Python lists for numerical work?",
                "options": [
                    "They are not actually faster",
                    "They hold a single fixed type and allow operations to run on the whole array at once using optimized, pre-compiled code",
                    "They can only store text",
                    "They require writing a loop for every operation",
                ],
                "correct_index": 1,
                "explanation": "NumPy arrays store a single, fixed type of data compactly in memory and support vectorized operations, letting entire arrays be processed at once with optimized, pre-compiled code rather than Python-level loops.",
            },
            {
                "question": "What does \"vectorization\" mean in the context of NumPy?",
                "options": [
                    "Converting numbers into text",
                    "Performing an operation across an entire array at once, instead of looping through elements individually",
                    "Deleting all but one element of an array",
                    "Only works with two-dimensional arrays",
                ],
                "correct_index": 1,
                "explanation": "Vectorization means applying an operation to a whole array at once, like arr + 1, rather than writing an explicit loop, which is both faster and more concise.",
            },
        ],
    },
    {
        "order": 2,
        "title": "NumPy for Data Manipulation",
        "theory_text": (
            "Beyond basic arrays, NumPy provides powerful tools for indexing, "
            "reshaping, and combining data, including broadcasting, which lets "
            "operations work between arrays of different shapes."
        ),
        "explanation_text": (
            "NumPy supports flexible indexing well beyond what a plain list offers. "
            "You can select a range with slicing, like arr[1:4], pull out specific "
            "elements with a list of indices, or use boolean indexing, passing a "
            "condition like arr[arr > 10] to get back only the elements matching "
            "that condition. This last form, filtering by a condition, is used "
            "constantly in real data work.\n\n"
            "Aggregation functions summarize an array's data: .sum(), .mean(), "
            "max(), and min() are among the most common, and on multi-dimensional "
            "arrays they can be applied along a specific axis, for example summing "
            "each row of a table separately rather than collapsing the whole table "
            "into one number.\n\n"
            "Broadcasting is one of NumPy's more subtle but powerful features: it's "
            "the set of rules that let NumPy perform operations between arrays of "
            "different shapes, as long as those shapes are compatible. Adding a "
            "single number to an entire array, as seen in the previous topic, is the "
            "simplest example of broadcasting, the single number is effectively "
            "\"stretched\" across every element without actually copying it in "
            "memory. The same idea extends to, say, adding a one-dimensional array "
            "of values to every row of a two-dimensional array, which comes up "
            "constantly when normalizing data before feeding it into a Machine "
            "Learning model.\n\n"
            "Reshaping, using .reshape(), lets you rearrange an array's data into a "
            "different shape without changing the underlying values, for example "
            "turning a flat list of 12 numbers into a 3-by-4 grid, which is "
            "frequently necessary when preparing data into the exact shape a "
            "particular model or function expects."
        ),
        "example_code": (
            "import numpy as np\n\n"
            "arr = np.array([5, 12, 8, 20, 3, 17])\n"
            "print(arr[arr > 10])\n\n"
            "grid = np.array([[1, 2, 3], [4, 5, 6]])\n"
            "print(grid.sum(axis=1))\n\n"
            "flat = np.arange(12)\n"
            "print(flat.reshape(3, 4))"
        ),
        "practice": {
            "instructions": "Given the array of exam scores below, print only the scores greater than or equal to 60 using boolean indexing, then print the mean of all the scores.",
            "starter_code": "import numpy as np\n\nscores = np.array([45, 72, 88, 59, 60, 91, 38])\n# print scores >= 60\n\n# print the mean of all scores\n",
            "solution_code": "import numpy as np\n\nscores = np.array([45, 72, 88, 59, 60, 91, 38])\nprint(scores[scores >= 60])\nprint(scores.mean())\n",
        },
        "quiz": [
            {
                "question": "What does boolean indexing, like arr[arr > 10], do?",
                "options": [
                    "It deletes every element from the array",
                    "It returns only the elements of the array that satisfy the given condition",
                    "It converts the array into a single number",
                    "It only works on two-dimensional arrays",
                ],
                "correct_index": 1,
                "explanation": "Boolean indexing filters an array, returning only the elements where the given condition evaluates to true.",
            },
            {
                "question": "What does broadcasting allow NumPy to do?",
                "options": [
                    "Delete arrays of incompatible shapes",
                    "Perform operations between arrays of different, but compatible, shapes without manually copying data to match them",
                    "Convert arrays into Python lists automatically",
                    "Only perform operations on identical arrays",
                ],
                "correct_index": 1,
                "explanation": "Broadcasting lets NumPy apply operations between arrays of different shapes, like adding a single number to every element of an array, by following a set of compatibility rules rather than requiring identical shapes.",
            },
        ],
    },
    {
        "order": 3,
        "title": "Pandas Basics",
        "theory_text": (
            "Pandas is the standard library for working with structured, tabular "
            "data in Python, built around two core structures: the Series, a "
            "labeled one-dimensional array, and the DataFrame, a labeled table made "
            "of rows and columns."
        ),
        "explanation_text": (
            "A Series is essentially a single column of data, with each value "
            "carrying a label called an index, usually a row number by default, "
            "though it can be set to something more meaningful, like a date or a "
            "customer ID. A DataFrame is a full table made up of multiple Series "
            "sharing the same index, each one representing a column, which closely "
            "mirrors how data is usually organized in a spreadsheet or a database "
            "table.\n\n"
            "Pandas provides built-in functions for reading data directly from "
            "common file formats, most notably pd.read_csv() for CSV files, which "
            "immediately loads the data into a DataFrame ready to work with, "
            "handling most of the parsing details automatically.\n\n"
            "Once loaded, a handful of methods cover most initial exploration: "
            ".head() shows the first few rows to get a quick sense of the data, "
            ".info() summarizes each column's data type and how many non-missing "
            "values it has, and .describe() generates summary statistics, like the "
            "mean, minimum, and maximum, for every numeric column at once.\n\n"
            "Individual columns can be accessed like dictionary keys, df['age'], "
            "which returns that column as a Series, and new columns can be created "
            "just as easily by assigning to a new column name, df['age_in_months'] = "
            "df['age'] * 12. This combination, easy loading, quick exploration, and "
            "straightforward column access, is why Pandas has become the default "
            "starting point for almost any data analysis task in Python."
        ),
        "example_code": (
            "import pandas as pd\n\n"
            "data = {\n"
            "    'name': ['Alice', 'Ben', 'Clara'],\n"
            "    'age': [25, 31, 29],\n"
            "}\n"
            "df = pd.DataFrame(data)\n"
            "print(df.head())\n"
            "print(df.describe())\n"
            "df['age_in_months'] = df['age'] * 12\n"
            "print(df)"
        ),
        "practice": {
            "instructions": "Given the DataFrame below, add a new column 'price_with_tax' equal to 'price' multiplied by 1.08, then print the DataFrame.",
            "starter_code": "import pandas as pd\n\ndata = {'item': ['Pen', 'Notebook', 'Bag'], 'price': [2.5, 4.0, 25.0]}\ndf = pd.DataFrame(data)\n# add price_with_tax column here\nprint(df)\n",
            "solution_code": "import pandas as pd\n\ndata = {'item': ['Pen', 'Notebook', 'Bag'], 'price': [2.5, 4.0, 25.0]}\ndf = pd.DataFrame(data)\ndf['price_with_tax'] = df['price'] * 1.08\nprint(df)\n",
        },
        "quiz": [
            {
                "question": "What is the relationship between a Pandas Series and a DataFrame?",
                "options": [
                    "They are unrelated structures",
                    "A DataFrame is a table made up of multiple Series, sharing the same index, each representing a column",
                    "A Series can only hold text data",
                    "A DataFrame can only have one column",
                ],
                "correct_index": 1,
                "explanation": "A DataFrame is essentially a collection of Series objects that share a common index, with each Series forming one column of the table.",
            },
            {
                "question": "What does the .describe() method do on a DataFrame?",
                "options": [
                    "It deletes all numeric columns",
                    "It generates summary statistics, like mean, minimum, and maximum, for every numeric column",
                    "It renames every column",
                    "It loads data from a CSV file",
                ],
                "correct_index": 1,
                "explanation": ".describe() produces summary statistics for each numeric column at once, making it a quick way to get an overview of a DataFrame's contents.",
            },
        ],
    },
    {
        "order": 4,
        "title": "Pandas for Data Analysis",
        "theory_text": (
            "Pandas supports the core operations of real data analysis: filtering "
            "rows based on conditions, grouping data to compute aggregates, and "
            "merging multiple tables together based on shared columns."
        ),
        "explanation_text": (
            "Filtering a DataFrame works similarly to NumPy's boolean indexing: "
            "df[df['age'] > 30] returns only the rows where that condition holds "
            "true. Multiple conditions can be combined using & (and) and | (or), as "
            "long as each condition is wrapped in parentheses, letting you filter "
            "down to exactly the rows relevant to a specific question.\n\n"
            "Grouping, done with .groupby(), is one of the most powerful tools in "
            "Pandas: it splits a DataFrame into groups based on the values in one or "
            "more columns, then lets you calculate an aggregate, like the mean or "
            "count, separately within each group. Finding the average purchase "
            "amount per customer, or the total sales per region, is exactly the kind "
            "of question groupby answers directly, in a single line, instead of "
            "writing a manual loop over unique categories.\n\n"
            "Merging combines two separate DataFrames into one, based on a shared "
            "column, similar to a join in SQL. pd.merge(orders, customers, on="
            "'customer_id') would combine an orders table and a customers table "
            "using their shared customer_id column, letting you analyze order data "
            "alongside customer details even though they started out as two "
            "separate tables.\n\n"
            "Handling missing data is another common step in real analysis: "
            ".isna() identifies missing values, .dropna() removes rows containing "
            "them, and .fillna() replaces them with a specified value, like zero or "
            "the column's average, a decision that depends entirely on what makes "
            "sense for the specific data and question at hand."
        ),
        "example_code": (
            "import pandas as pd\n\n"
            "data = {\n"
            "    'region': ['North', 'South', 'North', 'South'],\n"
            "    'sales': [100, 150, 200, 130],\n"
            "}\n"
            "df = pd.DataFrame(data)\n"
            "print(df[df['sales'] > 120])\n"
            "print(df.groupby('region')['sales'].sum())"
        ),
        "practice": {
            "instructions": "Given the DataFrame below, print only the rows where 'score' is at least 70, then print the average score grouped by 'subject'.",
            "starter_code": "import pandas as pd\n\ndata = {'subject': ['Math', 'Math', 'Science', 'Science'], 'score': [65, 82, 91, 58]}\ndf = pd.DataFrame(data)\n# print rows with score >= 70\n\n# print average score grouped by subject\n",
            "solution_code": "import pandas as pd\n\ndata = {'subject': ['Math', 'Math', 'Science', 'Science'], 'score': [65, 82, 91, 58]}\ndf = pd.DataFrame(data)\nprint(df[df['score'] >= 70])\nprint(df.groupby('subject')['score'].mean())\n",
        },
        "quiz": [
            {
                "question": "What does .groupby() let you do in Pandas?",
                "options": [
                    "Delete rows that contain missing values",
                    "Split a DataFrame into groups based on column values, then compute an aggregate separately within each group",
                    "Merge two unrelated DataFrames together",
                    "Convert a DataFrame into a NumPy array",
                ],
                "correct_index": 1,
                "explanation": ".groupby() splits data into groups by the values of one or more columns, letting you compute aggregates like sums or averages within each group separately.",
            },
            {
                "question": "What does pd.merge() do?",
                "options": [
                    "It deletes duplicate rows within a single DataFrame",
                    "It combines two DataFrames into one based on a shared column, similar to a join in SQL",
                    "It converts a DataFrame to a CSV file",
                    "It only works on numeric columns",
                ],
                "correct_index": 1,
                "explanation": "pd.merge() joins two DataFrames together based on a shared column, letting you combine related data that started out in separate tables.",
            },
        ],
    },
    {
        "order": 5,
        "title": "Data Visualization with Matplotlib & Seaborn",
        "theory_text": (
            "Matplotlib is Python's foundational plotting library, and Seaborn is "
            "built on top of it to provide more attractive, statistically aware "
            "charts with far less code."
        ),
        "explanation_text": (
            "Matplotlib gives you fine-grained control over every element of a "
            "chart: the figure, the axes, the lines, the labels, and more. A basic "
            "line chart might be just a couple of lines of code, "
            "plt.plot(x, y) followed by plt.show(), but Matplotlib's real strength "
            "is how much further you can customize from there, adjusting colors, "
            "adding multiple subplots side by side, or annotating specific points, "
            "which is why it remains the underlying engine for most other Python "
            "plotting libraries, Seaborn included.\n\n"
            "Seaborn trades away some of that low-level control in exchange for "
            "sensible defaults and built-in support for common statistical charts. "
            "A single line like sns.boxplot(data=df, x='category', y='value') "
            "produces a polished chart showing the distribution of a numeric "
            "column across different categories, something that would take "
            "considerably more manual setup in plain Matplotlib.\n\n"
            "Because Seaborn is built directly on Matplotlib, the two are commonly "
            "used together: Seaborn for quickly generating a well-designed "
            "statistical chart, and Matplotlib's functions, like plt.title() or "
            "plt.xlabel(), layered on top for any final customization or "
            "annotation the chart needs.\n\n"
            "For an AI or ML engineer, visualization isn't just about final "
            "reporting, it's a core part of exploring data before modeling, "
            "checking a model's errors for patterns after training, and "
            "communicating results to people who won't be reading the underlying "
            "numbers directly. A scatter plot can reveal a relationship between "
            "variables that would be easy to miss by scanning a table of raw "
            "numbers alone."
        ),
        "example_code": (
            "import matplotlib.pyplot as plt\n"
            "import seaborn as sns\n"
            "import pandas as pd\n\n"
            "data = {'category': ['A', 'A', 'B', 'B'], 'value': [10, 14, 22, 19]}\n"
            "df = pd.DataFrame(data)\n\n"
            "sns.boxplot(data=df, x='category', y='value')\n"
            "plt.title('Value distribution by category')\n"
            "plt.show()"
        ),
        "quiz": [
            {
                "question": "What is the relationship between Matplotlib and Seaborn?",
                "options": [
                    "They are completely unrelated, competing libraries",
                    "Seaborn is built on top of Matplotlib, offering sensible defaults and built-in statistical charts with less code",
                    "Matplotlib is built on top of Seaborn",
                    "Seaborn replaces the need for any data at all",
                ],
                "correct_index": 1,
                "explanation": "Seaborn is built on top of Matplotlib, trading some of Matplotlib's low-level control for sensible defaults and ready-made statistical chart types that need less code to produce.",
            },
            {
                "question": "Why does visualization matter for an AI/ML engineer beyond just final reporting?",
                "options": [
                    "It doesn't matter at all once a model is trained",
                    "It's a core part of exploring data before modeling and checking a model's errors for patterns after training",
                    "It replaces the need for any model evaluation metrics",
                    "It is only useful for showing results to other engineers",
                ],
                "correct_index": 1,
                "explanation": "Visualization helps during data exploration before modeling and when examining a trained model's errors afterward, not just for presenting final results.",
            },
        ],
    },
    {
        "order": 6,
        "title": "Scikit-learn: Training Your First Model",
        "theory_text": (
            "Scikit-learn provides a consistent, simple interface for the classical "
            "Machine Learning algorithms covered in the Machine Learning track, "
            "letting you train and evaluate a real model in just a few lines of "
            "code."
        ),
        "explanation_text": (
            "Scikit-learn's biggest strength is consistency: nearly every "
            "algorithm it provides, whether linear regression, a decision tree, or "
            "k-means clustering, shares the same basic interface. You create the "
            "model object, call .fit() with your training data to train it, and "
            "call .predict() with new data to get predictions, with the exact same "
            "three steps whether you're using LogisticRegression or "
            "DecisionTreeClassifier.\n\n"
            "Before training, scikit-learn's train_test_split function handles the "
            "training and test split covered in the Machine Learning track in a "
            "single line, randomly dividing your data into separate portions so you "
            "can train on one and honestly evaluate on the other.\n\n"
            "Once a model is trained, scikit-learn also provides the evaluation "
            "metrics covered in that same track directly: accuracy_score, "
            "precision_score, recall_score for classification, and functions like "
            "mean_squared_error for regression, letting you measure a model's "
            "performance against the test set with a single function call rather "
            "than calculating these by hand.\n\n"
            "This consistent pattern, split the data, fit a model, predict, "
            "evaluate, is the backbone of almost every practical Machine Learning "
            "workflow using classical algorithms, and scikit-learn's design is "
            "exactly what makes trying several different algorithms on the same "
            "problem quick and low-friction, since switching from one algorithm to "
            "another is usually just a one-line change."
        ),
        "example_code": (
            "from sklearn.model_selection import train_test_split\n"
            "from sklearn.linear_model import LogisticRegression\n"
            "from sklearn.metrics import accuracy_score\n\n"
            "X = [[25], [45], [35], [50], [23], [60]]\n"
            "y = [0, 1, 0, 1, 0, 1]\n\n"
            "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=1)\n\n"
            "model = LogisticRegression()\n"
            "model.fit(X_train, y_train)\n"
            "predictions = model.predict(X_test)\n"
            "print(accuracy_score(y_test, predictions))"
        ),
        "quiz": [
            {
                "question": "What three steps form the core, consistent workflow that scikit-learn models share?",
                "options": [
                    "Import, print, delete",
                    "Create the model, call .fit() to train it, and call .predict() to get predictions on new data",
                    "Download the dataset, visualize it, and delete the model",
                    "There is no consistent pattern across scikit-learn models",
                ],
                "correct_index": 1,
                "explanation": "Nearly every scikit-learn model follows the same pattern: instantiate the model, call .fit() with training data, then call .predict() with new data, regardless of which specific algorithm is being used.",
            },
            {
                "question": "What does scikit-learn's train_test_split function do?",
                "options": [
                    "It trains a model automatically with no further steps needed",
                    "It randomly divides data into separate training and test portions in a single line",
                    "It deletes a portion of the dataset permanently",
                    "It only works with image data",
                ],
                "correct_index": 1,
                "explanation": "train_test_split handles the training/test split covered in the Machine Learning track, randomly dividing the data in one line so part can be used for training and part reserved for an honest evaluation.",
            },
        ],
    },
    {
        "order": 7,
        "title": "PyTorch: Building and Training Neural Networks",
        "theory_text": (
            "PyTorch is the most widely used deep learning framework in Python, "
            "providing tensors, GPU acceleration, and automatic differentiation, "
            "the building blocks needed to define and train the kinds of neural "
            "networks covered conceptually in the Deep Learning track."
        ),
        "explanation_text": (
            "A tensor is PyTorch's core data structure, essentially a NumPy array "
            "with two extra abilities: it can run computations on a GPU for a "
            "massive speed-up, and it can automatically track the operations "
            "performed on it so gradients can be computed later. Creating a "
            "tensor and doing math with it feels almost identical to NumPy, which "
            "is deliberate, since most people learning PyTorch already know NumPy.\n\n"
            "A network's architecture, the layers and how they connect, covered "
            "conceptually in the Deep Learning track, is defined in PyTorch as a "
            "class that inherits from `nn.Module`. Inside it, layers like "
            "`nn.Linear` are declared in `__init__`, and the `forward` method "
            "defines exactly how input data flows through those layers to produce "
            "an output, which is the code equivalent of the network-architecture "
            "diagrams from that track.\n\n"
            "Training that network uses the same loop every time, regardless of "
            "the specific architecture: run a batch of data through the network "
            "to get predictions (the forward pass), compare those predictions to "
            "the correct answers using a loss function, call `.backward()` to let "
            "PyTorch automatically compute the gradient of that loss with respect "
            "to every parameter in the network (autograd, the automatic version "
            "of the backpropagation covered conceptually earlier), and then have "
            "an optimizer, like `torch.optim.Adam`, nudge every parameter slightly "
            "in the direction that reduces the loss. Repeating this loop over the "
            "training data, usually many times, is what the Deep Learning track "
            "described as a network \"learning.\"\n\n"
            "What makes PyTorch valuable in practice is that none of the math from "
            "gradient descent or backpropagation needs to be implemented by hand, "
            "`.backward()` handles the calculus automatically no matter how "
            "complex the network gets, which is exactly what makes it practical "
            "to build the much larger networks, like the transformers introduced "
            "in the next topic, that would be unworkable to differentiate by hand."
        ),
        "example_code": (
            "import torch\n"
            "import torch.nn as nn\n\n"
            "class SimpleNet(nn.Module):\n"
            "    def __init__(self):\n"
            "        super().__init__()\n"
            "        self.layer1 = nn.Linear(10, 32)\n"
            "        self.relu = nn.ReLU()\n"
            "        self.layer2 = nn.Linear(32, 1)\n\n"
            "    def forward(self, x):\n"
            "        x = self.relu(self.layer1(x))\n"
            "        return self.layer2(x)\n\n"
            "model = SimpleNet()\n"
            "optimizer = torch.optim.Adam(model.parameters(), lr=0.001)\n"
            "loss_fn = nn.MSELoss()\n\n"
            "for epoch in range(100):\n"
            "    predictions = model(X_train)          # forward pass\n"
            "    loss = loss_fn(predictions, y_train)\n"
            "    optimizer.zero_grad()\n"
            "    loss.backward()                        # autograd computes all gradients\n"
            "    optimizer.step()                        # update every parameter"
        ),
        "quiz": [
            {
                "question": "What two abilities does a PyTorch tensor have that a plain NumPy array does not?",
                "options": [
                    "It can only store whole numbers, never decimals",
                    "It can run computations on a GPU and automatically track operations so gradients can be computed later",
                    "It can only be used for text data, never numbers",
                    "It removes the need for any neural network layers",
                ],
                "correct_index": 1,
                "explanation": "PyTorch tensors behave like NumPy arrays but add GPU acceleration and automatic differentiation (autograd), which is what makes training neural networks practical.",
            },
            {
                "question": "What does calling `.backward()` do in a PyTorch training loop?",
                "options": [
                    "It undoes the last training step",
                    "It automatically computes the gradient of the loss with respect to every parameter in the network",
                    "It deletes the model entirely",
                    "It runs the forward pass a second time",
                ],
                "correct_index": 1,
                "explanation": "`.backward()` triggers autograd, PyTorch's automatic differentiation engine, which computes every gradient needed for backpropagation without those calculations being written by hand.",
            },
        ],
    },
    {
        "order": 8,
        "title": "Hugging Face Transformers: Using Pretrained Models",
        "theory_text": (
            "Hugging Face Transformers provides ready-to-use pretrained models, "
            "like BERT and GPT-style models, for tasks such as text "
            "classification, embeddings, and text generation, without needing to "
            "train one from scratch."
        ),
        "explanation_text": (
            "Training a large transformer model, the architecture covered in the "
            "Deep Learning track, from scratch requires enormous amounts of data "
            "and compute, far beyond what's practical for most projects. Hugging "
            "Face Transformers solves this by hosting thousands of models that "
            "have already been trained, often by research labs or companies with "
            "that scale of resources, and making them trivial to download and use "
            "directly in a few lines of Python.\n\n"
            "The simplest way to use one of these models is through a `pipeline`, "
            "a single object that bundles together the model and the "
            "preprocessing it needs, so passing in raw text immediately returns a "
            "usable result, for example a sentiment label, without manually "
            "handling tokenization or the model's raw numeric output.\n\n"
            "Under the hood, every model needs a tokenizer, which converts raw "
            "text into the numeric token IDs the model actually operates on, "
            "exactly matching the vocabulary the model was originally trained "
            "with. The `AutoTokenizer` and `AutoModel` classes automatically load "
            "the correct tokenizer and model architecture just from a model's "
            "name, without needing to know those implementation details in "
            "advance.\n\n"
            "Beyond using a model exactly as published, fine-tuning adapts a "
            "pretrained model to a specific task or dataset by continuing to "
            "train it, usually for a short time, on new examples, which tends to "
            "need far less data than training from scratch since the model "
            "already understands language in general. This pretrained-then-"
            "fine-tuned approach is why Hugging Face models are central to "
            "practical NLP and GenAI work: the heavy lifting of learning language "
            "itself has already been done, leaving only the much smaller task of "
            "adapting that knowledge to a specific use case."
        ),
        "example_code": (
            "from transformers import pipeline\n\n"
            "classifier = pipeline(\"sentiment-analysis\")\n"
            "result = classifier(\"This product completely changed how I work.\")\n"
            "print(result)\n"
            "# [{'label': 'POSITIVE', 'score': 0.9991}]\n\n"
            "# Using the tokenizer and model directly:\n"
            "from transformers import AutoTokenizer, AutoModel\n\n"
            "tokenizer = AutoTokenizer.from_pretrained(\"bert-base-uncased\")\n"
            "model = AutoModel.from_pretrained(\"bert-base-uncased\")\n\n"
            "tokens = tokenizer(\"Hello world\", return_tensors=\"pt\")\n"
            "outputs = model(**tokens)"
        ),
        "quiz": [
            {
                "question": "What problem does Hugging Face Transformers solve for most projects?",
                "options": [
                    "It makes training a large model from scratch faster, but still required",
                    "It provides already-trained models that can be used directly, avoiding the enormous data and compute needed to train one from scratch",
                    "It replaces the need for a tokenizer entirely",
                    "It only works for image data, never text",
                ],
                "correct_index": 1,
                "explanation": "Hugging Face hosts thousands of pretrained models, letting them be downloaded and used directly, which avoids the massive data and compute requirements of training a large model from scratch.",
            },
            {
                "question": "What does a tokenizer do before text is passed into a transformer model?",
                "options": [
                    "It translates the text into a different language",
                    "It converts raw text into the numeric token IDs the model was trained to understand",
                    "It deletes punctuation from the text permanently",
                    "It trains the model on that specific piece of text",
                ],
                "correct_index": 1,
                "explanation": "A tokenizer converts raw text into numeric token IDs matching the vocabulary the model was originally trained with, which is the format the model actually operates on.",
            },
        ],
    },
    {
        "order": 9,
        "title": "Requests: Calling APIs from Python",
        "theory_text": (
            "The Requests library is the standard way to call external APIs from "
            "Python, sending HTTP requests and handling their responses with a "
            "simple, readable interface."
        ),
        "explanation_text": (
            "Nearly every AI application eventually needs to talk to something "
            "outside itself: calling an LLM provider's API, fetching data from a "
            "third-party service, or hitting another team's internal API. All of "
            "these interactions happen over HTTP, the protocol the web runs on, "
            "and Requests is the library that makes sending those HTTP calls from "
            "Python straightforward.\n\n"
            "A GET request retrieves data from a URL, used for reading "
            "information, like fetching the current weather from a weather "
            "service's API. A POST request sends data to a URL, used for actions "
            "like submitting a question to a language model's API or creating a "
            "new record somewhere. Requests exposes both as simple function "
            "calls, `requests.get(url)` and `requests.post(url, json=data)`, that "
            "return a response object.\n\n"
            "That response object carries a status code, a number indicating "
            "whether the request succeeded, like 200 for success or 404 for "
            "not found, and a body, which for most modern APIs is JSON that can "
            "be parsed directly into a Python dictionary with `.json()`. Checking "
            "the status code before trusting the response body is good practice, "
            "since a failed request still returns a response object, just one "
            "carrying an error rather than the expected data.\n\n"
            "Headers are commonly used to pass an API key or authentication "
            "token along with a request, since most real APIs require proving who "
            "is making the call before returning any data. Nearly every example "
            "earlier in this track and in the Generative AI track that calls an "
            "external model's API, directly or through a library wrapping it, is "
            "built on exactly this pattern underneath."
        ),
        "example_code": (
            "import requests\n\n"
            "# GET request: reading data\n"
            "response = requests.get(\"https://api.example.com/weather\", params={\"city\": \"Hyderabad\"})\n"
            "if response.status_code == 200:\n"
            "    data = response.json()\n"
            "    print(data[\"temperature\"])\n\n"
            "# POST request: sending data, with an auth header\n"
            "headers = {\"Authorization\": \"Bearer YOUR_API_KEY\"}\n"
            "payload = {\"question\": \"What is the capital of France?\"}\n"
            "response = requests.post(\"https://api.example.com/ask\", json=payload, headers=headers)\n"
            "print(response.json())"
        ),
        "quiz": [
            {
                "question": "What is the difference between a GET and a POST request?",
                "options": [
                    "There is no real difference between them",
                    "GET retrieves data from a URL, while POST sends data to a URL, typically to perform an action or create something",
                    "POST can only be used for deleting data",
                    "GET requires an API key, while POST never does",
                ],
                "correct_index": 1,
                "explanation": "GET requests are used to read or retrieve data, while POST requests send data to the server, commonly to submit information or trigger an action.",
            },
            {
                "question": "Why should a response's status code be checked before trusting its body?",
                "options": [
                    "Status codes are only cosmetic and carry no real information",
                    "A failed request still returns a response object, so the status code indicates whether the request actually succeeded before the body is used",
                    "Checking the status code is required to send the request at all",
                    "The body is never returned unless the status code is checked first",
                ],
                "correct_index": 1,
                "explanation": "Even a failed request returns a response object, so checking the status code, like 200 for success or 404 for not found, confirms whether the response body actually contains the expected data.",
            },
        ],
    },
    {
        "order": 10,
        "title": "Pydantic: Data Validation with Type Hints",
        "theory_text": (
            "Pydantic validates and parses data using ordinary Python type hints, "
            "guaranteeing that a piece of data, like an incoming API request, "
            "actually matches the shape and types it's expected to have before "
            "the rest of the code touches it."
        ),
        "explanation_text": (
            "Data arriving from outside a program, like a JSON body from an API "
            "request, can't be trusted to be in the expected shape: a field "
            "might be missing, a number might arrive as a string, or an "
            "unexpected extra field might be present. Checking all of this "
            "manually with a series of if-statements for every field, on every "
            "endpoint, gets repetitive and error-prone quickly.\n\n"
            "Pydantic solves this by defining the expected shape of data as a "
            "class that inherits from `BaseModel`, with each field given a type "
            "hint, like `name: str` or `age: int`. Creating an instance of that "
            "class from incoming data automatically checks every field against "
            "its declared type, converting compatible values, like the string "
            "\"25\" into the integer 25, and raising a clear validation error "
            "immediately if a field is missing or simply can't match its "
            "expected type.\n\n"
            "Fields can also include their own constraints beyond just a type, "
            "requiring a string to be a certain length, a number to fall within a "
            "range, or a field to match a specific pattern, all declared "
            "directly alongside the type hint rather than checked separately "
            "afterward.\n\n"
            "This is exactly the validation mechanism that powers FastAPI, "
            "covered in the next topic: declaring a Pydantic model as a request "
            "body's type is what lets FastAPI automatically validate every "
            "incoming request and reject a malformed one with a clear error, "
            "before any of the endpoint's own code ever runs. Understanding "
            "Pydantic on its own makes it clear that FastAPI isn't doing "
            "anything mysterious there, it's relying directly on Pydantic "
            "models defined with the same type hints Python already uses "
            "everywhere else."
        ),
        "example_code": (
            "from pydantic import BaseModel, Field\n\n"
            "class PredictionRequest(BaseModel):\n"
            "    text: str = Field(min_length=1, max_length=500)\n"
            "    confidence_threshold: float = Field(default=0.5, ge=0.0, le=1.0)\n\n"
            "# Valid data: fields match, and types are coerced automatically\n"
            "request = PredictionRequest(text=\"Great product\", confidence_threshold=0.8)\n"
            "print(request.confidence_threshold)   # 0.8\n\n"
            "# Invalid data: raises a clear validation error\n"
            "bad_request = PredictionRequest(text=\"\", confidence_threshold=1.5)\n"
            "# pydantic.ValidationError: 2 validation errors for PredictionRequest"
        ),
        "quiz": [
            {
                "question": "How does Pydantic know what shape and types a piece of data should have?",
                "options": [
                    "It guesses based on the data's content alone",
                    "From a class that inherits from BaseModel, where each field is declared with an ordinary Python type hint",
                    "Pydantic cannot validate data at all, only convert it",
                    "By reading comments written in the code",
                ],
                "correct_index": 1,
                "explanation": "A Pydantic model declares its expected fields and their types using standard Python type hints, and creating an instance from incoming data automatically validates it against those declared types.",
            },
            {
                "question": "What is the connection between Pydantic and FastAPI?",
                "options": [
                    "They are unrelated, separate tools",
                    "FastAPI uses Pydantic models directly to validate incoming request bodies and reject malformed requests automatically",
                    "Pydantic replaces the need for FastAPI entirely",
                    "FastAPI only works with Pydantic for sending responses, never for validating requests",
                ],
                "correct_index": 1,
                "explanation": "FastAPI relies on Pydantic models to validate incoming request data: declaring a Pydantic model as a request body's type lets FastAPI automatically check and reject malformed requests before the endpoint's own code runs.",
            },
        ],
    },
    {
        "order": 11,
        "title": "Introduction to FastAPI",
        "theory_text": (
            "FastAPI is a modern Python web framework for building APIs, widely "
            "used to expose a trained Machine Learning model, or any other backend "
            "logic, so it can be called over the internet."
        ),
        "explanation_text": (
            "A trained model sitting in a Python script isn't useful to anyone else "
            "until it's reachable, and an API is how that happens: a defined set of "
            "URLs that other programs, a website's frontend, a mobile app, or "
            "another service, can send requests to and get a response back. FastAPI "
            "has become a especially popular choice for this in the AI/ML world "
            "because of how little code it takes to get something working, and how "
            "fast the resulting API actually runs.\n\n"
            "A FastAPI endpoint is defined as a regular Python function with a "
            "decorator specifying the URL path and the HTTP method, commonly GET for "
            "retrieving data or POST for submitting data. FastAPI also uses Python's "
            "type hints, covered in the Python track, to automatically validate "
            "incoming data: declaring a parameter as an int means FastAPI will "
            "automatically reject a request that sends text instead, with a clear "
            "error message, before your own code even runs.\n\n"
            "One of FastAPI's most distinctive features is that it automatically "
            "generates interactive API documentation, usually available at a "
            "/docs URL, letting anyone see exactly what endpoints exist, what data "
            "they expect, and even test them directly from a browser, without "
            "writing a single line of separate documentation.\n\n"
            "For serving a Machine Learning model specifically, a typical pattern "
            "is to load the trained model once when the API starts, then define an "
            "endpoint that accepts input data, passes it to the model's .predict() "
            "method, and returns the result as a JSON response, a pattern explored "
            "fully in this track's capstone topic."
        ),
        "example_code": (
            "from fastapi import FastAPI\n"
            "from pydantic import BaseModel\n\n"
            "app = FastAPI()\n\n"
            "class PredictionInput(BaseModel):\n"
            "    age: int\n\n"
            "@app.get(\"/\")\n"
            "def read_root():\n"
            "    return {\"message\": \"API is running\"}\n\n"
            "@app.post(\"/predict\")\n"
            "def predict(data: PredictionInput):\n"
            "    result = \"likely\" if data.age > 40 else \"unlikely\"\n"
            "    return {\"prediction\": result}"
        ),
        "quiz": [
            {
                "question": "Why is FastAPI a popular choice for serving a trained Machine Learning model?",
                "options": [
                    "It requires no Python code at all",
                    "It takes relatively little code to build, runs fast, and automatically validates incoming data using type hints",
                    "It can only be used for sending emails",
                    "It replaces the need to train a model entirely",
                ],
                "correct_index": 1,
                "explanation": "FastAPI is popular for ML APIs because it needs minimal code, performs well, and automatically validates request data based on Python type hints, catching bad input before your own logic runs.",
            },
            {
                "question": "What does FastAPI automatically generate for your API, available at a /docs URL?",
                "options": [
                    "A trained Machine Learning model",
                    "Interactive documentation showing available endpoints and letting you test them directly from a browser",
                    "A NumPy array of all requests received",
                    "Nothing is generated automatically",
                ],
                "correct_index": 1,
                "explanation": "FastAPI automatically builds interactive API documentation at /docs, showing every endpoint and letting you test requests directly from the browser without writing separate docs.",
            },
        ],
    },
    {
        "order": 12,
        "title": "Streamlit: Building Quick AI/ML Demos",
        "theory_text": (
            "Streamlit lets you turn a plain Python script into an interactive web "
            "app, without writing any HTML, CSS, or JavaScript, making it a fast way "
            "to demo an AI/ML project to someone who isn't going to read code."
        ),
        "explanation_text": (
            "A FastAPI endpoint is great for letting other programs talk to your "
            "model, but it isn't something a non-technical stakeholder can "
            "meaningfully look at. Streamlit fills that gap: it turns ordinary "
            "Python functions into visible, interactive web page elements, a text "
            "input, a slider, a button, a chart, with each one being just a single "
            "line of Python, like st.slider(\"Age\", 0, 100) to create an "
            "interactive slider control.\n\n"
            "What makes Streamlit especially approachable is its execution model: "
            "the entire script simply re-runs from top to bottom every time someone "
            "interacts with an element on the page, like moving a slider or "
            "clicking a button. This means you write your app almost like a "
            "regular, linear script, without needing to manually manage separate "
            "event handlers or wire up a page's state the way a typical web "
            "framework would require.\n\n"
            "This makes Streamlit especially well suited for quickly wrapping a "
            "trained model in a usable interface: a file uploader to accept an "
            "image, a call to the model's .predict() method, and a line displaying "
            "the result is often enough for a complete, working demo, built in "
            "well under an hour.\n\n"
            "Streamlit isn't generally meant to replace a production-grade "
            "frontend or a properly engineered API like FastAPI for serving real "
            "traffic at scale, but for internal tools, quick prototypes, and "
            "showing a working proof of concept to stakeholders, it's often the "
            "fastest path from a trained model to something people can actually "
            "click around in."
        ),
        "example_code": (
            "import streamlit as st\n\n"
            "st.title(\"Loan Approval Demo\")\n\n"
            "age = st.slider(\"Applicant age\", 18, 80, 30)\n"
            "income = st.number_input(\"Annual income\", min_value=0, value=50000)\n\n"
            "if st.button(\"Predict\"):\n"
            "    approved = age > 21 and income > 30000\n"
            "    st.write(\"Approved!\" if approved else \"Not approved.\")"
        ),
        "quiz": [
            {
                "question": "What makes Streamlit different from building a traditional web frontend?",
                "options": [
                    "It requires writing HTML, CSS, and JavaScript directly",
                    "It turns ordinary Python functions into interactive web elements, re-running the whole script on each interaction, without needing separate frontend code",
                    "It can only display static text with no interactivity",
                    "It replaces the need for Python entirely",
                ],
                "correct_index": 1,
                "explanation": "Streamlit lets you build an interactive app using only Python, with the entire script re-running on each interaction, avoiding the need to write HTML, CSS, or JavaScript, or manage a traditional frontend's event handling.",
            },
            {
                "question": "What is Streamlit generally best suited for, according to this topic?",
                "options": [
                    "Serving production traffic at massive scale as a replacement for FastAPI",
                    "Quickly building internal tools, prototypes, and demos to show a working proof of concept",
                    "Storing large amounts of data permanently",
                    "Training Machine Learning models faster than scikit-learn",
                ],
                "correct_index": 1,
                "explanation": "Streamlit shines for quick prototypes, internal tools, and demos, rather than as a replacement for a production-grade API or frontend built to handle real-world scale.",
            },
        ],
    },
    {
        "order": 13,
        "title": "Docker: Containerizing Python Applications",
        "theory_text": (
            "Docker packages an application together with everything it needs to "
            "run, its exact Python version, libraries, and system dependencies, "
            "into a single portable unit called a container, so it runs the same "
            "way on any machine."
        ),
        "explanation_text": (
            "\"It works on my machine\" is a common problem: an application might "
            "run fine on a developer's laptop but fail on a teammate's computer or "
            "on a production server, because of a different Python version, a "
            "missing system library, or a slightly different package version. "
            "Docker solves this by packaging the application and its entire "
            "environment together, so it behaves identically no matter where it "
            "runs.\n\n"
            "The starting point is a Dockerfile, a plain text file that lists the "
            "steps needed to build that environment: which base image to start "
            "from, usually a minimal Linux distribution with a specific Python "
            "version already installed, which files to copy in, which dependencies "
            "to install, and which command to run when the container starts. "
            "Running `docker build` reads this file and produces an image, a "
            "snapshot of that fully configured environment.\n\n"
            "An image is a blueprint; a container is a running instance of that "
            "blueprint, started with `docker run`. The same image can be used to "
            "start any number of containers, each an independent, isolated process "
            "with its own filesystem, but all built from the exact same "
            "environment, which is what guarantees consistency between a "
            "developer's machine, a teammate's machine, and a production server.\n\n"
            "For a FastAPI application like the one built earlier in this track, "
            "containerizing it means a Dockerfile that installs the project's "
            "dependencies and starts the app with uvicorn. Once that image is "
            "built, it can be run locally, handed to a teammate, or deployed to a "
            "cloud provider's container service, all without worrying about "
            "whether the right Python version or libraries are installed on "
            "whatever machine it ends up running on."
        ),
        "example_code": (
            "# Dockerfile\n"
            "FROM python:3.11-slim\n\n"
            "WORKDIR /app\n"
            "COPY requirements.txt .\n"
            "RUN pip install --no-cache-dir -r requirements.txt\n\n"
            "COPY . .\n\n"
            "CMD [\"uvicorn\", \"main:app\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]\n\n"
            "# Build and run from the terminal:\n"
            "# docker build -t my-fastapi-app .\n"
            "# docker run -p 8000:8000 my-fastapi-app"
        ),
        "quiz": [
            {
                "question": "What problem does Docker primarily solve?",
                "options": [
                    "It makes Python code run faster",
                    "It packages an application with its exact environment so it behaves identically regardless of which machine it runs on",
                    "It replaces the need for writing any code",
                    "It automatically trains machine learning models",
                ],
                "correct_index": 1,
                "explanation": "Docker bundles an application together with its dependencies and environment into a container, which eliminates inconsistencies between different machines, commonly described as the \"it works on my machine\" problem.",
            },
            {
                "question": "What is the difference between a Docker image and a Docker container?",
                "options": [
                    "There is no real difference, the terms are interchangeable",
                    "An image is a blueprint for an environment, and a container is a running instance started from that image",
                    "A container must be built before an image can be created from it",
                    "An image can only be used once, while a container can be reused",
                ],
                "correct_index": 1,
                "explanation": "An image is the packaged, static blueprint of an environment built from a Dockerfile, while a container is a running instance of that image, and any number of containers can be started from the same image.",
            },
        ],
    },
    {
        "order": 14,
        "title": "Pytest: Testing Python Code",
        "theory_text": (
            "Pytest is Python's most widely used testing framework, letting code "
            "be verified automatically by writing simple functions that check "
            "whether specific inputs produce the expected outputs."
        ),
        "explanation_text": (
            "Manually running an application and checking that it behaves "
            "correctly after every change doesn't scale as a project grows, it's "
            "slow, easy to forget, and easy to miss a case that quietly broke. "
            "Automated tests solve this by encoding those checks as code: a test "
            "runs part of the application with known inputs and verifies the "
            "output matches what's expected, and that same test can be re-run in "
            "seconds, as many times as needed, including automatically every time "
            "code changes.\n\n"
            "A pytest test is simply a function whose name starts with `test_`, "
            "placed in a file whose name starts with `test_`. Inside that "
            "function, an `assert` statement checks that some condition is true, "
            "for example that a function returns the value it's supposed to for a "
            "given input. Running the `pytest` command automatically discovers "
            "every such function across a project and reports which ones passed "
            "and which ones failed, along with exactly why a failing one didn't "
            "match what was expected.\n\n"
            "Fixtures are pytest's way of handling setup that multiple tests "
            "share, like creating a test database connection or a sample piece of "
            "data, so that repetitive setup code doesn't need to be duplicated "
            "inside every single test function.\n\n"
            "For a machine learning or API project, tests commonly check things "
            "like whether a FastAPI endpoint returns the expected status code and "
            "response shape for a given request, whether a data preprocessing "
            "function handles an edge case like an empty input correctly, or "
            "whether a model's prediction function returns an output in the "
            "expected format. Catching these kinds of issues automatically, before "
            "they reach production, is what makes testing worth the upfront effort "
            "of writing it."
        ),
        "example_code": (
            "# test_preprocessing.py\n"
            "def clean_text(text: str) -> str:\n"
            "    return text.strip().lower()\n\n"
            "def test_clean_text_removes_whitespace_and_lowercases():\n"
            "    assert clean_text(\"  Hello World  \") == \"hello world\"\n\n"
            "def test_clean_text_handles_empty_string():\n"
            "    assert clean_text(\"\") == \"\"\n\n"
            "# Run from the terminal:\n"
            "# pytest test_preprocessing.py -v"
        ),
        "quiz": [
            {
                "question": "In pytest, how does a test function typically check that code behaves as expected?",
                "options": [
                    "By printing the output for a human to read manually",
                    "By using an assert statement to check that a condition, like a function's return value, is true",
                    "By deleting the code if it finds a mistake",
                    "Pytest cannot check return values at all",
                ],
                "correct_index": 1,
                "explanation": "A pytest test function uses assert statements to verify that specific conditions hold, such as a function returning the exact value expected for a given input, and pytest reports which assertions pass or fail.",
            },
            {
                "question": "What is the purpose of a pytest fixture?",
                "options": [
                    "To intentionally make a test fail",
                    "To provide shared setup, like test data or a connection, so it doesn't need to be duplicated inside every test function",
                    "To replace the need for writing any test functions",
                    "To automatically deploy an application to production",
                ],
                "correct_index": 1,
                "explanation": "Fixtures handle setup that multiple tests need in common, such as sample data or a test database connection, avoiding repetitive setup code across tests.",
            },
        ],
    },
    {
        "order": 15,
        "title": "MLflow: Tracking Experiments and Models",
        "theory_text": (
            "MLflow tracks machine learning experiments, recording the parameters, "
            "metrics, and resulting model file for each training run, so different "
            "attempts can be compared and the best one easily retrieved later."
        ),
        "explanation_text": (
            "Training a machine learning model usually isn't a single attempt, "
            "it's dozens of runs with different parameters, different features, or "
            "different algorithms, each producing a different accuracy score. "
            "Keeping track of which run used which settings and which one actually "
            "performed best, especially across a team or over weeks of work, "
            "quickly becomes unmanageable without a dedicated tool.\n\n"
            "MLflow Tracking addresses this directly: wrapping a training script "
            "with a few MLflow calls automatically logs the parameters used for "
            "that run, like the learning rate or number of trees, the resulting "
            "metrics, like accuracy or loss, and the trained model file itself. "
            "Each of these logged runs shows up in the MLflow UI, a web dashboard "
            "where runs can be compared side by side, sorted by whichever metric "
            "matters, and inspected in detail.\n\n"
            "Beyond just logging, MLflow's Model Registry provides a structured "
            "way to manage which model version is currently considered the best, "
            "moving a specific logged model into stages like \"staging\" or "
            "\"production\" as it's validated and approved, which gives a clear, "
            "traceable answer to \"which exact model is currently being served, "
            "and how was it trained?\"\n\n"
            "This matters because a model that performs well today was the result "
            "of a specific combination of data, code, and parameters, and without "
            "tracking that combination, reproducing or even understanding why a "
            "model worked well becomes guesswork. MLflow turns that into a "
            "searchable, comparable record instead of something scattered across "
            "notebooks and memory."
        ),
        "example_code": (
            "import mlflow\n"
            "from sklearn.ensemble import RandomForestClassifier\n"
            "from sklearn.metrics import accuracy_score\n\n"
            "with mlflow.start_run():\n"
            "    n_estimators = 100\n"
            "    mlflow.log_param(\"n_estimators\", n_estimators)\n\n"
            "    model = RandomForestClassifier(n_estimators=n_estimators)\n"
            "    model.fit(X_train, y_train)\n\n"
            "    predictions = model.predict(X_test)\n"
            "    accuracy = accuracy_score(y_test, predictions)\n"
            "    mlflow.log_metric(\"accuracy\", accuracy)\n\n"
            "    mlflow.sklearn.log_model(model, \"model\")\n\n"
            "# View and compare all logged runs:\n"
            "# mlflow ui"
        ),
        "quiz": [
            {
                "question": "What does MLflow Tracking primarily help with?",
                "options": [
                    "It automatically picks the best model architecture",
                    "It logs the parameters, metrics, and resulting model for each training run, making different runs comparable later",
                    "It replaces the need to train a model at all",
                    "It only works with deep learning frameworks",
                ],
                "correct_index": 1,
                "explanation": "MLflow Tracking records the parameters, metrics, and model artifact for each training run, so different attempts can be compared side by side in the MLflow UI.",
            },
            {
                "question": "What does MLflow's Model Registry provide beyond basic tracking?",
                "options": [
                    "A way to delete old training data permanently",
                    "A structured way to manage which logged model version is currently in staging or production",
                    "A replacement for scikit-learn's model classes",
                    "Automatic hyperparameter tuning with no logging involved",
                ],
                "correct_index": 1,
                "explanation": "The Model Registry lets a specific logged model be moved through stages like staging and production, giving a clear, traceable record of which exact model is currently being served.",
            },
        ],
    },
    {
        "order": 16,
        "title": "Airflow: Orchestrating Data and ML Pipelines",
        "theory_text": (
            "Airflow schedules and runs multi-step pipelines, like a sequence of "
            "data-processing and model-training tasks, making sure each step runs "
            "in the correct order, on a schedule, and automatically retries or "
            "alerts if a step fails."
        ),
        "explanation_text": (
            "A real machine learning pipeline is rarely a single script, it's "
            "usually a sequence of dependent steps: pull new data from a source, "
            "clean and transform it, retrain a model, evaluate it, and only then "
            "deploy it if it passes some quality check. Running this manually "
            "every day, or writing a single fragile script to do it, becomes "
            "unreliable quickly, especially once a step occasionally fails and "
            "needs to be retried without rerunning everything from scratch.\n\n"
            "Airflow represents a pipeline as a DAG, a directed acyclic graph, "
            "where each node is a task and the edges define which tasks must "
            "finish before others can start. This explicitly captures "
            "dependencies: a model-training task can be defined to only run after "
            "the data-cleaning task it depends on has completed successfully, "
            "rather than relying on a fixed sleep or assuming everything before it "
            "already finished.\n\n"
            "Airflow runs these DAGs on a schedule, like daily or hourly, through "
            "its scheduler, and its web UI shows exactly which tasks in a run "
            "succeeded, which failed, and how long each one took, making it easy "
            "to spot exactly where a pipeline broke rather than digging through "
            "logs from a single monolithic script. If a task fails, Airflow can "
            "automatically retry it a configured number of times before alerting "
            "someone that the pipeline needs attention.\n\n"
            "For an AI or ML workflow, Airflow is commonly used to orchestrate the "
            "steps that happen before a model is even trained, pulling in fresh "
            "data on a schedule, validating and cleaning it, and kicking off "
            "retraining, which is a distinct concern from Celery's job of handling "
            "a single background task triggered by a user's request."
        ),
        "example_code": (
            "from airflow import DAG\n"
            "from airflow.operators.python import PythonOperator\n"
            "from datetime import datetime\n\n"
            "def extract_data(): ...\n"
            "def clean_data(): ...\n"
            "def train_model(): ...\n\n"
            "with DAG(\n"
            "    dag_id=\"daily_model_retraining\",\n"
            "    schedule=\"@daily\",\n"
            "    start_date=datetime(2026, 1, 1),\n"
            ") as dag:\n"
            "    extract = PythonOperator(task_id=\"extract\", python_callable=extract_data)\n"
            "    clean = PythonOperator(task_id=\"clean\", python_callable=clean_data)\n"
            "    train = PythonOperator(task_id=\"train\", python_callable=train_model)\n\n"
            "    extract >> clean >> train"
        ),
        "quiz": [
            {
                "question": "What does Airflow use a DAG for?",
                "options": [
                    "To store the trained model file",
                    "To represent a pipeline's tasks and the dependencies between them, so each task runs only after the ones it depends on have completed",
                    "To replace the need for Python code entirely",
                    "To send background tasks to a message broker",
                ],
                "correct_index": 1,
                "explanation": "A DAG, directed acyclic graph, captures which tasks depend on which others, letting Airflow run each task in the correct order and only after its dependencies have succeeded.",
            },
            {
                "question": "How does Airflow's role differ from Celery's role covered in the next topic?",
                "options": [
                    "They are identical tools with no real difference",
                    "Airflow orchestrates and schedules multi-step pipelines like data and retraining workflows, while Celery runs background tasks triggered by individual user requests",
                    "Celery is used only for scheduling, while Airflow only sends emails",
                    "Airflow cannot retry a failed task under any circumstances",
                ],
                "correct_index": 1,
                "explanation": "Airflow is built for scheduling and orchestrating multi-step pipelines with dependencies between steps, while Celery focuses on offloading a single slow task from an API request to a background worker.",
            },
        ],
    },
    {
        "order": 17,
        "title": "Multithreading vs Multiprocessing",
        "theory_text": (
            "Python offers two different ways to do more than one thing at once: "
            "threads, which run inside the same process and share memory, and "
            "processes, which run as fully separate copies of the Python "
            "interpreter. They solve different problems, and picking the wrong "
            "one is a common source of code that doesn't actually get faster."
        ),
        "explanation_text": (
            "A thread is a lightweight unit of execution that lives inside a "
            "process and shares that process's memory with every other thread in "
            "it. A process is a separate, independent program with its own "
            "memory space and its own Python interpreter. Starting a new process "
            "costs more time and memory than starting a new thread, but processes "
            "don't share memory with each other, so they can't accidentally step "
            "on each other's data.\n\n"
            "The detail that decides when to use which is CPython's Global "
            "Interpreter Lock, usually just called the GIL. It allows only one "
            "thread in a process to execute Python bytecode at any given moment, "
            "even on a machine with many CPU cores. That means spinning up more "
            "threads doesn't make CPU-heavy Python code, like a tight numerical "
            "loop, run any faster, since the threads are still taking turns on "
            "one core.\n\n"
            "Where threads genuinely help is I/O-bound work: tasks that spend "
            "most of their time waiting on something external, like a network "
            "response, a file read, or a database query. A thread releases the "
            "GIL while it's waiting, so other threads can run during that wait. "
            "Calling ten different APIs is a good fit for threads, since each "
            "call spends almost all its time waiting rather than computing.\n\n"
            "Where processes help is CPU-bound work: tasks that spend their time "
            "actually computing, like resizing a large batch of images or running "
            "a heavy preprocessing step over a big dataset. Since each process "
            "has its own interpreter and its own GIL, multiple processes can run "
            "on multiple CPU cores at the same time, giving real parallelism. The "
            "trade-off is that processes can't share Python objects directly; "
            "passing data between them means explicitly sending copies through "
            "a queue or pipe, which has its own overhead.\n\n"
            "A simple rule of thumb: if a task is mostly waiting, reach for "
            "threading (or async/await, covered next). If a task is mostly "
            "computing, reach for multiprocessing."
        ),
        "example_code": (
            "import threading\n"
            "import multiprocessing\n"
            "import time\n\n"
            "def download_file(name):\n"
            "    print(f\"starting {name}\")\n"
            "    time.sleep(2)  # stands in for a slow network call\n"
            "    print(f\"finished {name}\")\n\n"
            "# Threading: good fit, since each call mostly just waits\n"
            "threads = [threading.Thread(target=download_file, args=(f\"file{i}\",)) for i in range(3)]\n"
            "for t in threads:\n"
            "    t.start()\n"
            "for t in threads:\n"
            "    t.join()\n\n"
            "def square_all(numbers):\n"
            "    return [n * n for n in numbers]\n\n"
            "# Multiprocessing: good fit, since this is pure computation\n"
            "if __name__ == \"__main__\":\n"
            "    with multiprocessing.Pool(processes=4) as pool:\n"
            "        chunks = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\n"
            "        results = pool.map(square_all, chunks)\n"
            "        print(results)"
        ),
        "quiz": [
            {
                "question": "Why doesn't adding more threads speed up a CPU-heavy Python loop?",
                "options": [
                    "Python doesn't allow more than one thread to be created",
                    "The Global Interpreter Lock (GIL) allows only one thread to execute Python bytecode at a time, so extra threads don't add real computing power",
                    "Threads can only be used for printing to the screen",
                    "Multiprocessing is required before any thread can start",
                ],
                "correct_index": 1,
                "explanation": "CPython's GIL means only one thread runs Python bytecode at once, so threads don't provide real parallelism for CPU-bound work; they help mainly when a task is waiting on something, like I/O.",
            },
            {
                "question": "A program needs to call 20 different external APIs and process the responses. Which approach fits best?",
                "options": [
                    "Multiprocessing, since this is CPU-bound work",
                    "Threading (or async/await), since the program spends most of its time waiting on network responses rather than computing",
                    "Neither; this can only be done one call at a time",
                    "A single process with no concurrency at all, since that is always fastest",
                ],
                "correct_index": 1,
                "explanation": "Calling external APIs is I/O-bound: most of the time is spent waiting on a response, which is exactly where threads (or async/await) help, since the GIL is released during that wait.",
            },
        ],
    },
    {
        "order": 18,
        "title": "Async/Await: Writing Asynchronous Python",
        "theory_text": (
            "async/await is Python's built-in way of writing concurrent code "
            "that runs on a single thread. It's especially well suited to AI "
            "applications that call several external APIs, like multiple LLM "
            "requests, and don't want to wait for each one to finish before "
            "starting the next."
        ),
        "explanation_text": (
            "A function defined with async def is called a coroutine. Calling "
            "it doesn't run it immediately; it creates a coroutine object that "
            "has to be scheduled and run by an event loop, which is the piece "
            "that keeps track of all the pending coroutines and decides which "
            "one runs next. Inside a coroutine, the await keyword marks a point "
            "where the code is waiting on something, like a network response, "
            "and is willing to let the event loop run a different coroutine "
            "until that something is ready.\n\n"
            "This is a different mechanism from threading. With threads, the "
            "operating system can pause a thread and switch to another one at "
            "almost any point, which is called preemptive switching. With "
            "async/await, everything runs on a single thread, and switching "
            "between tasks only happens cooperatively, at an await point, "
            "never in the middle of a line of code. That makes async code "
            "easier to reason about, since two pieces of code never run at "
            "literally the same instant and interfere with each other's "
            "variables.\n\n"
            "The real benefit shows up when multiple independent awaits are run "
            "together. asyncio.gather() takes several coroutines and runs them "
            "concurrently: instead of waiting for the first API call to fully "
            "finish before starting the second, both calls are in flight at "
            "once, and the total time is close to the slowest single call "
            "rather than the sum of all of them.\n\n"
            "A common mistake is mixing in a blocking call, like time.sleep() "
            "or a plain synchronous requests.get(), inside an async function. "
            "Those don't hand control back to the event loop, so they freeze "
            "every other coroutine too. The fix is to use the async-aware "
            "version instead, like asyncio.sleep() or an async HTTP client.\n\n"
            "Put together with the previous topic: multiprocessing gives real "
            "parallelism for CPU-bound work across cores; threading and "
            "async/await both help with I/O-bound work, waiting on something "
            "external, with async/await doing it on a single thread instead of "
            "several."
        ),
        "example_code": (
            "import asyncio\n"
            "import time\n\n"
            "async def call_model(name, delay):\n"
            "    print(f\"calling {name}\")\n"
            "    await asyncio.sleep(delay)  # stands in for an LLM API call\n"
            "    print(f\"got response from {name}\")\n"
            "    return f\"{name} result\"\n\n"
            "async def main():\n"
            "    start = time.time()\n"
            "    results = await asyncio.gather(\n"
            "        call_model(\"model_a\", 2),\n"
            "        call_model(\"model_b\", 2),\n"
            "        call_model(\"model_c\", 2),\n"
            "    )\n"
            "    print(results)\n"
            "    print(f\"total time: {time.time() - start:.1f}s\")  # ~2s, not ~6s\n\n"
            "asyncio.run(main())"
        ),
        "quiz": [
            {
                "question": "What does the await keyword actually do inside an async function?",
                "options": [
                    "It starts a brand new operating system thread",
                    "It marks a point where the coroutine is waiting on something and lets the event loop run other coroutines in the meantime",
                    "It permanently blocks every other coroutine until this one is completely done",
                    "It converts the function into a multiprocessing worker",
                ],
                "correct_index": 1,
                "explanation": "await hands control back to the event loop while the current coroutine is waiting, so other coroutines can make progress, rather than freezing the whole program.",
            },
            {
                "question": "Why does calling asyncio.gather() on three API calls that each take 2 seconds finish in about 2 seconds instead of 6?",
                "options": [
                    "Because each call runs on a separate CPU core",
                    "Because the three calls run concurrently on the event loop: while one is waiting on its response, the others can proceed",
                    "Because asyncio.gather() skips two of the three calls",
                    "Because the calls are cached from a previous run",
                ],
                "correct_index": 1,
                "explanation": "asyncio.gather() runs the coroutines concurrently rather than one after another, so the total time is close to the slowest individual call rather than the sum of all three.",
            },
        ],
    },
    {
        "order": 19,
        "title": "Celery: Background Tasks and Async Job Processing",
        "theory_text": (
            "Celery is a task queue that lets slow or resource-intensive work, like "
            "a large model inference or a long agent run, be handled in the "
            "background instead of making a user wait for an API request to finish."
        ),
        "explanation_text": (
            "An API endpoint is generally expected to respond quickly. If a request "
            "to an endpoint built with FastAPI triggers a task that takes two "
            "minutes, like running a large batch of predictions or a multi-step "
            "agent workflow, having the user's request simply wait that whole time "
            "is a poor experience, and can even cause the connection to time out "
            "entirely before a response is ever sent.\n\n"
            "Celery solves this by separating the request from the actual work. "
            "Instead of running the slow task directly inside the API endpoint, the "
            "endpoint hands the task off to Celery and immediately responds to the "
            "user, often with a task ID they can check back with later. The actual "
            "work happens separately, in one or more worker processes running "
            "independently from the API itself.\n\n"
            "Tasks are passed to these workers through a message broker, commonly "
            "Redis or RabbitMQ, which acts as a queue: the API adds a task to the "
            "queue, and whichever worker is free next picks it up and runs it. This "
            "setup also makes it straightforward to scale, since adding more worker "
            "processes lets more tasks run at the same time without changing the "
            "API itself at all.\n\n"
            "For AI applications specifically, this pattern shows up constantly: "
            "generating a long document, running a lengthy agent workflow with "
            "several tool calls, or processing a large file upload are all good "
            "candidates for a Celery background task rather than something a user "
            "waits on directly, which is exactly the kind of production concern "
            "that becomes relevant once a project moves beyond a prototype."
        ),
        "example_code": (
            "from celery import Celery\n\n"
            "celery_app = Celery(\"tasks\", broker=\"redis://localhost:6379/0\")\n\n"
            "@celery_app.task\n"
            "def run_long_agent_task(question: str) -> str:\n"
            "    # imagine a multi-step agent workflow running here\n"
            "    return f\"Answer for: {question}\"\n\n"
            "# In a FastAPI endpoint:\n"
            "# result = run_long_agent_task.delay(question)\n"
            "# return {\"task_id\": result.id}"
        ),
        "quiz": [
            {
                "question": "What problem does Celery solve for an API handling a slow task?",
                "options": [
                    "It makes the task run faster by itself",
                    "It separates the slow work from the request, letting the API respond immediately while a background worker handles the actual task",
                    "It removes the need for any API at all",
                    "It trains a Machine Learning model automatically",
                ],
                "correct_index": 1,
                "explanation": "Celery hands off slow or long-running work to separate background worker processes, letting the API respond to the user right away instead of making them wait for the task to finish.",
            },
            {
                "question": "What role does a message broker, like Redis or RabbitMQ, play in a Celery setup?",
                "options": [
                    "It trains the Machine Learning model being used",
                    "It acts as a queue, holding tasks until a free worker process picks them up and runs them",
                    "It replaces the need for a database",
                    "It directly serves the API's HTTP requests",
                ],
                "correct_index": 1,
                "explanation": "The message broker acts as the queue between the API and the worker processes, holding tasks until a worker is available to pick them up and execute them.",
            },
        ],
    },
    {
        "order": 20,
        "title": "Capstone: Serving an ML Model with FastAPI",
        "theory_text": (
            "Bringing this track together, a complete, minimal ML service "
            "involves training a model with scikit-learn, saving it to disk, "
            "loading it once when a FastAPI app starts, and exposing a prediction "
            "endpoint that validates input and returns the model's output."
        ),
        "explanation_text": (
            "The first step happens offline, before the API ever runs: train a "
            "model using the scikit-learn workflow covered earlier in this track, "
            "then save the trained model to a file, commonly using a library like "
            "joblib, so it doesn't need to be retrained every time the API starts "
            "up.\n\n"
            "When the FastAPI application starts, it loads that saved model file "
            "once into memory. This is an important detail: loading the model "
            "inside the prediction endpoint itself would mean reloading it from "
            "disk on every single request, which is unnecessarily slow. Loading it "
            "once at startup means every request can reuse the same, already-loaded "
            "model.\n\n"
            "The prediction endpoint itself follows the pattern introduced in the "
            "FastAPI topic: it accepts input data defined through a Pydantic model, "
            "which automatically validates the incoming request, passes that data "
            "to the loaded model's .predict() method, and returns the result as a "
            "JSON response that any client, a website, another service, or the "
            "Streamlit demo from earlier in this track, can consume.\n\n"
            "This pattern, train once offline, load once at startup, predict on "
            "each request, is the foundation underneath the vast majority of "
            "real-world ML services, whether the model is a simple scikit-learn "
            "classifier like the one used here, or a deep learning model from the "
            "frameworks covered in the Deep Learning track. From here, the "
            "production concerns from the previous topic, like moving slow "
            "predictions into a Celery background task, build directly on top of "
            "this same basic structure."
        ),
        "example_code": (
            "# train_model.py (run once, offline)\n"
            "from sklearn.linear_model import LogisticRegression\n"
            "import joblib\n\n"
            "X = [[25], [45], [35], [50], [23], [60]]\n"
            "y = [0, 1, 0, 1, 0, 1]\n"
            "model = LogisticRegression().fit(X, y)\n"
            "joblib.dump(model, \"model.joblib\")\n\n"
            "# main.py (the FastAPI app)\n"
            "from fastapi import FastAPI\n"
            "from pydantic import BaseModel\n"
            "import joblib\n\n"
            "app = FastAPI()\n"
            "model = joblib.load(\"model.joblib\")\n\n"
            "class PredictInput(BaseModel):\n"
            "    age: int\n\n"
            "@app.post(\"/predict\")\n"
            "def predict(data: PredictInput):\n"
            "    prediction = model.predict([[data.age]])\n"
            "    return {\"prediction\": int(prediction[0])}"
        ),
        "quiz": [
            {
                "question": "Why does the FastAPI app load the trained model once at startup, rather than inside the prediction endpoint?",
                "options": [
                    "It makes no difference either way",
                    "Loading inside the endpoint would reload the model from disk on every single request, which is unnecessarily slow",
                    "FastAPI does not allow loading files inside endpoints",
                    "The model can only be loaded once per day",
                ],
                "correct_index": 1,
                "explanation": "Loading the model once when the app starts means every incoming request can reuse the same already-loaded model in memory, avoiding the overhead of reloading it from disk repeatedly.",
            },
            {
                "question": "What is the overall pattern this capstone demonstrates for serving a Machine Learning model?",
                "options": [
                    "Train the model inside every API request",
                    "Train the model once offline, load it once when the API starts, and run .predict() on each incoming request",
                    "Only use the model directly in a Jupyter notebook, never in an API",
                    "Retrain the model from scratch on every prediction",
                ],
                "correct_index": 1,
                "explanation": "The capstone follows the standard pattern of training a model once offline, loading it once at API startup, and then using it to predict on each incoming request, which underlies most real-world ML services.",
            },
        ],
    },
]
