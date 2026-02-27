# def square_generator(N):
#     for i in range(N + 1):
#         yield i ** 2

# # Test
# N = 5
# print("Squares up to", N, ":", list(square_generator(N)))













# n = int(input("Enter n: "))

# def even_numbers(n):
#     for i in range(n + 1):
#         if i % 2 == 0:
#             yield i

# # Using the generator and joining values as a string
# print(",".join(str(num) for num in even_numbers(n)))
























# def divisible_by_3_and_4(n):
#     for i in range(n + 1):
#         if i % 3 == 0 and i % 4 == 0:
#             yield i

# # Test
# n = 50
# print("Numbers divisible by 3 and 4 up to", n, ":", list(divisible_by_3_and_4(n)))





























# def squares(a, b):
#     for i in range(a, b + 1):
#         yield i ** 2

# # Test
# for sq in squares(3, 7):
#     print(sq)



























# def countdown(n):
#     for i in range(n, -1, -1):
#         yield i

# # Test
# n = 5
# print("Countdown from", n, "to 0:", list(countdown(n)))  