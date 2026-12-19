# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_water_reminder.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: mafvicen <mafvicen@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/19 11:39:29 by mafvicen          #+#    #+#              #
#    Updated: 2026/12/19 11:39:29 by mafvicen         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_water_reminder() -> None:
	water = int(input("Days since last watering: "))
	if (water > 2):
		print("Water the plants!")
	else:
		print("Plants are fine")

# if __name__ == "__main__":
# 	ft_water_reminder()