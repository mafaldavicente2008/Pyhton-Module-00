# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: mafvicen <mafvicen@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/19 11:48:47 by mafvicen          #+#    #+#              #
#    Updated: 2026/12/19 11:48:47 by mafvicen         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_recursive():
	days = int(input("Days until harvest: "))

	def count(day: int) -> None:
		if (day > days):
			print ("Harvest time!")
		else:
			print(f"Day {day}")
			count(day + 1)

	count(1)

# if __name__ == "__main__":
# 	ft_count_harvest_recursive()
