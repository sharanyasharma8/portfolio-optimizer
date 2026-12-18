# Portfolio Optimizer

A small Python portfolio-allocation prototype that accepts expected annual returns and user-provided risk values, builds a weighted stock graph, and prints a sample allocation for a chosen budget.

The implementation demonstrates graph construction and minimum spanning trees alongside a simple return-proportional allocation rule. It is not a production portfolio optimizer.

## Current functionality

- Accepts a list of stock names, expected annual returns, and risk-factor values from the command line.
- Stores each stock's expected return and risk factor as node attributes in a NetworkX graph.
- Connects every pair of stocks with a randomly generated edge weight.
- Builds a minimum spanning tree from the graph.
- Allocates the budget in proportion to each stock's entered expected return.
- Prints the allocation and the edges in the resulting tree.

## Requirements

- Python 3.8 or newer
- NetworkX

Install the dependency:

```bash
python -m pip install networkx
```

## Run locally

From the repository root:

```bash
python portfolio_optimizer.py
```

Enter the number of stocks, then provide a name, expected annual return percentage, and risk factor for each stock. Enter the total budget when prompted.

## Allocation method

For each stock, the program divides its expected return by the sum of all entered expected returns and multiplies that proportion by the total budget. The graph is built separately and does not determine the allocation weights.

The minimum spanning tree is generated from random edge weights. Those weights do not represent measured correlations or risk distances. Although risk values are stored on graph nodes, they are not currently used to calculate the allocation or the tree edge weights.

## Scope and limitations

The current implementation does not download market data, estimate covariance, optimize a risk-adjusted objective, enforce asset or sector constraints, account for fees or taxes, or validate inputs. A zero total expected return can also cause a division-by-zero error. Random edge weights make the displayed tree non-reproducible and unsuitable for investment decisions.

The project is an educational example of graph-based representation and proportional allocation, not financial advice or a recommendation to buy or sell securities.