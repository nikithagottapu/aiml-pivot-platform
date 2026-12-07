"""Content for the SQL track.

Hands-on like Python Frameworks, but with a twist: since Python's sqlite3
module is part of the standard library and ships with Pyodide, most topics
here get real, live, in-browser query practice, not just a static example,
which isn't possible for topics needing a network connection or an external
package. Conceptual topics (what a relational database is) and the one topic
needing a package not guaranteed to be preloadable in a browser sandbox
(SQLAlchemy) get a theory + worked example instead.
"""

SQL_TOPICS_DATA = [
    {
        "order": 1,
        "title": "What is a Relational Database?",
        "theory_text": (
            "A relational database stores data in tables made up of rows and "
            "columns, with relationships between different tables defined "
            "through shared key values, rather than keeping everything in one "
            "large, flat collection."
        ),
        "explanation_text": (
            "A table is the basic unit of storage in a relational database, "
            "structured much like a spreadsheet: each column has a fixed name "
            "and a specific data type, like text or a number, and each row is a "
            "single record holding a value for every one of those columns. A "
            "table of customers, for example, might have columns for an id, a "
            "name, and an email address, with each row representing one actual "
            "customer.\n\n"
            "Rather than storing every possible fact about a customer, "
            "including every order they've ever placed, inside that one "
            "customer table, data is split across multiple related tables, a "
            "customers table and a separate orders table, for instance, with "
            "each order row referencing which customer it belongs to through a "
            "shared id value. This avoids repeating the customer's full details "
            "on every single one of their orders, and is what makes the "
            "database \"relational\": tables relate to each other through these "
            "shared key values rather than duplicating data across the "
            "board.\n\n"
            "A primary key is a column, usually an id, whose value uniquely "
            "identifies each row in a table, no two rows can share the same "
            "primary key value. A foreign key is a column in one table that "
            "holds a primary key value from another table, which is exactly "
            "what creates the link between them, an order's customer_id column "
            "being a foreign key referencing the customers table's primary "
            "key.\n\n"
            "SQL, Structured Query Language, is the language used to define "
            "these tables and to ask questions of the data stored in them, "
            "retrieving specific rows, combining data across related tables, and "
            "adding, changing, or removing records, which is exactly what the "
            "rest of this track covers hands-on."
        ),
        "example_code": (
            "-- A customers table\n"
            "-- id | name          | email\n"
            "-- 1  | Alice Chen    | alice@example.com\n"
            "-- 2  | Marcus Reyes  | marcus@example.com\n\n"
            "-- An orders table, linked via customer_id (a foreign key)\n"
            "-- id | customer_id | item       | amount\n"
            "-- 1  | 1           | Headphones | 59.99\n"
            "-- 2  | 1           | Keyboard   | 89.00\n"
            "-- 3  | 2           | Monitor    | 210.00\n\n"
            "-- customer_id in orders references id in customers,\n"
            "-- which is how the two tables relate to each other."
        ),
        "quiz": [
            {
                "question": "Why is customer data typically split across separate tables, like customers and orders, rather than stored together in one table?",
                "options": [
                    "SQL does not support more than one table",
                    "It avoids repeating a customer's full details on every single one of their orders, with tables related through shared key values instead",
                    "It makes the database slower on purpose",
                    "Separate tables cannot ever be linked together",
                ],
                "correct_index": 1,
                "explanation": "Splitting data into related tables avoids duplicating information, like a customer's full details, across every related record, and the tables are connected through shared key values instead.",
            },
            {
                "question": "What is a foreign key?",
                "options": [
                    "A column that must always be left empty",
                    "A column in one table that holds a primary key value from another table, creating a link between them",
                    "The very first column defined in any table",
                    "A password used to access the database",
                ],
                "correct_index": 1,
                "explanation": "A foreign key is a column whose values reference a primary key in another table, which is exactly what establishes the relationship between the two tables.",
            },
        ],
    },
    {
        "order": 2,
        "title": "SELECT, WHERE, and Filtering Data",
        "theory_text": (
            "SELECT retrieves data from a table, choosing which columns to "
            "return, and WHERE filters which rows are included, based on a "
            "condition each row must satisfy."
        ),
        "explanation_text": (
            "A basic query starts with SELECT followed by the columns wanted, "
            "or a single asterisk (*) to mean every column, then FROM followed "
            "by the name of the table to pull data from. Running `SELECT name, "
            "email FROM customers` returns just those two columns for every row "
            "in the customers table, in whatever order they happen to be "
            "stored.\n\n"
            "Most of the time, only some rows are actually wanted, not every "
            "single one, and that's exactly what a WHERE clause is for: adding "
            "`WHERE amount > 100` to a query against the orders table returns "
            "only the rows where that condition is true, every other row is "
            "simply excluded from the result. Conditions can use the usual "
            "comparisons, equals, greater than, less than, and can be combined "
            "with AND and OR to filter on more than one condition at once, like "
            "`WHERE amount > 100 AND item = 'Monitor'`.\n\n"
            "Two particularly useful WHERE conditions are LIKE, for matching a "
            "text pattern, such as `WHERE name LIKE 'A%'` to find every name "
            "starting with the letter A, and IN, for checking whether a value "
            "matches any one of a list, such as `WHERE item IN ('Monitor', "
            "'Keyboard')` rather than writing out several OR conditions by "
            "hand.\n\n"
            "ORDER BY controls the order results come back in, ascending by "
            "default or descending with DESC added, and LIMIT caps how many "
            "rows are returned, useful for pulling back just the top few "
            "results from a much larger table rather than every matching row at "
            "once."
        ),
        "example_code": (
            "SELECT name, email FROM customers;\n\n"
            "SELECT * FROM orders WHERE amount > 100;\n\n"
            "SELECT item, amount FROM orders\n"
            "WHERE item IN ('Monitor', 'Keyboard')\n"
            "ORDER BY amount DESC\n"
            "LIMIT 5;"
        ),
        "practice": {
            "instructions": (
                "A products table has been created and filled with sample rows (name, category, price). "
                "Write a query that selects the name and price of every product in the 'Electronics' category "
                "with a price greater than 50, ordered by price from highest to lowest."
            ),
            "starter_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE products (name TEXT, category TEXT, price REAL)\")\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO products VALUES (?, ?, ?)\",\n"
                "    [\n"
                "        (\"Headphones\", \"Electronics\", 59.99),\n"
                "        (\"Desk Lamp\", \"Home\", 24.50),\n"
                "        (\"Monitor\", \"Electronics\", 210.00),\n"
                "        (\"Mouse\", \"Electronics\", 15.00),\n"
                "        (\"Keyboard\", \"Electronics\", 89.00),\n"
                "    ],\n"
                ")\n"
                "conn.commit()\n\n"
                "# Write your SELECT query here\n"
                "query = \"\"\n"
                "for row in cursor.execute(query):\n"
                "    print(row)\n"
            ),
            "solution_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE products (name TEXT, category TEXT, price REAL)\")\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO products VALUES (?, ?, ?)\",\n"
                "    [\n"
                "        (\"Headphones\", \"Electronics\", 59.99),\n"
                "        (\"Desk Lamp\", \"Home\", 24.50),\n"
                "        (\"Monitor\", \"Electronics\", 210.00),\n"
                "        (\"Mouse\", \"Electronics\", 15.00),\n"
                "        (\"Keyboard\", \"Electronics\", 89.00),\n"
                "    ],\n"
                ")\n"
                "conn.commit()\n\n"
                "query = (\n"
                "    \"SELECT name, price FROM products \"\n"
                "    \"WHERE category = 'Electronics' AND price > 50 \"\n"
                "    \"ORDER BY price DESC\"\n"
                ")\n"
                "for row in cursor.execute(query):\n"
                "    print(row)\n"
            ),
        },
        "quiz": [
            {
                "question": "What does adding a WHERE clause to a SELECT query do?",
                "options": [
                    "It changes which columns are returned, never which rows",
                    "It filters the results to only the rows that satisfy the given condition",
                    "It deletes rows that don't match the condition",
                    "It sorts the results alphabetically",
                ],
                "correct_index": 1,
                "explanation": "WHERE filters which rows are included in the result based on a condition, excluding every row that doesn't satisfy it, without changing which columns are selected.",
            },
            {
                "question": "What is the difference between ORDER BY and LIMIT?",
                "options": [
                    "They do the same thing",
                    "ORDER BY controls the order results are returned in, while LIMIT caps the total number of rows returned",
                    "LIMIT sorts the data, while ORDER BY filters it",
                    "ORDER BY can only be used with WHERE, never alone",
                ],
                "correct_index": 1,
                "explanation": "ORDER BY determines the sequence results come back in, ascending by default or descending with DESC, while LIMIT restricts how many rows are included in the result, independent of the sort order.",
            },
        ],
    },
    {
        "order": 3,
        "title": "Sorting and Aggregating with GROUP BY",
        "theory_text": (
            "Aggregate functions, like COUNT, SUM, and AVG, compute a single "
            "summary value across many rows, and GROUP BY applies that "
            "computation separately to each distinct group of rows rather than "
            "to the whole table at once."
        ),
        "explanation_text": (
            "An aggregate function collapses many rows down into one number: "
            "COUNT(*) returns how many rows matched, SUM(amount) adds up a "
            "numeric column across every matching row, AVG(amount) computes the "
            "average, and MIN/MAX return the smallest or largest value present. "
            "Used alone, `SELECT SUM(amount) FROM orders` returns a single "
            "total across the entire table.\n\n"
            "GROUP BY changes this from one overall total into one total per "
            "distinct value in a chosen column: `SELECT customer_id, "
            "SUM(amount) FROM orders GROUP BY customer_id` computes a separate "
            "sum for each individual customer, rather than one grand total "
            "across everyone, which is exactly the kind of question, \"how much "
            "has each customer spent,\" that a single ungrouped aggregate can't "
            "answer.\n\n"
            "HAVING filters groups after they've been aggregated, which is "
            "different from WHERE, which filters individual rows before any "
            "grouping happens. `GROUP BY customer_id HAVING SUM(amount) > 100` "
            "keeps only the customers whose total spend exceeds 100, a "
            "condition that only makes sense to check after the sum for each "
            "group has already been computed, which is exactly why HAVING "
            "exists as a separate clause from WHERE.\n\n"
            "This pattern, grouping and aggregating, is extremely common "
            "whenever a summary rather than individual records is wanted: total "
            "sales per product category, the number of orders per day, or the "
            "average rating per item are all naturally answered with GROUP BY "
            "rather than by pulling back every individual row and summarizing "
            "them manually afterward."
        ),
        "example_code": (
            "SELECT customer_id, SUM(amount) AS total_spent\n"
            "FROM orders\n"
            "GROUP BY customer_id\n"
            "HAVING SUM(amount) > 100\n"
            "ORDER BY total_spent DESC;\n\n"
            "SELECT category, COUNT(*) AS num_products, AVG(price) AS avg_price\n"
            "FROM products\n"
            "GROUP BY category;"
        ),
        "practice": {
            "instructions": (
                "An orders table has been created with sample rows (customer_id, item, amount). "
                "Write a query that returns each customer_id along with their total amount spent (as total_spent), "
                "including only customers whose total exceeds 100, ordered by total_spent descending."
            ),
            "starter_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE orders (customer_id INTEGER, item TEXT, amount REAL)\")\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO orders VALUES (?, ?, ?)\",\n"
                "    [\n"
                "        (1, \"Headphones\", 59.99),\n"
                "        (1, \"Keyboard\", 89.00),\n"
                "        (2, \"Monitor\", 210.00),\n"
                "        (2, \"Mouse\", 15.00),\n"
                "        (3, \"Desk Lamp\", 24.50),\n"
                "    ],\n"
                ")\n"
                "conn.commit()\n\n"
                "query = \"\"\n"
                "for row in cursor.execute(query):\n"
                "    print(row)\n"
            ),
            "solution_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE orders (customer_id INTEGER, item TEXT, amount REAL)\")\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO orders VALUES (?, ?, ?)\",\n"
                "    [\n"
                "        (1, \"Headphones\", 59.99),\n"
                "        (1, \"Keyboard\", 89.00),\n"
                "        (2, \"Monitor\", 210.00),\n"
                "        (2, \"Mouse\", 15.00),\n"
                "        (3, \"Desk Lamp\", 24.50),\n"
                "    ],\n"
                ")\n"
                "conn.commit()\n\n"
                "query = (\n"
                "    \"SELECT customer_id, SUM(amount) AS total_spent FROM orders \"\n"
                "    \"GROUP BY customer_id HAVING SUM(amount) > 100 \"\n"
                "    \"ORDER BY total_spent DESC\"\n"
                ")\n"
                "for row in cursor.execute(query):\n"
                "    print(row)\n"
            ),
        },
        "quiz": [
            {
                "question": "What does GROUP BY change about how an aggregate function like SUM is computed?",
                "options": [
                    "It has no effect on aggregate functions",
                    "Instead of one total across the whole table, it computes a separate aggregate for each distinct value in the grouped column",
                    "It deletes every row outside the first group",
                    "It sorts the table without computing anything",
                ],
                "correct_index": 1,
                "explanation": "GROUP BY splits rows into groups based on a column's distinct values, and the aggregate function is computed separately for each group, rather than once across the entire table.",
            },
            {
                "question": "What is the key difference between WHERE and HAVING?",
                "options": [
                    "They are interchangeable and do exactly the same thing",
                    "WHERE filters individual rows before grouping happens, while HAVING filters groups after aggregation has been computed",
                    "HAVING can only be used without GROUP BY",
                    "WHERE can only filter numeric columns",
                ],
                "correct_index": 1,
                "explanation": "WHERE filters rows before any grouping or aggregation occurs, while HAVING filters the resulting groups based on a condition over an aggregated value, which only makes sense to check after the aggregation has been computed.",
            },
        ],
    },
    {
        "order": 4,
        "title": "Joins: Combining Data Across Tables",
        "theory_text": (
            "A join combines rows from two or more tables into a single result "
            "based on a related column, like a foreign key, letting a query "
            "pull together information that's split across separate tables."
        ),
        "explanation_text": (
            "Since related data is deliberately split across tables, like "
            "customers and orders, answering a question that needs information "
            "from both, such as \"what is each order's customer's name,\" "
            "requires combining rows from the two tables based on the "
            "relationship between them, which is exactly what a JOIN does.\n\n"
            "An INNER JOIN, the most common type, matches rows from both tables "
            "wherever the join condition holds, typically where a foreign key "
            "in one table equals the primary key in the other, and only "
            "includes rows where a match actually exists in both tables. "
            "`SELECT orders.item, customers.name FROM orders JOIN customers ON "
            "orders.customer_id = customers.id` returns one combined row per "
            "order, with that order's customer's name attached.\n\n"
            "A LEFT JOIN keeps every row from the first (left) table "
            "regardless of whether a match is found in the second table, filling "
            "in NULL for the second table's columns when no match exists. This "
            "matters when the goal is, for example, every customer including "
            "ones who have never placed a single order, which an INNER JOIN "
            "would silently exclude since there'd be no matching order row for "
            "them at all.\n\n"
            "Joins can also combine more than two tables by chaining additional "
            "JOIN clauses together, each one matching on its own relevant "
            "relationship, which is how a single query can pull together data "
            "that's spread across several related tables at once, rather than "
            "running several separate queries and combining the results in "
            "application code afterward."
        ),
        "example_code": (
            "SELECT orders.item, orders.amount, customers.name\n"
            "FROM orders\n"
            "JOIN customers ON orders.customer_id = customers.id;\n\n"
            "-- Every customer, even those with no orders at all:\n"
            "SELECT customers.name, orders.item\n"
            "FROM customers\n"
            "LEFT JOIN orders ON customers.id = orders.customer_id;"
        ),
        "practice": {
            "instructions": (
                "Two tables, customers and orders, have been created with sample data. "
                "Write a JOIN query that returns each order's item and amount, along with the name of "
                "the customer who placed it."
            ),
            "starter_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE customers (id INTEGER, name TEXT)\")\n"
                "cursor.execute(\"CREATE TABLE orders (id INTEGER, customer_id INTEGER, item TEXT, amount REAL)\")\n"
                "cursor.executemany(\"INSERT INTO customers VALUES (?, ?)\", [(1, \"Alice Chen\"), (2, \"Marcus Reyes\")])\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO orders VALUES (?, ?, ?, ?)\",\n"
                "    [(1, 1, \"Headphones\", 59.99), (2, 1, \"Keyboard\", 89.00), (3, 2, \"Monitor\", 210.00)],\n"
                ")\n"
                "conn.commit()\n\n"
                "query = \"\"\n"
                "for row in cursor.execute(query):\n"
                "    print(row)\n"
            ),
            "solution_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE customers (id INTEGER, name TEXT)\")\n"
                "cursor.execute(\"CREATE TABLE orders (id INTEGER, customer_id INTEGER, item TEXT, amount REAL)\")\n"
                "cursor.executemany(\"INSERT INTO customers VALUES (?, ?)\", [(1, \"Alice Chen\"), (2, \"Marcus Reyes\")])\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO orders VALUES (?, ?, ?, ?)\",\n"
                "    [(1, 1, \"Headphones\", 59.99), (2, 1, \"Keyboard\", 89.00), (3, 2, \"Monitor\", 210.00)],\n"
                ")\n"
                "conn.commit()\n\n"
                "query = (\n"
                "    \"SELECT orders.item, orders.amount, customers.name FROM orders \"\n"
                "    \"JOIN customers ON orders.customer_id = customers.id\"\n"
                ")\n"
                "for row in cursor.execute(query):\n"
                "    print(row)\n"
            ),
        },
        "quiz": [
            {
                "question": "What does an INNER JOIN include in its result?",
                "options": [
                    "Every row from both tables, regardless of whether they match",
                    "Only rows where the join condition finds a match in both tables",
                    "Only rows from the first table, ignoring the second entirely",
                    "A single combined row with every column from every table in the database",
                ],
                "correct_index": 1,
                "explanation": "An INNER JOIN only includes rows where the join condition, typically a foreign key matching a primary key, actually finds a matching row in both tables.",
            },
            {
                "question": "Why would a LEFT JOIN be used instead of an INNER JOIN?",
                "options": [
                    "LEFT JOIN is simply a faster version of INNER JOIN with no behavioral difference",
                    "To keep every row from the first table even when no matching row exists in the second table, such as including customers with no orders",
                    "LEFT JOIN cannot be used with WHERE clauses",
                    "LEFT JOIN only works with exactly two tables",
                ],
                "correct_index": 1,
                "explanation": "A LEFT JOIN preserves every row from the left table regardless of a match, filling in NULLs for the second table's columns when no match exists, which an INNER JOIN would exclude entirely.",
            },
        ],
    },
    {
        "order": 5,
        "title": "Subqueries and CTEs",
        "theory_text": (
            "A subquery is a query nested inside another query, and a CTE "
            "(Common Table Expression) names a subquery upfront so it can be "
            "referred to like a temporary table, both letting a complex "
            "question be broken down into smaller, composable steps."
        ),
        "explanation_text": (
            "Some questions can't be answered with a single, simple SELECT, "
            "they require first computing an intermediate result and then "
            "querying against that result. A subquery handles this by nesting "
            "one query inside another: `SELECT name FROM customers WHERE id IN "
            "(SELECT customer_id FROM orders WHERE amount > 200)` first finds "
            "every customer_id with a large order, then uses that list to find "
            "the matching customer names, all within one statement.\n\n"
            "A subquery can appear in several places: inside a WHERE clause, as "
            "shown above, in the FROM clause to query against a computed set of "
            "rows as if it were its own table, or even as a single value "
            "substituted directly into the main query's SELECT list.\n\n"
            "A CTE achieves a similar result but with clearer, more readable "
            "structure, using a WITH clause to give a subquery a name upfront, "
            "which can then be referenced later in the query exactly like an "
            "ordinary table: `WITH big_spenders AS (SELECT customer_id FROM "
            "orders GROUP BY customer_id HAVING SUM(amount) > 200) SELECT name "
            "FROM customers WHERE id IN (SELECT customer_id FROM "
            "big_spenders)`.\n\n"
            "CTEs become especially valuable once a query needs several "
            "intermediate steps chained together, since each one can be given "
            "its own clear name and built on the result of a previous one, "
            "which tends to be far easier to read and debug than several "
            "subqueries nested directly inside each other several levels deep."
        ),
        "example_code": (
            "-- Subquery nested inside WHERE\n"
            "SELECT name FROM customers\n"
            "WHERE id IN (SELECT customer_id FROM orders WHERE amount > 200);\n\n"
            "-- The same logic, expressed as a CTE\n"
            "WITH big_spenders AS (\n"
            "    SELECT customer_id FROM orders GROUP BY customer_id HAVING SUM(amount) > 200\n"
            ")\n"
            "SELECT name FROM customers WHERE id IN (SELECT customer_id FROM big_spenders);"
        ),
        "practice": {
            "instructions": (
                "Using the given orders and customers tables, write a query using a CTE named "
                "high_value that finds customer_ids with a total amount spent greater than 100, "
                "then select the names of customers whose id appears in high_value."
            ),
            "starter_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE customers (id INTEGER, name TEXT)\")\n"
                "cursor.execute(\"CREATE TABLE orders (customer_id INTEGER, amount REAL)\")\n"
                "cursor.executemany(\"INSERT INTO customers VALUES (?, ?)\", [(1, \"Alice Chen\"), (2, \"Marcus Reyes\"), (3, \"Priya Nair\")])\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO orders VALUES (?, ?)\",\n"
                "    [(1, 59.99), (1, 89.00), (2, 210.00), (3, 15.00)],\n"
                ")\n"
                "conn.commit()\n\n"
                "query = \"\"\n"
                "for row in cursor.execute(query):\n"
                "    print(row)\n"
            ),
            "solution_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE customers (id INTEGER, name TEXT)\")\n"
                "cursor.execute(\"CREATE TABLE orders (customer_id INTEGER, amount REAL)\")\n"
                "cursor.executemany(\"INSERT INTO customers VALUES (?, ?)\", [(1, \"Alice Chen\"), (2, \"Marcus Reyes\"), (3, \"Priya Nair\")])\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO orders VALUES (?, ?)\",\n"
                "    [(1, 59.99), (1, 89.00), (2, 210.00), (3, 15.00)],\n"
                ")\n"
                "conn.commit()\n\n"
                "query = (\n"
                "    \"WITH high_value AS (\"\n"
                "    \"SELECT customer_id FROM orders GROUP BY customer_id HAVING SUM(amount) > 100\"\n"
                "    \") \"\n"
                "    \"SELECT name FROM customers WHERE id IN (SELECT customer_id FROM high_value)\"\n"
                ")\n"
                "for row in cursor.execute(query):\n"
                "    print(row)\n"
            ),
        },
        "quiz": [
            {
                "question": "What is a subquery?",
                "options": [
                    "A query that can only ever run on its own",
                    "A query nested inside another query, used to compute an intermediate result the outer query can use",
                    "A backup copy of a table",
                    "A query that is guaranteed to run faster than a normal query",
                ],
                "correct_index": 1,
                "explanation": "A subquery is a query embedded inside another query, letting an intermediate result, like a list of matching ids, be computed and used within the outer query.",
            },
            {
                "question": "What advantage does a CTE (WITH clause) offer over deeply nested subqueries?",
                "options": [
                    "A CTE executes the query in less time, no matter the data",
                    "It gives an intermediate result a clear name that can be referenced later, making a query with several steps easier to read and debug",
                    "A CTE can only be used with a single table, never a join",
                    "CTEs remove the need for a WHERE clause"
                ],
                "correct_index": 1,
                "explanation": "A CTE names a subquery upfront with a WITH clause, letting it be referenced like an ordinary table later in the query, which tends to be clearer than several subqueries nested directly inside one another.",
            },
        ],
    },
    {
        "order": 6,
        "title": "INSERT, UPDATE, DELETE",
        "theory_text": (
            "INSERT adds new rows to a table, UPDATE modifies existing rows "
            "that match a condition, and DELETE removes rows that match a "
            "condition, the three statements that actually change the data "
            "stored in a database rather than just reading it."
        ),
        "explanation_text": (
            "INSERT INTO a table, followed by the column names and the values "
            "to store, adds a new row: `INSERT INTO customers (name, email) "
            "VALUES ('Dana Kim', 'dana@example.com')` creates one new customer "
            "record with those two values. Multiple rows can be inserted in a "
            "single statement by listing several value sets separated by "
            "commas, rather than running a separate INSERT for each one.\n\n"
            "UPDATE modifies existing rows: `UPDATE customers SET email = "
            "'new@example.com' WHERE id = 3` changes the email column, but only "
            "for the row where id equals 3. The WHERE clause here is doing "
            "exactly the same filtering job it does in a SELECT, and leaving it "
            "out entirely would update every single row in the table, which is "
            "rarely what's actually wanted.\n\n"
            "DELETE removes rows entirely: `DELETE FROM orders WHERE amount < "
            "5` removes every order row with a small amount, and just as with "
            "UPDATE, omitting the WHERE clause deletes every row in the table, "
            "not just some of them, which makes WHERE arguably the single most "
            "important clause to double-check before running either an UPDATE "
            "or a DELETE statement.\n\n"
            "Because these statements permanently change stored data, it's "
            "common practice to first run the equivalent SELECT with the same "
            "WHERE condition, to see exactly which rows would be affected, "
            "before actually running the UPDATE or DELETE, since there's "
            "generally no simple \"undo\" once rows have been changed or "
            "removed."
        ),
        "example_code": (
            "INSERT INTO customers (name, email) VALUES ('Dana Kim', 'dana@example.com');\n\n"
            "UPDATE customers SET email = 'dana.kim@example.com' WHERE name = 'Dana Kim';\n\n"
            "DELETE FROM orders WHERE amount < 5;"
        ),
        "practice": {
            "instructions": (
                "A products table has been created with sample data. Insert a new product "
                "('Webcam', 'Electronics', 45.00), then update the price of 'Mouse' to 12.00, "
                "then delete any product priced under 20. Print the final contents of the table."
            ),
            "starter_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE products (name TEXT, category TEXT, price REAL)\")\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO products VALUES (?, ?, ?)\",\n"
                "    [(\"Mouse\", \"Electronics\", 15.00), (\"Monitor\", \"Electronics\", 210.00), (\"Desk Lamp\", \"Home\", 24.50)],\n"
                ")\n"
                "conn.commit()\n\n"
                "# Insert, update, and delete here\n\n"
                "conn.commit()\n"
                "for row in cursor.execute(\"SELECT * FROM products\"):\n"
                "    print(row)\n"
            ),
            "solution_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE products (name TEXT, category TEXT, price REAL)\")\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO products VALUES (?, ?, ?)\",\n"
                "    [(\"Mouse\", \"Electronics\", 15.00), (\"Monitor\", \"Electronics\", 210.00), (\"Desk Lamp\", \"Home\", 24.50)],\n"
                ")\n"
                "conn.commit()\n\n"
                "cursor.execute(\"INSERT INTO products VALUES ('Webcam', 'Electronics', 45.00)\")\n"
                "cursor.execute(\"UPDATE products SET price = 12.00 WHERE name = 'Mouse'\")\n"
                "cursor.execute(\"DELETE FROM products WHERE price < 20\")\n\n"
                "conn.commit()\n"
                "for row in cursor.execute(\"SELECT * FROM products\"):\n"
                "    print(row)\n"
            ),
        },
        "quiz": [
            {
                "question": "What happens if an UPDATE statement is run without a WHERE clause?",
                "options": [
                    "The statement fails and does nothing",
                    "Every row in the table is updated, not just some of them",
                    "Only the first row in the table is updated",
                    "SQL automatically adds a WHERE clause for safety",
                ],
                "correct_index": 1,
                "explanation": "Without a WHERE clause, an UPDATE (or DELETE) applies to every row in the table, which is why double-checking that clause is especially important before running either statement.",
            },
            {
                "question": "Why is it common practice to run an equivalent SELECT before an UPDATE or DELETE?",
                "options": [
                    "SELECT statements are required before any other statement can run",
                    "To see exactly which rows would be affected, since there's generally no simple undo once rows are changed or removed",
                    "It makes the UPDATE or DELETE execute faster",
                    "It automatically creates a backup of the table",
                ],
                "correct_index": 1,
                "explanation": "Checking which rows a WHERE condition would match with a SELECT first helps confirm the UPDATE or DELETE will affect exactly the intended rows, since those changes generally can't be simply undone afterward.",
            },
        ],
    },
    {
        "order": 7,
        "title": "Indexes and Query Performance",
        "theory_text": (
            "An index is a separate data structure built on one or more "
            "columns that lets the database find matching rows quickly, "
            "without scanning through every single row in a table to check "
            "each one."
        ),
        "explanation_text": (
            "Without an index, finding rows that match a WHERE condition "
            "generally requires a full table scan: checking every single row, "
            "one at a time, to see if it matches. For a small table this is "
            "fine, but for a table with millions of rows, scanning every one of "
            "them for every query becomes slow, and the problem only gets worse "
            "as the table grows.\n\n"
            "An index, commonly a B-tree, a structure organized so that "
            "finding a value within it takes far fewer steps than checking "
            "every row one by one, similar in spirit to how a book's index lets "
            "a topic be found directly by page number rather than reading every "
            "single page. Creating an index on a column that's frequently "
            "searched or filtered on, with `CREATE INDEX idx_customer_id ON "
            "orders (customer_id)`, lets the database jump almost directly to "
            "matching rows instead of scanning the whole table for every query "
            "against that column.\n\n"
            "A primary key is automatically indexed in virtually every "
            "database, since looking up a specific row by its primary key is "
            "such a common operation, but other columns regularly used in "
            "WHERE clauses or JOIN conditions, like a foreign key, are strong "
            "candidates for an index that has to be added explicitly.\n\n"
            "Indexes aren't free, though: they take up additional storage "
            "space, and every INSERT, UPDATE, or DELETE on the table also has "
            "to update the index to keep it accurate, so adding an index to "
            "every column isn't automatically a good idea, it's a trade-off "
            "best made for columns that are actually queried often, which is "
            "exactly what a tool like EXPLAIN QUERY PLAN can help confirm, by "
            "showing whether a given query is actually using an available "
            "index or still falling back to a full table scan."
        ),
        "example_code": (
            "CREATE INDEX idx_customer_id ON orders (customer_id);\n\n"
            "-- Shows whether this query uses the index or scans the whole table\n"
            "EXPLAIN QUERY PLAN\n"
            "SELECT * FROM orders WHERE customer_id = 2;"
        ),
        "practice": {
            "instructions": (
                "An orders table with many rows has been created. Create an index on the customer_id "
                "column, then use EXPLAIN QUERY PLAN to check whether a query filtering on customer_id "
                "uses that index. Print the query plan's output."
            ),
            "starter_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE orders (id INTEGER, customer_id INTEGER, amount REAL)\")\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO orders VALUES (?, ?, ?)\",\n"
                "    [(i, i % 10, float(i)) for i in range(200)],\n"
                ")\n"
                "conn.commit()\n\n"
                "# Create the index here\n\n"
                "for row in cursor.execute(\"EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 3\"):\n"
                "    print(row)\n"
            ),
            "solution_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE orders (id INTEGER, customer_id INTEGER, amount REAL)\")\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO orders VALUES (?, ?, ?)\",\n"
                "    [(i, i % 10, float(i)) for i in range(200)],\n"
                ")\n"
                "conn.commit()\n\n"
                "cursor.execute(\"CREATE INDEX idx_customer_id ON orders (customer_id)\")\n\n"
                "for row in cursor.execute(\"EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 3\"):\n"
                "    print(row)\n"
            ),
        },
        "quiz": [
            {
                "question": "What problem does an index solve?",
                "options": [
                    "It makes a table take up less storage space",
                    "It lets the database find matching rows quickly, without scanning through every single row in the table",
                    "It automatically deletes duplicate rows",
                    "It replaces the need for a WHERE clause"
                ],
                "correct_index": 1,
                "explanation": "An index is a structure built on one or more columns that lets matching rows be found quickly, avoiding a full table scan that checks every row one at a time.",
            },
            {
                "question": "What is a downside of adding an index to a column?",
                "options": [
                    "Indexes have no real downside at all",
                    "It takes up additional storage, and every insert, update, or delete on the table has to also update the index",
                    "It prevents the column from ever being queried again",
                    "It makes SELECT queries slower on that column"
                ],
                "correct_index": 1,
                "explanation": "An index uses extra storage space, and keeping it accurate means every write to the table, an insert, update, or delete, also has to update the index, which is why indexes are added selectively rather than to every column.",
            },
        ],
    },
    {
        "order": 8,
        "title": "Querying SQL from Python",
        "theory_text": (
            "SQLAlchemy is Python's most widely used library for working with "
            "relational databases, letting SQL be executed from Python code and "
            "optionally letting tables be represented as ordinary Python "
            "classes through its ORM layer."
        ),
        "explanation_text": (
            "Writing raw SQL strings and sending them to a database works, "
            "but doing it directly for every single query in a larger "
            "application tends to scatter database logic throughout the "
            "codebase and makes it easy to introduce a SQL injection "
            "vulnerability if user input is ever combined into a query string "
            "carelessly. SQLAlchemy provides a consistent, safer interface for "
            "this, working the same way regardless of which actual database, "
            "PostgreSQL, SQLite, MySQL, and others, sits underneath.\n\n"
            "At its simplest, SQLAlchemy's Core layer lets a query be built and "
            "executed with parameters passed in safely rather than inserted "
            "directly into a string, which automatically avoids SQL injection: "
            "`conn.execute(text(\"SELECT * FROM customers WHERE id = :id\"), "
            "{\"id\": 3})` passes the id value as a separate parameter rather "
            "than formatting it directly into the query text.\n\n"
            "SQLAlchemy's ORM (Object-Relational Mapper) layer goes further, "
            "letting a database table be represented as an ordinary Python "
            "class, with each column defined as a class attribute and each row "
            "represented as an instance of that class. Querying, inserting, "
            "and updating data can then be done by working with Python objects "
            "and method calls, like `session.query(Customer).filter_by(name="
            "\"Dana Kim\")`, rather than writing raw SQL strings directly.\n\n"
            "This is exactly the library this project's own FastAPI backend "
            "uses to talk to its database, defining a Track, Topic, and "
            "QuizQuestion as Python classes rather than managing raw SQL "
            "throughout the application's code, which is a common pattern for "
            "any real backend built with FastAPI, as covered earlier in Python "
            "Frameworks."
        ),
        "example_code": (
            "from sqlalchemy import create_engine, text\n"
            "from sqlalchemy.orm import declarative_base, sessionmaker, Session\n"
            "from sqlalchemy import Column, Integer, String\n\n"
            "engine = create_engine(\"sqlite:///app.db\")\n\n"
            "# Core layer: raw SQL with safe parameter binding\n"
            "with engine.connect() as conn:\n"
            "    result = conn.execute(text(\"SELECT * FROM customers WHERE id = :id\"), {\"id\": 3})\n\n"
            "# ORM layer: a table represented as a Python class\n"
            "Base = declarative_base()\n\n"
            "class Customer(Base):\n"
            "    __tablename__ = \"customers\"\n"
            "    id = Column(Integer, primary_key=True)\n"
            "    name = Column(String)\n"
            "    email = Column(String)\n\n"
            "Session = sessionmaker(bind=engine)\n"
            "session = Session()\n"
            "result = session.query(Customer).filter_by(name=\"Dana Kim\").first()"
        ),
        "quiz": [
            {
                "question": "Why is passing a value as a separate parameter, rather than inserting it directly into a SQL string, important?",
                "options": [
                    "It makes queries run faster in every case",
                    "It avoids SQL injection, a vulnerability that can occur when untrusted input is combined directly into a query string",
                    "It is required for SQLAlchemy to work at all",
                    "It only matters for queries using JOIN"
                ],
                "correct_index": 1,
                "explanation": "Passing values as separate parameters rather than formatting them directly into a query string prevents SQL injection, where carelessly inserted input could change the meaning of the query itself.",
            },
            {
                "question": "What does SQLAlchemy's ORM layer let you do?",
                "options": [
                    "It requires writing raw SQL for absolutely everything",
                    "It represents a database table as an ordinary Python class, letting data be queried and modified using Python objects and method calls",
                    "It only works with a single specific database engine",
                    "It replaces the need for a database entirely"
                ],
                "correct_index": 1,
                "explanation": "The ORM layer maps a table to a Python class, with rows represented as instances of that class, letting database operations be expressed as Python objects and method calls instead of raw SQL strings.",
            },
        ],
    },
    {
        "order": 9,
        "title": "SQL for ML: Feature Queries and Aggregation Patterns",
        "theory_text": (
            "Many of the features used to train a machine learning model, "
            "like a customer's total spend or their number of past orders, are "
            "computed directly from raw transactional data using exactly the "
            "SQL aggregation patterns covered earlier in this track."
        ),
        "explanation_text": (
            "A machine learning model, as covered in the Machine Learning "
            "track, learns from features, numeric or categorical values "
            "describing each example. For a model predicting whether a "
            "customer is likely to churn, useful features might include their "
            "total amount spent, their number of orders, the average time "
            "between orders, or how long it's been since their last purchase, "
            "none of which exist directly as a single column anywhere, they "
            "have to be computed from the raw orders table.\n\n"
            "This is exactly where GROUP BY and aggregate functions, covered "
            "earlier in this track, become a feature engineering tool rather "
            "than just a reporting one: `SELECT customer_id, COUNT(*) AS "
            "num_orders, SUM(amount) AS total_spent, AVG(amount) AS avg_order_"
            "value FROM orders GROUP BY customer_id` produces exactly one row "
            "per customer with three computed features ready to be used "
            "directly as input to a model.\n\n"
            "Window functions extend this further, computing a value across a "
            "set of related rows without collapsing them down into a single "
            "row the way GROUP BY does. For example, `ROW_NUMBER() OVER "
            "(PARTITION BY customer_id ORDER BY order_date DESC)` numbers each "
            "customer's orders from most recent to oldest without merging the "
            "individual order rows together, which is useful for features like "
            "\"days since the customer's most recent order\" that need to "
            "reference a specific row rather than an aggregate across all of "
            "them.\n\n"
            "Computing features this way, directly in SQL against the source "
            "data, is common in real ML pipelines because it keeps feature "
            "computation close to the data itself and lets a database engine, "
            "which is built specifically for this kind of aggregation at "
            "scale, do the heavy lifting, rather than pulling every individual "
            "raw row into Pandas, covered in Python Frameworks, and computing "
            "the same aggregates there instead."
        ),
        "example_code": (
            "SELECT\n"
            "    customer_id,\n"
            "    COUNT(*) AS num_orders,\n"
            "    SUM(amount) AS total_spent,\n"
            "    AVG(amount) AS avg_order_value\n"
            "FROM orders\n"
            "GROUP BY customer_id;\n\n"
            "-- A window function: ranks each customer's orders by recency\n"
            "-- without collapsing the individual order rows\n"
            "SELECT\n"
            "    customer_id,\n"
            "    order_date,\n"
            "    ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS recency_rank\n"
            "FROM orders;"
        ),
        "practice": {
            "instructions": (
                "An orders table has been created with sample data (customer_id, amount). "
                "Write a feature query that returns, for each customer_id, the number of orders (num_orders), "
                "total amount spent (total_spent), and average order value (avg_order_value)."
            ),
            "starter_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE orders (customer_id INTEGER, amount REAL)\")\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO orders VALUES (?, ?)\",\n"
                "    [(1, 59.99), (1, 89.00), (2, 210.00), (2, 15.00), (2, 45.00), (3, 24.50)],\n"
                ")\n"
                "conn.commit()\n\n"
                "query = \"\"\n"
                "for row in cursor.execute(query):\n"
                "    print(row)\n"
            ),
            "solution_code": (
                "import sqlite3\n\n"
                "conn = sqlite3.connect(\":memory:\")\n"
                "cursor = conn.cursor()\n"
                "cursor.execute(\"CREATE TABLE orders (customer_id INTEGER, amount REAL)\")\n"
                "cursor.executemany(\n"
                "    \"INSERT INTO orders VALUES (?, ?)\",\n"
                "    [(1, 59.99), (1, 89.00), (2, 210.00), (2, 15.00), (2, 45.00), (3, 24.50)],\n"
                ")\n"
                "conn.commit()\n\n"
                "query = (\n"
                "    \"SELECT customer_id, COUNT(*) AS num_orders, \"\n"
                "    \"SUM(amount) AS total_spent, AVG(amount) AS avg_order_value \"\n"
                "    \"FROM orders GROUP BY customer_id\"\n"
                ")\n"
                "for row in cursor.execute(query):\n"
                "    print(row)\n"
            ),
        },
        "quiz": [
            {
                "question": "Why are GROUP BY and aggregate functions commonly used in machine learning feature engineering?",
                "options": [
                    "They are not actually useful for machine learning",
                    "They compute per-entity summary features, like total spend or number of orders, directly from raw transactional data, exactly what many models need as input",
                    "They can only be used for generating reports, never for preparing model input",
                    "They replace the need for a machine learning model entirely"
                ],
                "correct_index": 1,
                "explanation": "Aggregating raw data with GROUP BY produces summary values, like total spend or order count per customer, which are exactly the kind of computed features a machine learning model commonly uses as input.",
            },
            {
                "question": "How does a window function differ from GROUP BY?",
                "options": [
                    "They are exactly the same thing",
                    "A window function computes a value across a set of related rows without collapsing them into a single row, unlike GROUP BY",
                    "Window functions can only be used with a single row at a time",
                    "GROUP BY can reference individual row values, while window functions cannot"
                ],
                "correct_index": 1,
                "explanation": "Unlike GROUP BY, which merges rows into one summary row per group, a window function computes a value, like a rank or running total, across related rows while keeping each individual row in the result.",
            },
        ],
    },
]
