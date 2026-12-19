# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_age.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: mafvicen <mafvicen@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/19 11:34:01 by mafvicen          #+#    #+#              #
#    Updated: 2026/12/19 11:34:01 by mafvicen         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_plant_age() -> None:
	age = int(input("Enter plant age in days: "))
	if (age > 60):
		print("Plant is ready to harvest!")
	else:
		print("Plant needs more time to grow.")

# if __name__ == "__main__":
# 	ft_plant_age()