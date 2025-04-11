import networkx as nx
import random

# Stock class representing each stock in the portfolio
class Stock:
    def __init__(self, name, expected_return, risk_factor):
        self.name = name
        self.expected_return = expected_return
        self.risk_factor = risk_factor

# Function to create a stock similarity graph
def create_stock_graph(stocks):
    graph = nx.Graph()
    
    # Add stocks as nodes
    for stock in stocks:
        graph.add_node(stock.name, return_rate=stock.expected_return, risk=stock.risk_factor)
    
    # Connect nodes based on random similarity (in a real case, use correlation data)
    for i in range(len(stocks)):
        for j in range(i + 1, len(stocks)):
            # Random weight to simulate correlation strength
            weight = random.uniform(0.1, 1.0) 
            graph.add_edge(stocks[i].name, stocks[j].name, weight=weight)
    
    return graph

# Function to create an investment tree for optimal allocation
def build_investment_tree(graph):
    # Convert graph to a tree using Minimum Spanning Tree (MST)
    investment_tree = nx.minimum_spanning_tree(graph)
    return investment_tree

# Function to optimize portfolio allocation
def optimize_portfolio(stocks, budget):
    graph = create_stock_graph(stocks)
    tree = build_investment_tree(graph)
    
    allocation = {}
    total_return = sum(stock.expected_return for stock in stocks)
    
    for stock in stocks:
        # Allocate based on expected return percentage
        allocation[stock.name] = (stock.expected_return / total_return) * budget

    print("\nOptimized Portfolio Allocation:")
    for stock, amount in allocation.items():
        print(f"{stock}: ${amount:.2f}")
    
    print("\nInvestment Tree (Minimizing Risk):")
    for edge in tree.edges(data=True):
        print(f"{edge[0]} <---> {edge[1]} (Weight: {edge[2]['weight']:.2f})")

# Main execution
if __name__ == "__main__":
    print("\nPortfolio Optimization Tool\n")
    
    num_stocks = int(input("Enter the number of stocks in your portfolio: "))
    stocks = []

    for _ in range(num_stocks):
        name = input("\nEnter stock name: ").upper()
        expected_return = float(input("Enter expected annual return (as %): "))
        risk_factor = float(input("Enter risk factor (lower is better): "))
        stocks.append(Stock(name, expected_return / 100, risk_factor))  # Convert return to decimal

    budget = float(input("\nEnter total investment budget ($): "))

    optimize_portfolio(stocks, budget)
