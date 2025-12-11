# 1 - misol
words = ["salom", "dunyo", "hi", "python", "hi"]
result = {len(w) for w in words}
print(result)


# 2 - misol
result = {f"{n}-even" if n % 2 == 0 else f"{n}-odd" for n in range(1, 21)}
print(result)


# 3 - misol
result = {f"{n}-even" if n % 2 == 0 else f"{n}-odd" for n in range(1, 21)}
print(result)


# 4 - misol
words = ["salom", "dunyo", "kitob", "qalam"]
result = {w[-1] for w in words}
print(result)


# 5 - misol
items = ["salom1", "abc", "14fe", "test", "9x9"]
result = {x for x in items if any(ch.isdigit() for ch in x)}
print(result)
