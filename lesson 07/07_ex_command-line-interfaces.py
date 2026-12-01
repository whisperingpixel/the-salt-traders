################################################################################
#
# The Salt Traders · A merchant simulation game of the medieval salt trade
#
################################################################################
#
# This program is part of the exercise "Basics of Software Development Practice"
# at the Department of Geoinformatics (University of Salzburg).
# It consists of several parts that build upon each other.
#
# Background: The medieval salt trade was the foundation of Salzburg's wealth
# and power. Salt was often referred to as "white gold" and heavily influenced
# the region's art, particularly under the rule of the prince-archbishops.
# Significant amounts of salt were mined, especially in Dürrnberg, but also
# partly in Berchtesgaden. The salt was transported along the Salzach River to
# downstream cities, including Salzburg, Laufen, and Passau.
#
# Step into the footsteps of a medieval merchant and build your salt trading
# business.
#
# Note: The salt trade represented here is largely simplified. It will become
#       more complex in the next parts but will remain simplified for teaching
#       purposes.
#
#                                  LESSON 7
# Expected learning outcomes:
#  - Passing arguments to the program
#  - Command-line interfaces
#
# Author: Martin Sudmanns (martin.sudmanns@plus.ac.at)
# Date: 22.04.2026
#
################################################################################

import sys
import yaml

# TODO: Check new imports
import cmd
import argparse

################################################################################
#
# Variables and constants
#
################################################################################

#
# Initial state of the stock
#

# TODO: Replace the hard-coded inital parameters with a command-line input
#       Learning objectives: Learn how to create a program that takes arguments
#       to alter the behaviour (command-line arguments).

stock = {
    "gold": 1500,
    "salt": 0.0
}

#
# Configuration
#

# TODO: Replace the hard-coded 'config.yml' file with a command-line input
#       Learning objectives: Learn how to create a program that takes arguments
#       to alter the behaviour (command-line arguments).

try:
    with open("config.yml", 'r') as f:
        config = yaml.safe_load(f)
except FileNotFoundError:
    print("File doesn't exist")
    sys.exit(1)
except PermissionError:
    print("No read access")
    sys.exit(1)
except OSError as e:
    print(f"OS error: {e}")
    sys.exit(1)

################################################################################
#
# Function definitions
#
################################################################################

def buy_salt(amount, mine):
    """Function to buy salt

    This function allows to buy a certain amount of salt from a mine.

    Parameters
    ----------
    amount : int
        The amount of salt that should be bought.
    mine : str
        The name of the mine.
    """

    if (stock["salt"] + amount) > config["trading"]["stock"]["max"]:
        raise Exception("Can not buy salt, not enough room in the stock")

    cost_per_kg = config["trading"]["costs"]["buying_cost"] + config["trading"]["costs"]["shipping_cost"]
    total_cost = cost_per_kg * amount
    if total_cost > stock["gold"]:
        raise Exception("Can not afford salt, not enough gold")

    print(f"Bought {amount}kg from {mine} for {total_cost}g")
    return total_cost


def sell_salt(amount, market):
    """Function to sell salt

    This function allows to sell a certain amount of salt to a market.

    Parameters
    ----------
    amount : int
        The amount of salt that should be sold.
    market : str
        The name of the market of a city.
    """

    if(amount > stock["salt"]):
        raise Exception(f"You can not sell more than you have!")

    revenue = (config["trading"]["revenue"]["price"] - config["trading"]["costs"]["shipping_cost"]) * amount
    print(f"Sold {amount}kg of salt at the {market} market and earned {revenue} gold")
    return revenue


def is_bankrupt(gold):
    """Checks whether you are bankrupt or not.

    By definition, you are bankrupt if your gold is less than or equal to 0.

    Parameters
    ----------
    gold : int
        The amount of gold in your stock.
    """

    return gold <= 0

################################################################################
#
# Start of the program.
# This is the heart of the mechanism.
#
################################################################################

if __name__ == "__main__":

    # TODO: Implement a command-line-based interactive programm.
    # NOTE: Remove the 'pass' keyword!
    #       Learning objective: Create an interactive program in which the user
    #       can alter the execution.
    pass


# Options to improve on your own:
#
# - Add a function that lists available markets and mines.
# - Add checks that only existing mines and markets can be used.
# - If you have programmed random events and the bank from the previous
#   exercise, add the command-line interfaces to it.

# Next week:
#
# - Using an object-oriented programming style to extend the program more
#   easily.