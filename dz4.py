from math import sqrt, pow, cos, sin, pi
import tkinter as ttk


# честно эту спиздила с гпт, но разобралась как работает
def safe_calc(fields, result_label, calc_func):
    """
    Универсальная проверка и выполнение
    """
    try:
        # Проверяем все поля
        for field in fields:
            float(field.get())
        # Если всё ок - вычисляем
        result_label.config(foreground="black")
        calc_func()
    except ValueError:
        result_label.config(
            text="You have an InvalidBrain error.! Congratulations! Double-check the values!",
            foreground="red",
        )


# задание 1

hello_window = ttk.Tk()
hello_window.geometry("400x400")
hello_window.title("Calculator")
hello_window.configure(bg="pink")


# a)


def zadacha_1_a():
    a = float(a_field.get())
    b = float(b_field.get())
    y_1 = (
        # pow(a, 2) / 3
        a**2 / 3
        + (pow(a, 2) + 4) / b
        + sqrt(pow(a, 2) + 4) / 4
        + sqrt((pow(a, 2) + 4) ** 3) / 4
    )
    result.config(text=str(y_1))


ttk.Label(hello_window, text="Enter a").pack()
a_field = ttk.Entry(hello_window)
a_field.pack(pady=5)

ttk.Label(hello_window, text="Enter b").pack()
b_field = ttk.Entry(hello_window)
b_field.pack(pady=5)

result = ttk.Label(hello_window, text="")
result.pack()
ttk.Button(
    hello_window,
    text="Calculate first example",
    command=lambda: safe_calc([a_field, b_field], result, zadacha_1_a),
).pack()


# b)

ttk.Label(hello_window, text="Enter x").pack()
x_field = ttk.Entry(hello_window)
x_field.pack(pady=5)


def zadacha_1_b():
    x = float(x_field.get())
    y_2 = cos(x) + sin(x)
    result_b.config(text=str(y_2))


result_b = ttk.Label(hello_window, text="")
result_b.pack()

ttk.Button(
    hello_window,
    text="Calculate second example",
    command=lambda: safe_calc([x_field], result_b, zadacha_1_b),
).pack()

# c)


def zadacha_1_c():
    x = float(x_field.get())
    y_3 = pow(pow(cos(pow(x, 2)), 2) + pow(sin(2 * x - 1), 2), 1 / 3)
    result_c.config(text=str(y_3))


result_c = ttk.Label(hello_window, text="")
result_c.pack()

ttk.Button(
    hello_window,
    text="Calculate third example",
    command=lambda: safe_calc([x_field], result_c, zadacha_1_c),
).pack()

# d)


def zadacha_1_d():
    x = float(x_field.get())
    y_4 = 5 * x + 3 * pow(x, 2) * sqrt(1 + pow(sin(x), 2))
    result_d.config(text=str(y_4))


result_d = ttk.Label(hello_window, text="")
result_d.pack()

ttk.Button(
    hello_window,
    text="Calculate the fourth example",
    command=lambda: safe_calc([x_field], result_d, zadacha_1_d),
).pack()
# ---------


# Переход между заданиями

hello_window_2 = ttk.Tk()
hello_window_2.geometry("400x400")
hello_window_2.title("Calculator")
hello_window_2.configure(bg="pink")
hello_window_2.withdraw()


def open_new_window_2():
    # предполагаю что функция должна выполнять только одно
    # логическое действие но я решила этот дестрой впихнуть сюда

    hello_window.destroy()
    hello_window_2.deiconify()


ttk.Button(hello_window, text="Go to the next task", command=open_new_window_2).pack()


# -----------------------

# задание 2
# мне не захотелось тут давать осмысленные названия переменным чтоб легче
# формулу было набирать по картинке но понимаю что наверное стоило бы


def zadacha_2():
    i = float(i_field.get())
    s = float(s_field.get())
    n = float(n_field.get())
    p = i / 100 / 12
    m = s * p * pow(1 + p, n) / (pow(1 + p, n) - 1)
    result_zadacha_2.config(
        text=f"Monthly payment: {m:.2f} byn\nTotal payout: {m * n:.2f} byn\nOverpayment: {m * n - s:.2f} byn"
    )


ttk.Label(hello_window_2, text="Enter the annual percentage rate, %").pack()
i_field = ttk.Entry(hello_window_2)
i_field.pack(pady=5)

ttk.Label(hello_window_2, text="Enter the loan amount").pack()
s_field = ttk.Entry(hello_window_2)
s_field.pack(pady=5)

ttk.Label(
    hello_window_2, text="Enter the number of months for which the loan is taken out"
).pack()
n_field = ttk.Entry(hello_window_2)
n_field.pack(pady=5)

result_zadacha_2 = ttk.Label(hello_window_2, text="")
result_zadacha_2.pack()


ttk.Button(
    hello_window_2,
    text="Calculate",
    command=lambda: safe_calc([i_field, s_field, n_field], result_zadacha_2, zadacha_2),
).pack()
# -----------


# Переход между заданиями

# предполагаю что этот переход который я делала 2 раза тоже по хорошему нужно
# обернуть в функцию чтоб не повторяться несколько раз но пока что это выше
# моих сил, пройдем функции и думаю я справлюсь с этим

hello_window_3 = ttk.Tk()
hello_window_3.geometry("400x400")
hello_window_3.title("Calculator")
hello_window_3.configure(bg="pink")
hello_window_3.withdraw()


def open_new_window_3():
    hello_window_2.destroy()
    hello_window_3.deiconify()


ttk.Button(hello_window_2, text="Go to the next task", command=open_new_window_3).pack()


# ------------

# задание 3


def zadacha_3():
    orbital_radius_1 = float(o_r_1_field.get())
    orbital_radius_2 = float(o_r_2_field.get())
    orbital_velocity_1 = float(o_v_1_field.get())
    orbital_velocity_2 = float(o_v_2_field.get())
    year_length_1 = 2 * orbital_radius_1 * pi / orbital_velocity_1 * 1000000
    year_length_2 = 2 * orbital_radius_2 * pi / orbital_velocity_2 * 1000000

    if year_length_1 > year_length_2:
        comparison_result = "On the first planet the year is longer"
    elif year_length_1 < year_length_2:
        comparison_result = "On the second planet the year is longer"
    else:
        comparison_result = "On the planets the years are equal"

    result_zadacha_3.config(
        text=f"The length of a year on the planet 1: {year_length_1 / 24:.2f} days\n The length of a year on the planet 2: {year_length_2 / 24:.2f} days \n {comparison_result}"
    )


ttk.Label(
    hello_window_3, text="Enter the planet's 1 orbital radius (million km)"
).pack()
o_r_1_field = ttk.Entry(hello_window_3)
o_r_1_field.pack(pady=5)

ttk.Label(
    hello_window_3, text="Enter the planet's 2 orbital radius (million km)"
).pack()
o_r_2_field = ttk.Entry(hello_window_3)
o_r_2_field.pack(pady=5)

ttk.Label(hello_window_3, text="Enter the orbital velocity of planet 1 (km/h)").pack()
o_v_1_field = ttk.Entry(hello_window_3)
o_v_1_field.pack(pady=5)

ttk.Label(hello_window_3, text="Enter the orbital velocity of planet 2 (km/h)").pack()
o_v_2_field = ttk.Entry(hello_window_3)
o_v_2_field.pack(pady=5)

result_zadacha_3 = ttk.Label(hello_window_3, text="")
result_zadacha_3.pack()


def close_window():
    hello_window_3.destroy()


ttk.Button(
    hello_window_3,
    text="Calculate",
    command=lambda: safe_calc(
        [o_r_1_field, o_r_2_field, o_v_1_field, o_v_2_field],
        result_zadacha_3,
        zadacha_3,
    ),
).pack()

ttk.Button(hello_window_3, text="Close", command=close_window).pack()


hello_window.mainloop()
