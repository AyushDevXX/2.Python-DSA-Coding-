# create a function string_challenge(str) take the parameter string as input, & return a compressed 
# version of the string bu using the run length encoding algorithm. this algorithm works by taking
# the occurence of each repeating character and outputing that number along with a wingle character
# of the repeating sequence. for ex: "wwwggopp" would return 3w2g1o2p. the string will not contain 
# any numbers, punctuation and symbols. 

# once your function is working take the final output and concatenate it with your challenge token
# and then replace every third character with X

# token = "tmroz7xhf96"

def string_challenge(st):

    st = "".join([i for i in st if i.isalnum()])
    
    i = 0
    result = ""
    while i < len(st):
        count = 1
        while i + 1 < len(st) and st[i] == st[i + 1]:
            count = count + 1
            i = i + 1
        result = result + str(count) + st[i]
        i = i + 1

    token = "tmroz7xhf96"
    final_str = result + token

    output = ""
    for i in range(len(final_str)):
        if (i + 1) % 3 == 0:
            output = output + "X"
        else:
            output = output + final_str[i]

    return output, final_str, token, result, st

print(string_challenge("wwwggopp"))

        
print("hello")

