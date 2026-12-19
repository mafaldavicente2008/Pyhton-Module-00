# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_seed_inventory.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: mafvicen <mafvicen@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/19 11:56:22 by mafvicen          #+#    #+#              #
#    Updated: 2026/12/19 11:56:22 by mafvicen         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
	name = seed_type.capitalize()
	if (unit == "packets"):
		print(f"{name} seeds: {quantity} {unit} available")
	elif (unit == "grams"):
		print(f"{name} seeds: {quantity} {unit} total")
	elif(unit == "area"):
		print(f"{name} seeds: covers {quantity} square meters")
	else:
		print("Unknown unit type")

# if __name__ == "__main__":
# 	ft_seed_inventory("tomato", 15, "packets")
# 	ft_seed_inventory("carrot", 8, "grams")
# 	ft_seed_inventory("lettuce", 12, "area")
# 	ft_seed_inventory("beans", 11, "beans")
