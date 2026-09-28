# 33. Search In Rotated Shorted Array 

nums = [1,2,3,4,5,6,7,8,9]
target = 6
for i in range(0, len(nums)):
    if nums[i] == target:
        print("i")
    print("-1")              

# 2154. Keep Multiplying Found Values by Two

nums = [2,4,5,6,11]
original = 2
def find(num,target):
    for i in num:
       if i == target:
        return True
    return False                                            
while(find(nums,original)):
    original = original * 2
    find(nums,original)
print(original)
 
# 2169. Count Operations to Obtain Zero

num1 = 8
num2 = 2
count = 0
while True:
    if num1 == 0 or num2 == 0:
        break
    else:
        if num1>=num2:
            num1 = num1-num2
            count = count+1
        else:
            num2 = num2-num1
            count = count+1
print(count)
#OR
res = 0
while num1 and num2:
    res += num1 // num2
    num1 %= num2
    num1, num2 = num2, num1
print(res)

# 2160. Minimum Sum of Four Digit Number After Splitting Digits

l = []
num1 = []
num2 = []
nums = 4231
while nums>0:
    l.append(nums%10)
    nums = nums // 10
num1.append(min(l))
num1.append(max(l))
l.remove(min(l))
l.remove(max(l))
num2.append(min(l))
num2.append(max(l))
n1 = int("".join(map(str, num1)))    # INT = CONVERT LIST IN TO INT , "".JOIN = JOIN LIST INTO STRING , MAP(STR,NUM1) = CONVERT LIST INTO STRING LIST = [1,2] = ["1","2"]
n2 = int("".join(map(str, num2)))
output = n1+n2
print(output)

# 2057. Smallest Index With Equal Value

nums = [1,2,3,3]
for i in range(0,len(nums)):
    if i%10 == nums[i]:
        print(i)
        break
print("-1")
        
# 1732. Find the Highest Altitude

gain = [-8,-6,-7,1,7,3,2,9,9,-8]
l = []
sum = 0
l.append(0)
for i in gain:
    sum = sum + i
    l.append(sum)
print(max(l))

# 1752. Check If Array Is Stored And Rotate

nums = [1,3,2,4]
last = nums[-1]
first = nums[0]
count = 0 
if len(nums) == 0:
    print("True")
elif len(nums) == 1:
    print("True")
elif len(nums) == 2:
    print("True")
    for i in range(0, len(nums)):
        if i == 0:
           if last > nums[i] or nums[i] > nums[i+1]:  
                count += 1
        elif i == len(nums) - 1: 
            if nums[i-1] > nums[i] or nums[i] > first:
                 count += 1
        else:
            if nums[i-1] > nums[i] or nums[i] > nums[i+1]:
                count += 1

        if count > 2:
            print("False")
        else:
            print("True")

# 2037. Minimum Number of Seat Everyone

seats = [1,4,3,5,7,6,8]
students = [3,4,7,5,8,8,1]
output = 0
seats.sort()
students.sort()
for i in range(0,len(seats)):
    output = output + abs(students[i]-seats[i])
print(output)

# 389. Find The Difference

s = "abcd"
t = "abcdea"
v = t
for i in range(0,len(s)):
    for j in range(0,len(t)):
        if s[i] == t[j]:
            v = v.replace(t[j],"",1)
            break
print(v)
# OR 
for i in t:
    if t.count(i) > s.count(i):
                print(i)

# 1. Two Sum

nums = [1,2,3,4,5,6,7]
target = 9
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i]+nums[j]==target:
            print(i,j)

# 13. Roman To Intiger

s = "III"
sum = 0
r = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
for i in range(len(s)-1):
    if r[s[i]]<r[s[i+1]]:
        sum -=r[s[i]]
    elif r[s[i]]>r[s[i+1]]  or r[s[i]]==r[s[i+1]]:
        sum = sum + r[s[i]]
sum = sum + r[s[-1]]
print(sum)

# 14. Longest Common Prifix

strs = ["flowe","fly","fight"]
prifix = strs[0]
for i in range(1,len(strs)):
    word1 = prifix
    word2 = strs[i]
    temp = "" 
    for j in range(min(len(word1),len(word2))):
        if word1[j]==word2[j]:
           temp = temp + word1[j]
        else:
            break
print(temp)

# 3014 minimum 

word = "aaabbbbccccddddeeeffssttnnmmlljjzzwwf"
d ={}
output = 0

for i in word:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

for i in d.values():
    count = 1
    if count <= 8:
        output = output + i*1
    elif count <= 16:
        output = output + i*2
    elif count <= 24:
        output = output + i*3
    else:
        output = output + i*4
print(output)

