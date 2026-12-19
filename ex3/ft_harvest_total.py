# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_harvest_total.py                                :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: mafvicen <mafvicen@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/19 11:25:34 by mafvicen          #+#    #+#              #
#    Updated: 2026/12/19 11:25:34 by mafvicen         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_harvest_total() -> None:
	a = int(input("Day 1 harvest: "))
	b = int(input("Day 2 harvest: "))
	c = int(input("Day 3 harvest: "))
	print(f"Total harvest: {a + b + c}")

# if __name__ == "__main__":
#	ft_harvest_total()
