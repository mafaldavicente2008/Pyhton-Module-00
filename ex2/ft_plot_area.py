# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plot_area.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: mafvicen <mafvicen@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/19 11:00:01 by mafvicen          #+#    #+#              #
#    Updated: 2026/12/19 11:00:01 by mafvicen         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_plot_area() -> None:
	length = int(input("Enter length: "))
	width = int(input("Enter width: "))
	print (f"Plot area: {length * width}")

# if __name__ == "__main__":
# 	ft_plot_area()