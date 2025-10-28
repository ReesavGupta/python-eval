import time
import threading

def normal():
    total = 0
    for i in range(1, 10000000):
        total += i * i
    return total
start = time.time()
print(normal())
end = time.time()
print("time: ", end - start)

def theaddddds(start, end, result, index):
    total = 0
    for i in range(start, end):
        total += i * i
    
    result[index]= total

start = time.time()
threads= []
results = [0, 0]

t1 = threading.Thread(target=theaddddds, args=(1, 10000000//2, results, 0))
t2 = threading.Thread(target=theaddddds, args=(10000000//2, 10000000 + 1,   results, 1))

t1.start()
t2.start()
t1.join()
t2.join()

thread_sum = sum(results)
end = time.time()

print("threaded sum -> ", thread_sum)
print("time:", end - start )



# REESAV@LAPTOP-C70HI7IG MINGW64 ~/Desktop/misogi-eval/7
# $ uv run main.py 
# threaded sum ->  333333383333335000000
# time: 0.4153926372528076

# REESAV@LAPTOP-C70HI7IG MINGW64 ~/Desktop/misogi-eval/7
# $ uv run main.py 
# 333333283333335000000
# time:  0.4025599956512451  

