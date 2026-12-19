# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_iterative.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: mafvicen <mafvicen@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/19 11:44:08 by mafvicen          #+#    #+#              #
#    Updated: 2026/12/19 11:44:08 by mafvicen         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_iterative():
	days = int(input("Days until harvest: "))
	for i in range(days):
		print(f"Day {i + 1}")
	print("Harvest time!")

# if __name__ == "__main__":
# 	ft_count_harvest_iterative()