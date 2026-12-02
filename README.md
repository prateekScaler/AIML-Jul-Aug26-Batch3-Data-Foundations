# Data Foundations · AIML Jul-Aug26 Batch 3

Class material for the Data Foundations module: exploring and analysing real data with NumPy, Pandas, Matplotlib and Seaborn. It follows the Python module.

Classes are live at 9:00 PM IST. The material for each class is added here after the class.

Every class has an interactive class page, full notes, runnable code and a notebook for [Google Colab](https://colab.research.google.com/). On a class page, **Step by step** shows a little at a time (press → or Next) and **Show everything** gives the whole class on one page. Try each question before you open its answer.

| # | Class | Material |
|---|---|---|
| 1 | Food Delivery Data Exploration and Analysis 1 | [Open the class page](https://prateekscaler.github.io/AIML-Jul-Aug26-Batch3-Data-Foundations/Class-01-Food-Delivery-Data-Exploration-1/) · [notes](Class-01-Food-Delivery-Data-Exploration-1/README.md) · [code](Class-01-Food-Delivery-Data-Exploration-1/code/) · [notebook](https://colab.research.google.com/github/prateekScaler/AIML-Jul-Aug26-Batch3-Data-Foundations/blob/main/Class-01-Food-Delivery-Data-Exploration-1/Data-Foundations-Class-01-Food-Delivery-Data-Exploration-1.ipynb) |
| 2 | Food Delivery Data Exploration and Analysis 2 | [Open the class page](https://prateekscaler.github.io/AIML-Jul-Aug26-Batch3-Data-Foundations/Class-02-Food-Delivery-Data-Exploration-2/) · [notes](Class-02-Food-Delivery-Data-Exploration-2/README.md) · [practice](Class-02-Food-Delivery-Data-Exploration-2/PRACTICE.md) · [code](Class-02-Food-Delivery-Data-Exploration-2/code/) · [notebook](https://colab.research.google.com/github/prateekScaler/AIML-Jul-Aug26-Batch3-Data-Foundations/blob/main/Class-02-Food-Delivery-Data-Exploration-2/Data-Foundations-Class-02-Food-Delivery-Data-Exploration-2.ipynb) |
| 3 | Food Delivery Data Exploration and Analysis 2 Continued | [Open the class page](https://prateekscaler.github.io/AIML-Jul-Aug26-Batch3-Data-Foundations/Class-03-Food-Delivery-Data-Exploration-2-Continued/) · [notes](Class-03-Food-Delivery-Data-Exploration-2-Continued/README.md) · [practice](Class-03-Food-Delivery-Data-Exploration-2-Continued/PRACTICE.md) · [code](Class-03-Food-Delivery-Data-Exploration-2-Continued/code/) · [notebook](https://colab.research.google.com/github/prateekScaler/AIML-Jul-Aug26-Batch3-Data-Foundations/blob/main/Class-03-Food-Delivery-Data-Exploration-2-Continued/Data-Foundations-Class-03-Food-Delivery-Data-Exploration-2-Continued.ipynb) |
| 4 | Food Delivery Data Exploration and Analysis 3 | [Open the class page](https://prateekscaler.github.io/AIML-Jul-Aug26-Batch3-Data-Foundations/Class-04-Food-Delivery-Data-Exploration-3/) · [notes](Class-04-Food-Delivery-Data-Exploration-3/README.md) · [practice](Class-04-Food-Delivery-Data-Exploration-3/PRACTICE.md) · [code](Class-04-Food-Delivery-Data-Exploration-3/code/) · [notebook](https://colab.research.google.com/github/prateekScaler/AIML-Jul-Aug26-Batch3-Data-Foundations/blob/main/Class-04-Food-Delivery-Data-Exploration-3/Data-Foundations-Class-04-Food-Delivery-Data-Exploration-3.ipynb) |
| 5 | Food Delivery Data Exploration and Analysis 4 | [Open the class page](https://prateekscaler.github.io/AIML-Jul-Aug26-Batch3-Data-Foundations/Class-05-Food-Delivery-Data-Exploration-4/) · [notes](Class-05-Food-Delivery-Data-Exploration-4/README.md) · [practice](Class-05-Food-Delivery-Data-Exploration-4/PRACTICE.md) · [code](Class-05-Food-Delivery-Data-Exploration-4/code/) · [notebook](https://colab.research.google.com/github/prateekScaler/AIML-Jul-Aug26-Batch3-Data-Foundations/blob/main/Class-05-Food-Delivery-Data-Exploration-4/Data-Foundations-Class-05-Food-Delivery-Data-Exploration-4.ipynb) |
| 6 | Food Delivery Data Exploration and Analysis 5 | [Open the class page](https://prateekscaler.github.io/AIML-Jul-Aug26-Batch3-Data-Foundations/Class-06-Food-Delivery-Data-Exploration-5/) · [notes](Class-06-Food-Delivery-Data-Exploration-5/README.md) · [practice](Class-06-Food-Delivery-Data-Exploration-5/PRACTICE.md) · [code](Class-06-Food-Delivery-Data-Exploration-5/code/) · [notebook](https://colab.research.google.com/github/prateekScaler/AIML-Jul-Aug26-Batch3-Data-Foundations/blob/main/Class-06-Food-Delivery-Data-Exploration-5/Data-Foundations-Class-06-Food-Delivery-Data-Exploration-5.ipynb) |
| 7 | Amazon Sales Data Analysis 1 | coming up |
| 8 | Amazon Sales Data Analysis 2 | coming up |
| 9 | Amazon Sales Data Analysis 3 | coming up |
| 10 | Amazon Sales Data Analysis 4 | coming up |
| 11 | Analyzing Sachin Tendulkar's ODI Career | coming up |

## What we have covered so far

| Class | Concepts covered in class |
|---|---|
| 1 | Why data comes before AI; what machine learning and EDA are; Google Colab; Python lists against NumPy arrays; `np.array`; why NumPy is fast; an array holds one type only |
| 2 | `dtype`; `shape`, `ndim` and `size`; reading a shape from the brackets; transpose (`.T`); text is not a number: `astype` and cleaning the costs; indexing; slicing; 2D arrays: rows and columns |
| 3 | `np.arange`; slicing with a step and reversing; filtering with masks and two conditions (`&`); `np.column_stack`; `reshape` and `-1`; aggregates (`sum`, `mean`, `max`, `min`, `std`) and `axis`; `np.any`, `np.all`, `np.where` |
| 4 | Sorting: `np.sort` and `np.argsort`; element-wise maths (`*`, `+`) on arrays; matrix multiplication (`@`, `np.dot`, `np.matmul`) and its shape rule; broadcasting |
| 5 | The broadcasting rule (line up from the right; equal, or 1); `np.tile`; `np.vectorize`; splitting (`np.split`, `np.hsplit`, `np.vsplit`); stacking (`np.vstack`, `np.hstack`, `np.concatenate`); an introduction to Pandas: why it exists and where the name comes from |
| 6 | Pandas from the start: a Series (values with labels); two Series side by side (`pd.concat`); a DataFrame from a dictionary; one column is a Series; reading a file with `pd.read_csv`; `head` and `tail`; NumPy and Pandas side by side; rows by position (`iloc`) and by label (`loc`); `set_index`, `reset_index` and `inplace`; `info` and `describe`; taking columns out; `rename` |

Each class page and its notes hold the full material for that class, including parts planned for the class that were not reached. The rest of the Class 6 page (new columns, turning text into numbers, counting values) is taught in Class 7.
